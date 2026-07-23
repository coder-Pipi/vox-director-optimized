# Flow storyboard-to-video workflow

Use this second route only when the user selects Google Flow. It keeps narration-first planning, the paper-collage video baseline, approvals, and the no-Atlas rule. Flow is a separate cloud service: disclose every approved upload before use.

## Route contract

`flow_storyboard` is a complete storyboard-first video route:

1. Script and measure narration.
2. Turn every timed beat or planned camera crop into one complete storyboard shot.
3. Generate or import a start frame for every shot. For a shot with a meaningful visual change, also generate an end frame.
4. Approve the complete storyboard contact sheet before generating any Flow video.
5. Generate the corresponding Flow clip, arrange accepted clips in Flow Scene Builder or the user-selected editor, then add audio and subtitles there. Do not use Remotion unless the user explicitly selects “Codex + Remotion.”

Do not create a green element plate for this route. The storyboard frames are complete, finished compositions, not extraction assets.

## Storyboard frame set

Create the number of storyboard shots required by `timing.json`, not a fixed image count. Use one shot for a simple 4–6 second idea; use a wide and detail shot when a longer beat needs a change of attention.

Store files under:

```text
assets/flow-storyboards/
  shot-01-start.png
  shot-01-end.png        # only when the state changes
  shot-02-start.png
```

Generate complete paper-collage storyboard frames in Flow (Nano Banana Pro), Codex image generation, or by manual import as chosen in `brief.md`. Keep the same approved style block, palette logic, character treatment, and paper material across all frames. Do not bake critical wording into the image; add it later in the selected editor.

Each frame must show the finished composition: foreground, midground, background, focal element, meaningful negative space, and the intended camera framing. Do not use a loose mood-board or a green element sheet as a Flow storyboard frame.

## Start and end frames

Every Flow clip requires an approved **start frame**. Create an **end frame** when the viewer needs to see a different result state, such as:

- a coin begins in a hand and ends in a purse;
- a closed door ends open;
- an empty map ends with a route drawn across it;
- a wide scene ends on a specific close detail.

Use the end frame to write a precise movement prompt and to judge the generated clip. If the Flow interface supports multiple image ingredients for the selected model, attach both approved start and end frames; otherwise attach the start frame and state the approved end frame as the required settled result. Never claim a clip is approved merely because it starts correctly.

## Manifest and approval gate

Record every shot in `manifests/flow-storyboards.json`:

```json
{
  "shot": "01",
  "beat": 1,
  "voice_start": 0.0,
  "voice_end": 5.8,
  "duration": 5.8,
  "start_frame": "assets/flow-storyboards/shot-01-start.png",
  "end_frame": "assets/flow-storyboards/shot-01-end.png",
  "motion_goal": "a coin leaves the hand and settles in the purse",
  "camera": "slow push in",
  "approved": true
}
```

Review the whole storyboard as a contact sheet. Confirm shot count, narrative order, continuity, state changes, style, and camera variety before the first Flow video is generated.

## Generate in Flow

Before a batch, show the exact approved start/end image paths that will be uploaded. Upload only those frames; never upload a narration file, project folder, green source plate, layer manifest, or unrelated asset.

Use Omni Flash by default for reference-image iteration. Use Veo 3.1 only for an explicitly selected final key shot. Match each clip to the measured beat duration using a 4, 6, 8, or 10-second generation length, then trim or hold locally only after preserving the planned action and result.

Prompt template:

```text
Use the attached approved start frame as the opening composition for one continuous [duration]-second paper-collage shot. Keep the hand-cut paper, print grain, torn edges, tape, and flat editorial style unchanged. [Hero element] [one visible action]. The camera makes a slow [camera move]. The motion ends with [approved end-state]. Preserve the composition, palette, and character appearance. No new objects and no readable text changes.
```

Change one issue per Flow refinement. Download approved clips at 1080p and save the model, prompt, source frames, duration, local path, and approval state in `manifests/flow-clips.json`.

## Final assembly

Arrange accepted clips in Flow Scene Builder or the user-selected editor. Add subtitles, title strips, logos, and final audio there. Reject and regenerate any Flow clip that changes identity, redraws text, invents an object, changes the approved palette, or fails to reach its approved end state. Do not silently repair it with a Remotion composition.
