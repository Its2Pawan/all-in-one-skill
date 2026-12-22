# Animated Drama Production

## Agree the format before building

- Confirm which form the user asked for before generating anything. A drama, anime or animated story request means characters move on screen.

- Treat still images with a slow zoom or pan across them as a narrated image story, never as animation. Offer that form only as a separate choice and build it only after the user agrees to that form.

- Check that the production route you plan to name actually exists in this session. DramaClaw skills need the DramaClaw server, its tools and a bound project. If that route is unavailable, say so plainly and do not call work built with local tools a DramaClaw workflow.

- State the voice limit before a full render. Built-in voices are text to speech, not a human recording. Offer a short sample first and use the recording the user supplies when the user wants a real human voice.

- Read [Human Voice Narration](/home/hatch/workspace/custom-skills/human-voice-narration/SKILL.md) for script and delivery rules and [Voice + Video Sync](/home/hatch/workspace/custom-skills/voice-video-sync/SKILL.md) for timing and mouth movement rules.

## Build the animation

- Finalize the narration audio first and build scene lengths from the real audio durations.

- Build the scenes in HTML with CSS or JavaScript animation when the user asked for HTML animation. Give characters drawn or layered parts that can move independently.

- Animate the character body position, facial expression, blinking and head movement across a beat. Keep the mouth closed in pauses and open it in time with speech amplitude while a character talks.

- Add requested environment motion such as rain or particles and camera movement by moving scene layers.

- Confirm a working route exists for exporting the HTML animation to video frames before promising a finished video. Report the blocker when no such route works instead of substituting still images.

## Verify motion before delivery

- Extract frames from the exported video at two moments inside the same speaking or action beat. Use `/usr/bin/ffmpeg` through `muse.exec`, for example `/usr/bin/ffmpeg -y -ss 12 -i video.mp4 -frames:v 1 frame-a.png` and the same command with a later timestamp for the second frame.

- Read both frames with `muse.read`. Rebuild or report the shortfall when the pose, mouth or camera is unchanged in a beat that was meant to move.

- Check sync at the start, middle and end of the video. Confirm captions appear with the spoken line.

- Confirm the duration and streams with `/usr/bin/ffprobe` before delivery.

## Present the result honestly

- List what actually moves in the video, what stays as a still image and where the voice came from. Name reused assets when scenes reuse them.

- Say any shortfall that changes the requested format before building the full piece, not only in the delivery message.

- Describe an image story by that name when that is what was built and agreed. Never describe it as animated drama.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Render one short scene first and let the user judge the motion and voice before building the full episode. Fix the scene design once instead of rebuilding a whole video.

- Use a narrated image story when the user accepts that form. It is faster to build and honest to name, and it suits story updates where character motion is not required.
