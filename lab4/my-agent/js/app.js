import { run, SYSTEM } from './agent-loop.js';
import { info, summarize } from './context.js';
import { initSpeech } from './speech.js';
const $ = id => document.getElementById(id);
let messages = [{ role: 'system', content: SYSTEM }];
const log = t => { $('log').textContent += t + '\n'; $('log').scrollTop = 1e9; };
const update = () => { $('ctxInfo').textContent = info(messages); };
async function busy(job) {
  $('send').disabled = $('summarize').disabled = true;
  try { await job(); } catch (e) { log('Ошибка: ' + e.message); }
  $('send').disabled = $('summarize').disabled = false; update();
}
$('send').onclick = () => {
  const text = $('prompt').value.trim();
  if (!text) return;
  $('prompt').value = ''; log('Вы: ' + text);
  messages[0] = { role: 'system', content: $('native').checked ? 'Ты помощник. Отвечай по-русски, кратко. Для вычислений и подсчёта букв всегда вызывай инструмент run_js.' : SYSTEM };
  messages.push({ role: 'user', content: text });
  busy(() => run(messages, { native: $('native').checked, allowed: () => $('allowTools').checked, log, update }));
};
$('summarize').onclick = () => busy(async () => { messages = await summarize(messages); log('История сжата: ' + messages[1].content); });
initSpeech($('mic'), $('prompt'), log);
update();
