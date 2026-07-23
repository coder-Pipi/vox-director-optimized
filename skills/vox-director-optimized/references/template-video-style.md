# Template video style baseline

This is the default video-language reference derived from the first 20 seconds of a user-supplied paper-collage template video, reviewed on 2026-07-20. It defines pacing and motion grammar, not its football subject matter, historical setting, exact palette, or copied artwork.

## What to reproduce

- Make a dense editorial paper collage: layered cut-paper figures, props, framed paper panels, tape, paper shadows, print grain, headline and small newspaper-like information pieces.
- Keep title strips, frames, tape, and exact text stable. Use React text overlays for wording that must be correct.
- Create one complete collage composition per beat, then obtain a wide and a detail shot by moving the Remotion camera/crop over that composition. Do not generate a new image merely for each camera crop.
- Let a shot hold long enough to read, then cut decisively to a new composition. The reference changes composition about every 5–7 seconds across its opening 20 seconds.
- Use slow, intentional push-ins or horizontal pans inside a composition. Use the camera to guide attention from a wide historical tableau to one telling detail.
- Animate only the narrative-bearing layers: a ball travels, a hand passes an object, a crowd advances, a foreground paper strip masks a reveal. Support these with restrained parallax or paper sway; do not make every object float continuously.

## Motion rhythm

For a 5–7 second beat:

1. **0–1s:** establish the wide collage or arrive from the prior cut.
2. **1–4s:** slow camera move toward the relevant area; one hero cutout may perform the spoken action.
3. **4–6s:** land on a detail or result state; let the viewer read it.
4. **end:** hard cut or a short paper-strip/wipe transition into a genuinely new composition.

Use adjacent shots to alternate attention modes: `wide tableau → detail crop → new wide tableau`. Do not repeat the same push-in on every beat.

## Remotion implementation rules

- Build an overscanned scene canvas, then move a parent camera wrapper with `translateX`, `translateY`, and uniform `scale`; never simulate depth with perspective warp.
- Keep cutouts on named, absolute-positioned layers. Use `zIndex` for true foreground occlusion.
- Derive wide and detail framing from the same scene coordinates. Preserve the subject's final assembled layout between shots.
- Use a hard cut for a change of time, place, claim, or visual metaphor. Use a wipe only when a paper object or strip has a reason to cross the frame.
- Default to 16:9 / 24fps only when the user has not specified an output format; adapt aspect and frame rate to the actual delivery platform.

## Avoid

- Continuous whole-frame wobble;
- image-to-video generation, morphing, or re-drawn assets;
- an unrelated decorative flyer in every scene;
- a fresh generated image for every close-up;
- unstable baked text or crowded unreadable layouts.
