# Vox Director Optimized

An approval-gated Codex skill for turning a topic or script into a Vox-inspired editorial paper-collage video project.

The workflow is narration-first: approve the script, lock timing to measured speech, approve one style frame and one motion prototype, then produce the remaining scenes in recoverable batches. It supports complete storyboard clips in Google Flow and deterministic local cutout animation.

## Highlights

- Narration-aligned scene timing and subtitles
- One clear visual claim and semantic action per scene
- Paper-collage prompting, continuity, and motion guidance
- Google Flow storyboard route
- Local chroma-green extraction and cutout-animation route
- Approval gates that reduce expensive rerenders
- No Atlas Cloud dependency and no paid background-removal API
- Portable project layout with no personal paths or content

## Install

### Option 1: Git clone

```bash
git clone https://github.com/coder-Pipi/vox-director-optimized.git
cd vox-director-optimized
mkdir -p ~/.codex/skills
cp -R skills/vox-director-optimized ~/.codex/skills/
```

Run the copy command only after entering the cloned repository.

### Option 2: Download ZIP

1. Click the green **Code** button on this repository page.
2. Select **Download ZIP**.
3. Extract `vox-director-optimized-main.zip`.
4. Locate `skills/vox-director-optimized`.
5. Copy the complete inner `vox-director-optimized` folder into `~/.codex/skills/`.
6. Restart Codex.

> The Skill is stored inside the repository's `skills/` directory. Copy the complete inner
> `vox-director-optimized` folder—not only `SKILL.md`, and not the whole repository folder as one Skill.

Verify that this file exists after installation:

```text
~/.codex/skills/vox-director-optimized/SKILL.md
```

Restart Codex if the skill is not discovered immediately. Invoke it explicitly with:

```text
Use $vox-director-optimized to turn my topic into an approval-gated paper-collage video project.
```

The skill provides production direction and a local extraction helper. Image generation, narration, Google Flow, Remotion, HyperFrames, FFmpeg, or an editor are used only when selected and available in the user's environment.

## Privacy and uploads

Project files stay in the user's chosen workspace. The skill forbids Atlas Cloud and requires disclosure and approval of exact files before any Google Flow or other cloud upload.

## Credits and license

This is a derivative workflow inspired by and adapted from [Alisa0808/vox-director](https://github.com/Alisa0808/vox-director).

The upstream project is licensed under the MIT License:

> Copyright (c) 2026 Atlas Cloud

See [LICENSE](LICENSE) for the complete license text.
