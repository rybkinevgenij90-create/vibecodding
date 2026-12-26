const v = document.createElement('model-viewer');
v.src = 'avatar.glb'; v.setAttribute('camera-controls', ''); v.animationName = 'Idle'; v.autoplay = true;
v.style.cssText = 'position:fixed;right:16px;bottom:16px;width:280px;height:340px';
document.body.appendChild(v);
let talking = false, n = 0;
const play = name => { v.animationName = name; v.updateComplete.then(() => v.play()); };
setInterval(() => { if (!talking) play(++n % 3 ? 'Idle' : 'Idle2'); }, 6000);
new MutationObserver(() => {
  const m = document.getElementById('log').textContent.match(/Агент: [^\n]*\n$/);
  if (!m) return;
  const u = new SpeechSynthesisUtterance(m[0].slice(7)); u.lang = 'ru-RU';
  u.onstart = () => { talking = true; play('Talk'); };
  u.onend = u.onerror = () => { talking = false; play('Idle'); };
  speechSynthesis.cancel(); speechSynthesis.speak(u);
}).observe(document.getElementById('log'), { childList: true, subtree: true });
