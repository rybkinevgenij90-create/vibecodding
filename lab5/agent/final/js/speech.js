export function initSpeech(button, input, log) {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  button.onclick = () => {
    if (!SR) return log('Голосовой ввод не поддерживается этим браузером');
    const r = new SR(); r.lang = 'ru-RU';
    r.onresult = e => { input.value = e.results[0][0].transcript; };
    r.onerror = e => log('Микрофон: ' + e.error);
    r.start();
  };
}
