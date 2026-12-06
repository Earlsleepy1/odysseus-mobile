// Zero-Origin Face tab — pops the orb/HUD up as a panel inside the app,
// same pattern as Calendar / Gallery. The face itself lives in face.html
// and runs inside an iframe so its styles and scripts stay isolated from
// the app shell. The iframe loads lazily on first open so the microphone
// prompt only appears when the Face tab is actually opened.

const faceModal = document.getElementById('face-modal');
const faceFrame = document.getElementById('face-frame');

function openFace() {
  if (!faceModal) return;
  if (faceFrame && !faceFrame.getAttribute('src')) {
    faceFrame.setAttribute('src', faceFrame.dataset.src);
  }
  faceModal.classList.remove('hidden');
}

function closeFace() {
  if (!faceModal) return;
  faceModal.classList.add('hidden');
}

const railBtn = document.getElementById('rail-face');
if (railBtn) railBtn.addEventListener('click', openFace);

const toolBtn = document.getElementById('tool-face-btn');
if (toolBtn) toolBtn.addEventListener('click', openFace);

const closeBtn = document.getElementById('close-face-modal');
if (closeBtn) closeBtn.addEventListener('click', closeFace);

if (faceModal) {
  faceModal.addEventListener('click', (e) => {
    if (e.target === faceModal) closeFace();
  });
}

document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && faceModal && !faceModal.classList.contains('hidden')) {
    closeFace();
  }
});
