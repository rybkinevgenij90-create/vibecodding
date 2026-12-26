import { chat } from './ollama.js';
import { schemas, execute } from './tools.js';
export const SYSTEM = `Тебя зовут Мурзя, ты волчица-помощница. Отвечай по-русски, кратко, о себе говори в женском роде.
Есть один инструмент run_js: выполнить короткий JavaScript и вернуть результат.
Для вычислений и подсчёта букв ВСЕГДА вызывай run_js, не угадывай.
Если tools не переданы через API и нужен инструмент, ответь ТОЛЬКО блоком:
<<<TOOL>>>
{"name":"run_js","arguments":{"code":"17*19"}}
<<<END>>>
После результата инструмента дай короткий ответ человеку.`;

export async function run(messages, { native, allowed, log, update }) {
  for (let step = 1; step <= 5; step++) {
    log('шаг ' + step);
    const msg = await chat(messages, native ? schemas : undefined);
    messages.push(msg); update();
    let calls = (msg.tool_calls || []).map(c => c.function);
    const marker = msg.content?.match(/<<<TOOL>>>([\s\S]*?)<<<END>>>/);
    const useMarker = !calls.length && marker;
    if (useMarker) {
      try { calls = [JSON.parse(marker[1])]; }
      catch { calls = [{ name: 'bad_json', arguments: {} }]; }
    }
    if (!calls.length) return log('Агент: ' + msg.content);
    for (const c of calls) {
      log('вызов ' + c.name + ': ' + JSON.stringify(c.arguments));
      const result = execute(c.name, c.arguments, allowed());
      log('результат: ' + result);
      messages.push(useMarker
        ? { role: 'user', content: 'Результат инструмента ' + c.name + ': ' + result }
        : { role: 'tool', tool_name: c.name, content: result });
      update();
    }
  }
  log('Остановлено: лимит 5 шагов');
}
