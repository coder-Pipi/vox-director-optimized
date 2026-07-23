# Local cutout motion

Use this route for extracted transparent PNG layers when a beat needs exact local control. It adapts the bundled Vox beat-layer rules to a deterministic local compositor; do not call an image-to-video model.

## Motion contract

- Keep every cutout rigid, flat paper. Never morph, redraw, bend, warp, or apply perspective rotation.
- Keep camera motion separate from element motion.
- Pick one camera move: `static`, `push_in`, `pull_out`, `pan`, `tilt`, or `parallax`. Implement it only with uniform scale and x/y translation.
- Give every beat one semantic hero action timed to the matching narration phrase. Use secondary movement only to support that action.
- Alternate adjacent camera-move families. Reserve a near-static scene for a key fact or payoff.
- Keep exact text as a stable local HTML layer, never as a moving cutout.

## Layer choreography

For each beat, divide the timeline into three phases:

1. **Build:** elements enter from a meaningful source — a coin slides from a purse, a book rises from a stack, a person enters from the side.
2. **Living hold:** two to four layers have small, independent paper-native motion: ±1–3 degree pivot, tiny vertical bob, gentle parallax, or brief shadow drift.
3. **Semantic action:** the visible cause and result happen once: coins scatter, a hand passes an object, a document stamps down, a foreground object masks a reveal.

Use these element verbs: `slide_in`, `rise`, `drop`, `pop`, `pivot`, `sway`, `flutter`, `scatter`, `stack`, `reveal_behind`, `mask_pass`, `exit`. Do not use the same hero verb in adjacent beats without a narrative reason.

## Occlusion and crop safety

Use z-order and transparent PNG masks for occlusion: background → distant cutouts → hero → information → foreground mask. An element that moves behind a market stall, hand, label, or paper strip must be placed below that foreground layer from the start; do not fake it by rectangular cropping.

Every extracted component PNG has a rectangular canvas but a component-specific alpha mask. Its transparent padding may overlap another component's crop without carrying that neighbor's pixels. If two source elements touch, regenerate the green plate with separation instead of trying to split them later.

## Motion-plan schema

Save `motion-plans/beat-01.json` before implementation:

```json
{
  "beat": 1,
  "camera": {"move": "push_in", "start": 0, "end": 4.8, "scale": [1, 1.06]},
  "layers": [
    {"id": "money", "z": 3, "action": "slide_in", "start": 0.2, "end": 0.8, "from": [-360, 0], "to": [0, 0]},
    {"id": "hand", "z": 4, "action": "mask_pass", "start": 1.2, "end": 2.3, "from": [0, 0], "to": [260, 0]},
    {"id": "book", "z": 2, "action": "pivot", "start": 2.4, "end": 4.2, "rotation": [-2, 2]}
  ],
  "semantic_action": {"at": 1.8, "meaning": "money changes hands"}
}
```

## Implementation

Use Remotion or another explicitly selected deterministic local compositor. With Remotion, make each beat a React scene component and drive values from `useCurrentFrame()` and `interpolate()` or `spring()`. Animate only `translateX`, `translateY`, `scale`, `rotate`, and `opacity`; pre-calculate layout values and never use random or wall-clock time. Keep every PNG on an absolute-positioned layer with an explicit `zIndex` so foreground masks create real occlusion.

Use one scene component per beat, render scenes independently, inspect one representative frame plus the semantic-action frame, then assemble locally. Reuse only generic dependency and render configuration from earlier projects; do not copy topic-specific choreography, timing, camera language, or animation components as a quality reference.

Source patterns: bundled `references/beat-layer.md`, adapted for local cutouts; deterministic frame-based composition.
