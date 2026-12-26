export const BASE = 'http://127.0.0.1:11434';
export const MODEL = 'qwen3:4b';
export async function chat(messages, tools) {
  const r = await fetch(BASE + '/api/chat', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ model: MODEL, messages, tools, stream: false, think: false })
  });
  if (!r.ok) throw new Error('Ollama ' + r.status + ': ' + await r.text());
  const message = (await r.json()).message;
  message.content = (message.content || '').split('</think>').pop().trim();
  return message;
}
