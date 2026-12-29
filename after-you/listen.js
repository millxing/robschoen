const player = document.querySelector('audio');
const cues = Array.from(document.querySelectorAll('[data-start]'));
const marker = document.querySelector('#now');
let current;

function updateCue() {
  const active = cues.filter(cue => Number(cue.dataset.start) <= player.currentTime + .001).pop();
  if (!active || active === current) return;
  if (current) current.closest('tr').removeAttribute('aria-current');
  current = active;
  const row = active.closest('tr');
  row.setAttribute('aria-current', 'true');
  marker.querySelector('b').textContent = 'Bar ' + row.cells[1].textContent;
  marker.querySelector('span').textContent = row.cells[2].textContent;
}

for (const cue of cues) {
  const row = cue.closest('tr');
  row.addEventListener('click', () => {
    player.currentTime = Number(cue.dataset.start);
    player.play().catch(error => {
      if (error.name !== 'AbortError') marker.querySelector('span').textContent = 'Press play above or use the MP3 link below.';
    });
    updateCue();
  });
}
for (const event of ['timeupdate', 'seeked', 'loadedmetadata']) player.addEventListener(event, updateCue);
updateCue();
