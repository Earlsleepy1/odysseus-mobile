# Brian's code — copies of every file his changes live in

Everything in this folder is a copy, kept in Brian's own part of the
repository (`zero origin/`), of the files that carry the work done for
him in this codebase:

- **The Zero-Origin look** (2026-12-06): the rebrand and the all-blue
  `zeroorigin` theme.
- **The Face tab** (2026-12-06): the orb/HUD pop-up panel. The face's
  own files (`face.html`, `face.js`) are kept next door in
  `zero origin/face/`; the files here carry the wiring that connects
  it into the app.

## What's here, and where the live copy runs

| File here | Live copy in the app |
| --- | --- |
| `index.html` | `static/index.html` |
| `login.html` | `static/login.html` |
| `manifest.json` | `static/manifest.json` |
| `app.js` | `static/app.js` |
| `theme.js` | `static/js/theme.js` |
| `sessions.js` | `static/js/sessions.js` |
| `keyboard-shortcuts.js` | `static/js/keyboard-shortcuts.js` |
| `chatRenderer.js` | `static/js/chatRenderer.js` |
| `chat.js` | `static/js/chat.js` |
| `slashCommands.js` | `static/js/slashCommands.js` |
| `modalManager.js` | `static/js/modalManager.js` |
| `middleware.py` | `core/middleware.py` |

The app runs the live copies from their normal places — that's how
the program finds them. These copies are Brian's set, gathered in his
part of the repo. If a file is edited, keep both copies in step.

What exactly Brian's changes are in each file is declared in
`zero origin/MY-CHANGES.md`. These files are still part of the app
codebase and stay under its AGPL-3.0 license, as recorded in
`zero origin/COPYRIGHT.md` — this folder is about keeping his work
together in one place, not about changing who owns what.
