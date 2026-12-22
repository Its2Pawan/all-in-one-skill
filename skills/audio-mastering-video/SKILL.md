---
name: audio-mastering-video
description: Audio quality and mastering for Boss Pawan's videos — loudness targets, noise cleanup, music ducking under voice, EQ/compression basics, and final checks for YouTube/Instagram. Use before exporting any narrated video.
version: 1.0.0
author: ALLAY-XD-20 for Its2Pawan (self-written, 2026-12-14)
---

# Audio Mastering for Video Skill

Consent rule (same as voice-cloning): cloned voice only from Boss's own
voice or explicit-consent voice; never a celebrity/other person.

## Loudness targets
- YouTube/Instagram playback normalizes around -14 LUFS integrated.
  Master narration videos to about -14 to -16 LUFS, true peak -1 dBTP.
- Voice must sit clearly above music: music bed typically 12-20 dB
  below voice during speech.
- Check on phone speaker, not only headphones — Boss's audience is mobile.

## Cleanup chain (in order)
1. Trim silence heads/tails; remove clicks and long dead gaps.
2. Light denoise only if hiss/room noise is audible — heavy denoise
   makes voice watery/robotic.
3. High-pass around 70-90 Hz to remove rumble (keep voice body).
4. Gentle compression to even out loud/quiet lines (aim ~3-6 dB
   gain reduction on peaks, not squashing emotion).
5. De-ess lightly if "s/sh" sounds harsh on phone speakers.
6. Loudness normalize last (ffmpeg loudnorm two-pass when possible).

## Music ducking
- Duck music automatically under voice (sidechain) or manually with
  volume automation: full level in intro/outro/gaps, down during lines.
- Fade music in/out 0.5-2s; never hard-cut music mid-scene.
- Emotional scenes: lower music further and let pauses breathe.
- Use only music Boss has rights to (own/generated/licensed); never
  add a copyrighted song under narration and call it safe.

## ffmpeg examples (verify paths/values before running)
- Loudness normalize voice:
  ffmpeg -i voice.wav -af "loudnorm=I=-16:TP=-1.5:LRA=11" voice_norm.wav
- Mix voice + ducked music (simple fixed levels):
  ffmpeg -i voice.wav -i music.wav -filter_complex "[1:a]volume=0.12[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=0" mix.wav
- Final mux into video:
  ffmpeg -i video.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k final.mp4

## Multi-voice balance
- Match all characters to similar loudness before mixing; one loud
  character and one whisper character is the most common drama flaw.
- Keep one master limiter at the end; no clipping anywhere.

## Final checks before delivery
- [ ] Integrated loudness near -14 to -16 LUFS, peak below -1 dBTP
- [ ] Every word understandable on phone speaker at half volume
- [ ] Music never covers dialogue; ducking smooth, no pumping
- [ ] No hiss, hum, clicks, or sudden volume jumps between chunks
- [ ] Start/end fades clean; no abrupt cut of last word
- [ ] ffprobe confirms audio stream present, correct duration

Sources reviewed: xtts-coqui-expert skill (reference cleanup, loudness
normalize, crossfade joins); chatterbox skill (EBU R128 -14 to -16 LUFS);
comfyui-voice-pipeline skill (ffmpeg loudnorm prep).
