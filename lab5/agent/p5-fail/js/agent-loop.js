const SYSTEM = require('./system.md');
let messages = [];
let steps = 0;

while (steps < 5) {
  const toolResult = executeTool('run_js', { code: 'console.log("Step " + steps)' });
  messages.push(toolResult);
  steps++;
}