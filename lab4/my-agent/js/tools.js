export const schemas = [{ type: 'function', function: {
  name: 'run_js', description: 'Выполнить короткий JavaScript и вернуть результат',
  parameters: { type: 'object', properties: { code: { type: 'string' } }, required: ['code'] } } }];
export function execute(name, args, allowed) {
  if (name !== 'run_js') return 'ERROR: unknown tool';
  if (!allowed) return 'ERROR: tool execution denied by user';
  const printed = [], original = console.log;
  console.log = (...a) => printed.push(a.join(' '));
  try {
    const value = (0, eval)(args.code);
    return printed.length ? printed.join('\n') : String(value);
  } catch (e) { return 'ERROR: ' + e.message; }
  finally { console.log = original; }
}
