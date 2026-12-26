import { chat } from './ollama.js';
export function info(messages) {
  const n = messages.reduce((s, m) => s + (m.content || '').length, 0), t = Math.round(n / 4);
  return `chars=${n}; roughTokens≈${t}; roughFill≈${Math.round(t / 4096 * 100)}%`;
}
export async function summarize(messages) {
  const text = messages.slice(1).map(m => m.role + ': ' + (m.content || JSON.stringify(m.tool_calls))).join('\n');
  const msg = await chat([{ role: 'user', content: 'Кратко перескажи диалог по-русски, сохрани факты, числа и цели:\n' + text }]);
  return [messages[0], { role: 'user', content: 'Краткое содержание прошлого диалога: ' + msg.content }];
}
