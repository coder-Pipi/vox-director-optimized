# Atlas-free execution map

## Keep from upstream

Use these as creative references only:

- narrative arc and pacing vocabulary from `references/beat-layer.md`;
- collage prompt structure, theme dimensions and visual vocabulary from `references/prompt-guide.md`;
- the principle of separating camera motion from element motion;
- scene-level caching and contact-sheet review.

## Replace

| Upstream capability | Atlas-free replacement |
| --- | --- |
| style bake-off image generation | Codex built-in image generation or manual frames |
| keyframe generation | Codex built-in image generation or manual frames |
| background removal and layer preparation | local chroma-green key plus component splitter for approved multi-element plates, or manually supplied alpha PNG |
| image-to-video clips | Google Flow storyboard-to-video from approved start/end frames; use Codex + Remotion only when the user explicitly selects it |
| narration TTS | Codex built-in speech when requested, user-supplied narration, or verified local macOS Chinese voice such as Tingting |
| music generation | user-supplied or locally licensed music; silence is acceptable during prototype review |
| captions | Flow Scene Builder or the user-selected editor; use React text only in the explicitly selected Codex + Remotion route |
| assembly | Flow Scene Builder or the user-selected editor; local FFmpeg only for inspection when needed |
| validation | local stream probing, extracted frames and contact sheet |

## Delete from the optimized flow

- Atlas API-key preflight;
- Atlas provider/model routing;
- media upload and public URLs;
- cloud ASR;
- cloud image generation and editing;
- cloud image-to-video;
- cloud TTS and music generation;
- Atlas cloud background removal;
- Atlas watermark;
- A-roll and C-roll modes.

## Local animation contract

For each scene, prepare a full-frame background plus independent PNG layers where motion needs precision. Build a Remotion composition whose timing follows `timing.json` and `motion-plans/beat-*.json`. Keep all timed elements deterministic and frame-seek-safe. Register exact text as React/HTML rather than rasterizing it into generated stills.

Use three motion phases:

1. build: rigid paper elements enter from meaningful physical sources;
2. living hold: two to four layers carry subtle independent movement;
3. semantic change: a slide, pivot, scatter or occlusion makes the spoken claim visible.

Render every scene independently before assembling the master so revisions remain local. Use FFmpeg only for final muxing, stream inspection, contact sheets, or an intentionally simple transition.

## Network rule

Codex built-in image or speech tools may use Codex-managed services, but the project must never send data to Atlas Cloud. Use local chroma-green keying or manually supplied alpha PNGs for layer preparation. Disclose and approve every upload required by a selected cloud route.
