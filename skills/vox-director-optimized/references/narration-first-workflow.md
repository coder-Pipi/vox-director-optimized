# Narration-first paper-collage workflow

## Contents

1. Project layout
2. Stage order
3. Approval gates
4. Timing schema
5. Scene-card schema
6. Cost and rerender policy
7. Quality checks

## 1. Project layout

Confirm the workspace and delivery requirements before creating files. Use this portable default unless the user chooses another structure:

```text
videos/<topic>/
  publish/
  project/
    assets/
    manifests/
    motion-plans/
    prompts/
    qa/
    scene-cards/
```

Store final delivery files in `publish/` and editable production materials in `project/`. Record the chosen aspect ratio, duration, audio package, caption policy, and publishing deliverables in `project/brief.md`; do not assume platform-specific defaults.

## 2. Stage order

### Stage 0: Preflight

- Confirm topic, audience, language, aspect ratio, target length, factual sources, CTA, privacy constraints, and requested delivery files.
- Check the local tools needed by the selected route.
- Choose `still_source`: `codex_builtin` or `manual`.
- Choose `motion_route`: `flow_storyboard` or `local_cutout`.
- Confirm every proposed cloud upload boundary.

### Stage 1: Script gate

Draft the complete narration and beat map. Each beat must state:

- spoken claim;
- visible metaphor;
- one semantic action;
- viewer conclusion.

Present the narration and beat map for G1 approval. Do not generate media yet.

### Stage 2: Timing pass

After script approval, use the final narration when available. If the final voice is not yet available, create an explicitly labeled temporary timing track or a conservative timing plan.

Measure actual spoken boundaries whenever audio exists, then create `timing.json`. Derive beat and shot lengths from spoken boundaries and add a readable hold after each result. Never squeeze a long line into a preset shot length.

### Stage 3: Style gate

Create one representative style frame, or three compact options if the visual direction is unresolved. Keep the scene content constant when comparing styles.

Approve material, cut edges, halftone, shadows, typography, palette logic, recurring characters, and negative constraints. Record G2 approval before batch asset generation.

### Stage 4: Motion prototype

Build one representative scene using the selected motion route:

- `flow_storyboard`: one complete start frame, optional end frame, and one generated clip.
- `local_cutout`: one background, one separated source plate or alpha set, extracted layers, and one deterministic motion composition.

Confirm:

- meaning reads without narration;
- the semantic action is unmistakable;
- character and object integrity hold;
- exact text remains correct;
- the motion provides build, living hold, and result.

Record G3 approval before batch production.

### Stage 5: Batch storyboard and assets

Create or import the remaining shots using the approved style.

For `flow_storyboard`, create complete start frames and only the end frames needed to show a changed result state. Update `manifests/flow-storyboards.json`.

For `local_cutout`, create backgrounds and separated chroma-green plates or alpha PNGs. Run `scripts/extract_green_elements.py` when green keying is appropriate. Update `manifests/still-frames.json` and `manifests/layers.json`.

Review the whole storyboard or asset set as a contact sheet. Reject:

- repeated poster layouts;
- unclear actions or conclusions;
- fused, clipped, or malformed components;
- green fringe or unintended neighboring pixels;
- unstable or incorrect text;
- continuity and factual errors.

Record G5 approval before final assembly.

### Stage 6: Motion production

Give every shot one semantic hero action timed to the matching narration phrase. Use secondary motion only to support it.

For Flow, follow `flow-enhanced-workflow.md`. Keep failed clips in a single-issue refinement loop.

For local cutouts, follow `cutout-motion.md`. Render scenes independently so revisions remain local.

### Stage 7: Voice and picture lock

When narration is included, approve the final voice and pronunciation at G4. Measure the selected take again, update `timing.json`, and retime each scene independently. Lock subtitles only after this pass.

### Stage 8: Assembly and QA

Assemble picture, narration, captions, music, and sound effects only as requested in `brief.md`.

Verify:

- expected duration and complete audio/video streams;
- one representative frame per scene;
- subtitle timecodes against measured narration;
- opening hook, scene transitions, semantic actions, and final hold;
- requested codec, dimensions, frame rate, and publishing files.

## 3. Approval gates

| Gate | User approves | Work blocked until approval |
| --- | --- | --- |
| G1 Script | narration, facts, beat meanings | all media generation |
| G2 Style | representative style frame | batch assets |
| G3 Prototype | first motion scene and readability | remaining motion |
| G4 Voice | final voice and pronunciation | final timing lock |
| G5 Contact sheet | continuity and scene clarity | final assembly |

If the user explicitly delegates or skips a gate, record that decision in `brief.md`.

## 4. Timing schema

Use seconds with millisecond precision:

```json
{
  "audio_file": "assets/voice-final/narration.wav",
  "duration": 58.420,
  "beats": [
    {
      "id": 1,
      "voiceStart": 0.240,
      "voiceEnd": 4.860,
      "visualStart": 0.000,
      "keyVisualAt": 0.700,
      "semanticActionAt": 2.300,
      "subtitleStart": 0.240,
      "subtitleEnd": 4.860,
      "resultHoldEnd": 5.600
    }
  ]
}
```

Require `visualStart <= voiceStart`, place `semanticActionAt` inside the spoken idea, and keep `resultHoldEnd > voiceEnd` unless the next beat deliberately interrupts.

## 5. Scene-card schema

```json
{
  "beat": 1,
  "spoken_claim": "",
  "viewer_sees": "",
  "visual_metaphor": "",
  "semantic_action": {
    "what_happens": "",
    "why_now": "",
    "viewer_concludes": ""
  },
  "environment": "",
  "visual_center": "",
  "layers": ["environment", "character", "hero_prop", "information", "foreground"],
  "motion_route": "local_cutout",
  "exact_text": [],
  "negative_constraints": []
}
```

Reject a card if `viewer_concludes` merely repeats the narration or if removing the action would not change the meaning.

## 6. Cost and rerender policy

- Test one representative scene before batch generation.
- Fix inexpensive stills before animating them.
- Cache prompts and approved files in manifests.
- Never regenerate an approved asset without documenting why.
- Render or generate scenes independently so one revision does not rebuild the full film.
- Change one issue per generative-video refinement.
- Delay optional music and sound effects until picture and narration timing are locked.

## 7. Quality checks

For every key action, answer in one sentence: what happened, why it happened at that spoken phrase, and what a first-time viewer should conclude. Revise any action that fails this test.

Final checks:

- hook is visible within the opening seconds;
- long shots contain an intentional internal change;
- adjacent shots vary attention and camera-move families when appropriate;
- exact text and factual labels are verified;
- paper motion is independent instead of whole-frame wobble;
- subtitles follow actual audio rather than estimated durations;
- audio and video streams cover the full master;
- one extracted frame per scene passes contact-sheet review.
