---
name: vox-director-optimized
description: Create topic- or script-driven Vox-inspired paper-collage science explainers and ads with a narration-first, approval-gated workflow that avoids Atlas Cloud. Use when the user asks for a Vox-style video, paper-cut explainer, motion collage, science explainer, 剪纸科普, or 剪纸广告 using Codex/manual stills plus Google Flow or deterministic local animation. Do not use for talking-head restyling or single-photo anchored C-roll videos.
---

# Vox Director Optimized

Read `references/narration-first-workflow.md` before planning or generating anything. Use its stage order and approval gates.

Read these bundled creative references as needed:

- `references/beat-layer.md` for narrative arcs and beat-level motion.
- `references/prompt-guide.md` for collage vocabulary and prompt structure.
- `references/template-video-style.md` for the default shot and motion language.

Never call Atlas clients, providers, image/video/audio generation, ASR, upload, or cloud-removal stages.

## Core rules

1. Treat measured narration as the master timeline. Never lock shot durations from word-count estimates.
2. Give every scene one visible claim, one visual metaphor, and one semantic action.
3. Keep motion dense but legible. A first-time viewer must understand what happens and what to conclude.
4. Preserve continuity through paper material, cut edges, halftone, palette discipline, and recurring characters.
5. Separate camera motion from element motion. Keep paper cutouts rigid; never morph, warp, or regenerate a layer during motion.
6. Generate and approve one representative scene before batch production.
7. Keep exact text as deterministic overlays instead of baking critical wording into generated images.
8. Keep all project files under the selected workspace, never inside the skill directory.
9. Record every explicitly delegated approval gate in `brief.md`.
10. Do not describe an MP4 as complete until its duration, streams, scene frames, subtitles, and semantic actions have been checked.

## Required project files

Create:

- `brief.md`: topic, audience, format, facts, CTA, sources, privacy constraints, and selected routes.
- `script.md`: approved narration and pronunciation notes.
- `beats.json`: narration-aligned beats and shots.
- `timing.json`: measured audio timing and visual, subtitle, and action cues.
- `scene-cards/`: one semantic plan per beat.
- `motion-plans/`: one time-coded choreography plan per beat.
- `assets/keyframes/`: approved complete still frames.
- `assets/source/`: optional chroma-green source plates for local layered animation.
- `assets/layers/`: transparent cutouts extracted from approved source plates.
- `manifests/still-frames.json`: still source, prompt, local path, and approval state.
- `manifests/layers.json`: plate, key settings, component names, and output paths.
- `qa/`: contact sheets, extracted frames, timing checks, and stream checks.

Use the schemas in `references/narration-first-workflow.md`.

## Route selection

Choose and record one route in `brief.md`:

- `flow_storyboard`: approve complete start frames and optional end frames, then generate clips in Google Flow. Read `references/flow-enhanced-workflow.md`.
- `local_cutout`: generate or import backgrounds and separated paper elements, extract green locally when needed, then animate with a deterministic local compositor. Read `references/still-frame-sources.md`, `references/cutout-motion.md`, and `references/atlas-free-execution.md`.
- `planning_only`: stop after the approved script, storyboard, prompts, and manifests.

Do not upload any asset to a cloud service without disclosing the exact files and receiving approval.

## Standard approval gates

Follow G1 through G5:

1. G1 script and factual claims.
2. G2 one representative style frame.
3. G3 one representative motion prototype.
4. G4 final voice and pronunciation, only when narration is included.
5. G5 full storyboard/contact sheet before final assembly.

Do not combine or skip gates unless the user explicitly delegates them.

## Delivery

Deliver the files requested in `brief.md`. For a standard finished project, include the final video, timed SRT, approved narration, and any requested publishing assets. Validate the final media locally before reporting completion.
