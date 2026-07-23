# Still-frame sources

## Source policy

Set one `still_source` in `brief.md` and `manifests/still-frames.json`:

- `codex_builtin`: default. Use Codex built-in image generation.
- `manual`: the user creates or imports the images.

Atlas is not a supported still-frame source in this skill. Do not silently introduce any other remote generator.

## Default: multi-element chroma-green plate

For every scene needing independent motion, make one source plate containing all moving paper elements on a flat, saturated chroma-green background. This is a temporary production asset, not a finished frame.

1. Put each intended cutout in its final visual style, but separate it from every other cutout by at least 6% of the canvas width.
2. Do not let elements overlap, touch the frame edge, or include green in a foreground element. Keep shadows close to their own element.
3. Save the approved plate as `assets/source/scene-01-elements-green.png`.
4. Use `scripts/extract_green_elements.py` to key the green locally and export one transparent PNG per disconnected element into `assets/layers/scene-01/`.
5. Check every output on a checkerboard or contrasting background. If the generator fused two elements, regenerate the plate with greater separation; do not crop a fused image by guesswork.
6. Build the finished full-frame background separately under `assets/keyframes/` and animate the extracted PNGs in HyperFrames.

If local green keying cannot preserve a complex edge, request a manually prepared alpha PNG or revise the source plate.

## Codex built-in route

Use the installed `imagegen` skill and built-in image-generation tool. Generate one distinct scene or asset per call. Do not request unrelated scenes as a single grid.

For every generation:

1. Use the approved style frame as the first style reference when available.
2. Use the previous approved scene as a continuity reference when useful.
3. State the current scene's unique environment, visual center, layer plan, paper material, halftone, edge, shadow, palette, and negative constraints in full.
4. Treat supplied photos only as references or scene assets. Do not anchor the whole film around one portrait or product image.
5. Avoid important baked-in text. Put exact labels, dates, URLs, logos and CTA copy in the scene card for deterministic overlay later.
6. Inspect the result before accepting it.
7. Copy the selected project-bound file into `assets/keyframes/`; never leave it only in Codex's generated-image directory.
8. Record the final prompt, source and path in the manifest.

For independent transparent cutouts, use the local chroma-green route above by default. Validate alpha and save the result under `assets/layers/<scene>/`.

## Manual route

Before accepting an imported still, validate:

- file exists and opens;
- width, height and aspect match the project;
- no unintended watermark;
- exact text is correct or intentionally absent;
- character, hero prop and required foreground pieces can be separated if the motion plan needs layers;
- style matches the approved anchor;
- the semantic action has a readable start and result state.

Name finished frames `scene-01-a.png`, `scene-01-b.png`, and so on. Preserve editable source files separately when provided; do not overwrite them.

## Manifest schema

```json
{
  "still_source": "codex_builtin",
  "frames": [
    {
      "scene": 1,
      "shot": "a",
      "path": "assets/keyframes/scene-01-a.png",
      "source": "codex_builtin",
      "prompt_path": "prompts/scene-01-a.md",
      "approved": true
    }
  ]
}
```

Use this additional layer manifest for a chroma-green plate:

```json
{
  "scene": 1,
  "source_plate": "assets/source/scene-01-elements-green.png",
  "key": {"color": "0,255,0", "tolerance": 95},
  "layers": [
    {"component": 1, "path": "assets/layers/scene-01/component-01.png", "approved": true}
  ]
}
```

## Local boundary

Keep all approved stills inside the project. Animate them locally with Remotion, HyperFrames, or another explicitly approved local tool. Do not upload frames to Atlas.
