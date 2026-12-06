# Changes made by Brian Bender in this repository

The AGPL-3.0 license asks modified versions to state what was changed.
This is that record. (Newest last; dates are when the change landed.)

## 2026 — security fixes (via Aikido autofix pull requests)

- Merged pull requests **#3, #5, #6** — Aikido security fixes.
- Merged pull request **#4** (2026-12-03) — "[Aikido] AI Fix for Potential
  file inclusion attack via reading file." Added path-traversal checks in
  `core/atomic_io.py`, `mcp_servers/email_server.py`,
  `routes/email_helpers.py`, `routes/email_routes.py`,
  `routes/mcp_routes.py`, `routes/upload_routes.py`,
  `scripts/pr_blocker_audit.py`, and
  `services/research/research_handler.py`. The PR had conflicts with the
  `dev` branch; they were resolved by keeping dev's equivalent guards
  where dev already had them and keeping the one guard dev was missing
  (`routes/mcp_routes.py`, blocking `..` in OAuth key/token file paths).

## 2026-12-03 — project paperwork

- Added this `zero origin/` folder (attribution, copyright, change log,
  license notes).

## 2026-12-06 — Zero-Origin look applied to this repository

- Display branding changed from "Odysseus" to **Zero-Origin** in the
  web UI only: page titles, sidebar brand, welcome name, chat input
  placeholder, the assistant's displayed role name in chat, the login
  page, settings brand labels, and the web app manifest name.
- Added a built-in **Zero-Origin theme** (all-blue palette taken from
  Brian's Zero-Origin Android client: deep blue `#0a2a5e`, darker blue
  `#061b40`, medium blue `#1565c0`, light blue `#42a5f5`, pale blue
  `#bbdefb`) and made it the default theme for fresh installs.
- **No code behavior changed**: internal identifiers, storage keys,
  function names, routes, and the "Odysseus" character persona preset
  are untouched — this codebase stays different code from Brian's PC
  install; only the look matches. The sail/boat icon is unchanged
  (Brian's Zero-Origin launcher uses a sail icon too).
- **2026-12-06 (later) — Face tab added.** Brian's all-blue orb/HUD face
  (his JARVIS-style prototype) now lives inside the app as a pop-up
  panel, opened from a new "Face" button in the icon rail and the
  sidebar tools list — the same pattern as Calendar and Gallery. Added
  `static/face.html` (the face itself, unchanged) and
  `static/js/face.js` (open/close wiring; the face runs in an iframe so
  its code stays separate from the app's, and it loads only when the
  tab is first opened). The panel is registered with the app's modal
  manager and has a rail hover label. One supporting server change in
  `core/middleware.py`: the face page gets the same kind of narrow
  framing exception the document PDF preview already uses —
  `X-Frame-Options: SAMEORIGIN` and `frame-ancestors 'self'` for
  `/static/face.html` only, with a content-security policy that also
  lets the page call the local Zero-Origin bridge on port 8082. Every
  other page keeps the default deny-framing headers. No existing
  behavior changed.
- **2026-12-06 (later still) — Face source also kept in this folder.**
  At Brian's direction, a copy of the Face source (`face.html`,
  `face.js`, with its own README) lives in `zero origin/face/` — his
  part of the repository. The app's served copies stay in `static/`;
  the two are the same files and should be kept in step. The face is
  app/UI code, not part of his Zero Origin AI model.
- **2026-12-06 (later still) — All of Brian's code gathered in
  `zero origin/code/`.** At Brian's direction, copies of every file
  his changes live in — the Zero-Origin look files and the Face tab
  wiring, 12 files — are kept together in `zero origin/code/` with a
  README mapping each copy to the live file the app runs. The live
  copies stay in their normal places; nothing about how the app runs
  changed. The standalone face prototype's launcher (`app.py`) was
  also added to `zero origin/face/` so that set is complete.
- **2026-12-06 (later still) — Zero-Origin header on the GitHub front
  page.** At Brian's direction, the repository's main README now opens
  with his own header — a blue Zero-Origin wordmark
  (`zero origin/zero-origin-wordmark.svg`), his tagline, and links to
  his part of the repo — added above the original Odysseus README,
  which is kept in full below it with its attribution. The same banner
  tops this folder's README. Presentation only.

## Applied in Brian's installed PC copy only (not this repository)

- Local model wiring: Brian's own **Zero Origin** model set as the
  primary model (local endpoint), with a local Qwen model as backup.
  No cloud AI providers are used in his setup.

## Not part of this codebase

- The **Zero Origin model itself** — Brian's own from-scratch local AI —
  is a separate project of his. This app only connects to it as a local
  model endpoint, the same way it connects to any local model.
