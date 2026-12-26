export async function chat(messages) {
  const response = await fetch('http://127.0.0.1:11434/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ model: 'qwen3:4b', stream: false, think: false, messages })
  });
  if (!response.ok) throw new Error('Ollama ' + response.status);
  return (await response.json()).message.content;
}