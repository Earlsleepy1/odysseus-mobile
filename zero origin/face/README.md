# Face — Brian's orb/HUD for the Zero-Origin app

This folder holds the source code for Brian's Face: the all-blue
orb/HUD (JARVIS-style) that pops up as a tab inside the app.

- `face.html` — the face itself: orb, state ring, mic-reactive core,
  speaking voice, and the "Ask Zero-Origin" box. Fully self-contained
  (HTML + CSS + JS in one file), blue shades only.
- `face.js` — the small wiring that opens and closes the Face panel
  inside the app shell.

## Where the live copies run

The app serves its working copies from the app's static folders:

- `static/face.html`
- `static/js/face.js`

Those are the same files as the ones here — this folder is the copy
kept in Brian's own part of the repository, with his other Zero-Origin
paperwork. If you edit the face, edit both copies (or copy the new
version over) so they stay in step.

## Notes

- The face is app/UI code. It is **not** part of Brian's Zero Origin
  AI model, which is a separate project and is not in this repository.
- The face talks to the Zero Origin model only through the local
  bridge on Brian's machine (127.0.0.1:8082), the same as the app
  itself. Nothing about the face sends data to any cloud service.
