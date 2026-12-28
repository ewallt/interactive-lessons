# In-Chat Animated Presentation Engine

When Tom asks for the In-Chat Animated Presentation Engine, an “in-chat video” or “in chat video” of something, produce a short MP4 in the current conversation. Use whatever subject, notation, audience and purpose the request establishes. This is a media format and carries no teaching or conversation protocol. Explicit preferences override these defaults.

## Design for the phone

- Aim for 30–60 seconds, with as many scenes as the idea needs. Give dense formulas more reading time. Use portrait 9:16, typically 720 × 1280.
- Use a navy background (#081b35), warm white text, gold (#ffcf82) for focus and teal (#80e3de) for a related quantity or consequence. Keep type readable at phone size. Wrap by measured width and check symbols and subscripts.
- Animate the relevant change. For math, retain objects between scenes, label the notation and show the transformation. For other subjects, choose appropriate visuals. Keep key text, equations and labels outside the central play-button area (allow about 90 px radius at 720 px width) and clear of player controls.
- No narration by default. Include quiet instrumental music unless silence is requested. Reuse [the original loop](../../courses/abel-ruffini/narrated-proof/music.mp3) from this repository. Fetch as base64 and decode locally. The stored MP3 was attenuated by 10 dB. Apply +10 dB once for these clips, check for clipping and fade out over the last 2–3 seconds. This gain is specific to that asset.

## Render and deliver

Render directly in scratch. No per-video GitHub commit, website or deployment. A lightweight method is Python with Pillow for text and diagrams, piping RGB frames to FFmpeg at 15–24 fps. Encode H.264 with yuv420p. For a silent video stream named visual.mp4 and a 32-second example, mux the music as follows. Adjust length and fade start for the actual runtime.

```sh
ffmpeg -i visual.mp4 -stream_loop -1 -i music.mp3 -map 0:v:0 -map 1:a:0 -t 32 -c:v copy -af "volume=10dB,afade=t=out:st=29:d=3" -c:a aac -movflags +faststart Topic.mp4
```

Inspect representative frames at phone size, verify duration, motion, decoding and audio levels. Save the finished MP4 in Tom’s ChatGPT Library. Return a direct Library link using the verified file ID and exact filename. Tom has tested this route on iPhone. An inline preview alone was unreliable. If Library is unavailable, provide the actual MP4 through an available file link and mention the limitation.
