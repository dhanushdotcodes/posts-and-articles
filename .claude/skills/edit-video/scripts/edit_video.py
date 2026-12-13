#!/usr/bin/env python3
"""Small video edits for X / LinkedIn posts, built on ffmpeg.

  transcribe IN.mp4 OUT.srt [--model small] [--lang en] [--max-chars 32]
        speech -> subtitles file (needs: pip install faster-whisper)
  burn IN.mp4 SUBS.srt OUT.mp4 [--size 18] [--position bottom|middle]
        burn subtitles into the picture
  mute IN.mp4 OUT.mp4
        drop the whole audio track
  bgm IN.mp4 MUSIC OUT.mp4 [--music-volume 0.15] [--mute-voice] [--fade 2]
        add background music, looped/trimmed to the video, faded out at the end;
        --mute-voice replaces the original audio with the music alone
  info IN.mp4
        duration, size, audio yes/no, and X/LinkedIn limit warnings
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

ENCODE = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
AUDIO = ["-c:a", "aac", "-b:a", "192k"]


def run(cmd, cwd=None):
    print("$ " + " ".join(str(c) for c in cmd), file=sys.stderr)
    r = subprocess.run([str(c) for c in cmd], cwd=cwd)
    if r.returncode != 0:
        sys.exit(f"ffmpeg failed ({r.returncode})")


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_type,width,height",
         "-of", "json", str(path)], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"cannot read {path}")
    data = json.loads(out.stdout)
    streams = data.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), {})
    return {
        "duration": float(data["format"].get("duration", 0)),
        "size_mb": int(data["format"].get("size", 0)) / 1e6,
        "width": v.get("width"), "height": v.get("height"),
        "has_audio": any(s.get("codec_type") == "audio" for s in streams),
    }


def ts(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def cmd_transcribe(a):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("faster-whisper is missing: pip install faster-whisper")
    if not probe(a.input)["has_audio"]:
        sys.exit("this video has no audio track to transcribe")
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(a.input), language=a.lang, word_timestamps=True, vad_filter=True)
    cues, cur = [], []

    def flush():
        if cur:
            cues.append((cur[0].start, cur[-1].end, " ".join(w.word.strip() for w in cur)))
            cur.clear()

    for seg in segments:
        for w in seg.words or []:
            text = " ".join(x.word.strip() for x in cur + [w])
            if cur and (len(text) > a.max_chars or w.start - cur[-1].end > 0.6):
                flush()
            cur.append(w)
            if w.word.strip().endswith((".", "?", "!")):
                flush()
        flush()

    with open(a.output, "w") as f:
        for i, (s, e, t) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(s)} --> {ts(max(e, s + 0.4))}\n{t}\n\n")
    print(f"saved {a.output}: {len(cues)} captions, language {info.language}")


def cmd_burn(a):
    meta = probe(a.input)
    align = 2 if a.position == "bottom" else 5
    style = (f"FontName=DejaVu Sans,FontSize={a.size},Bold=1,PrimaryColour=&H00FFFFFF,"
             f"OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment={align},MarginV=28")
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(a.subs, os.path.join(tmp, "subs.srt"))
        audio = AUDIO if meta["has_audio"] else ["-an"]
        run(["ffmpeg", "-y", "-i", pathlib.Path(a.input).resolve(),
             "-vf", f"subtitles=subs.srt:force_style='{style}'",
             *ENCODE, *audio, pathlib.Path(a.output).resolve()], cwd=tmp)
    print(f"saved {a.output}")


def cmd_mute(a):
    run(["ffmpeg", "-y", "-i", a.input, "-c:v", "copy", "-an", "-movflags", "+faststart", a.output])
    print(f"saved {a.output}")


def cmd_bgm(a):
    meta = probe(a.input)
    dur = meta["duration"]
    fade_start = max(0.0, dur - a.fade)
    music = (f"[1:a]volume={a.music_volume},atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,"
             f"afade=t=out:st={fade_start:.3f}:d={a.fade}[m]")
    if a.mute_voice or not meta["has_audio"]:
        graph, out = music, "[m]"
    else:
        graph = music + ";[0:a][m]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]"
        out = "[a]"
    run(["ffmpeg", "-y", "-i", a.input, "-stream_loop", "-1", "-i", a.music,
         "-filter_complex", graph, "-map", "0:v:0", "-map", out,
         "-c:v", "copy", *AUDIO, "-t", f"{dur:.3f}", "-movflags", "+faststart", a.output])
    print(f"saved {a.output}")


def cmd_info(a):
    m = probe(a.input)
    print(json.dumps(m, indent=2))
    if m["duration"] > 140:
        print("note: over 140 s, X without Premium won't accept it")
    if m["duration"] > 600:
        print("note: over 10 min, LinkedIn's limit for most accounts")
    if m["size_mb"] > 512:
        print("note: over 512 MB, X without Premium won't accept it")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("transcribe"); t.add_argument("input"); t.add_argument("output")
    t.add_argument("--model", default="small"); t.add_argument("--lang", default=None)
    t.add_argument("--max-chars", type=int, default=32)

    b = sub.add_parser("burn"); b.add_argument("input"); b.add_argument("subs"); b.add_argument("output")
    b.add_argument("--size", type=int, default=18); b.add_argument("--position", choices=["bottom", "middle"], default="bottom")

    m = sub.add_parser("mute"); m.add_argument("input"); m.add_argument("output")

    g = sub.add_parser("bgm"); g.add_argument("input"); g.add_argument("music"); g.add_argument("output")
    g.add_argument("--music-volume", type=float, default=0.15); g.add_argument("--mute-voice", action="store_true")
    g.add_argument("--fade", type=float, default=2.0)

    i = sub.add_parser("info"); i.add_argument("input")

    a = p.parse_args()
    {"transcribe": cmd_transcribe, "burn": cmd_burn, "mute": cmd_mute, "bgm": cmd_bgm, "info": cmd_info}[a.cmd](a)


if __name__ == "__main__":
    main()
