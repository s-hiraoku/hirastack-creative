# hirastack-creative work rules

- This repository holds creative skills (video) split out of [hirastack](https://github.com/s-hiraoku/hirastack). Development and design-verification skills stay in hirastack; do not add them here.
- Skills stay general: no fixed theme, character, tool or brand baked into a skill's instructions. Theme-specific prompts live only as clearly labelled worked examples under `skills/<skill>/examples/`, each naming its source, and the skill must not depend on them.
- Every `skills/*` directory is listed in `.claude-plugin/plugin.json` and has an eval case in `evals/<skill>/<case>/case.yaml`, written as JSON.
- Before you push, run what CI runs: `hirastack skills --root . --evals evals`, `python3 scripts/check_manifest.py`, `node --check skills/animated-infographic-video/scripts/render.mjs` and `python3 -m py_compile skills/ai-video-frame-fix/scripts/frame_fix.py`.
- Bump `version` in `.claude-plugin/plugin.json` when a merged change should reach plugin users; installed plugins update only on a new version.
- Commit/push/PR/merge follow the user's current authorization; skill invocation alone grants none of them.
- Do not commit generated videos, frames or credentials.
