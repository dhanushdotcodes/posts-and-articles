---
name: twt-edit-video
description: Edit a video Dhanush shares for an X/LinkedIn post or article: add subtitles, add background music, mute his voice (or all audio), and save the result in the folder's assets/final-cut. Use for /twt-edit-video, "add subtitles", "add bgm", "mute the voice", or "edit this video".
---

# /twt-edit-video

Does three edits, alone or together: **subtitles**, **background music**, **mute voice**. The source stays untouched in `assets/raw/`; results go to `assets/final-cut/`.

Script: `.claude/skills/twt-edit-video/scripts/edit_video.py` (ffmpeg; subtitles also need `pip install faster-whisper`). Run `python3 … --help` for every option.

## Before you start

1. Find the repo and the folder (named by Dhanush, or ask from recent ones).
2. If he shared the video in chat, copy it into `assets/raw/` first, and the music file too. Name the raw copies `<slug>-raw-<NN>-<what-it-is>.<ext>` (guides/STRUCTURE.md).
3. Run `python3 edit_video.py info <video>` and tell him the length, whether it has audio, and any platform warning (X without Premium: 140 s, 512 MB).
4. Confirm what he wants if the ask is unclear. Common combos:
   - subtitles only
   - subtitles + music, voice kept (music low under the voice)
   - subtitles + music, voice muted (the usual "screen recording with captions and a track")
   - mute only

**Order matters:** transcribe *before* muting, because muting removes the speech the subtitles come from.

## Subtitles

1. `python3 edit_video.py transcribe <raw video> <folder>/assets/final-cut/<slug>-subtitles-<platform>-<ratio>-v<N>.srt --lang en`
   (use `--model medium` if the result is poor; drop `--lang` to auto-detect)
2. Read the `.srt`. Fix obvious mishearings of tech words (tool names, "TOTP", "Claude Code", file names) and ask him about anything you're unsure of. Don't rewrite what he said.
3. `python3 edit_video.py burn <video> <srt> <out.mp4> --size 18` (`--position middle` and `--size 22`+ for vertical 9:16 videos).
4. Grab one frame with a caption on it (`ffmpeg -ss <t> -i out.mp4 -frames:v 1 check.jpg`), look at it, and fix size or position before going on. Delete the check frame after.

Keep the `.srt` in `final-cut/`; LinkedIn lets him upload it as a separate caption file too.

If faster-whisper can't download its model here, say so and offer two ways out: he provides the transcript/SRT, or runs the transcribe step on his own machine.

## Background music

- `python3 edit_video.py bgm <video> <music> <out.mp4> --music-volume 0.15` keeps his voice with music underneath.
- Add `--mute-voice` to replace the original audio with only the music (use `--music-volume 0.6`–`0.9` then).
- The music loops if it's shorter than the video and fades out over the last 2 s (`--fade`).
- Only use music he supplies. Remind him once that it needs to be royalty-free or licensed for posting; never download music yourself.

## Mute

`python3 edit_video.py mute <video> <out.mp4>` removes all audio. If he wants only his voice gone but other sounds kept (clicks, app sounds), say that needs voice separation (e.g. `demucs --two-stems=vocals`, a large install) and ask before going that way.

## Combining steps

Chain the steps on intermediate files in a temp folder and put only the **last** output in `final-cut/`. Typical order: transcribe → bgm (with or without `--mute-voice`) → burn.

## File it

Name: `<slug>-video-<platform>-<ratio>-v<N>.mp4` (ratio from the video size: `16x9`, `9x16`, `1x1`, `4x5`). Never overwrite; bump `vN`. Tell him the file, its length and size, and anything that needs his check (subtitle words you weren't sure of).
