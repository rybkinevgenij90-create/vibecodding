# my-agent
Учебный agent loop в браузере: Ollama /api/chat, tool run_js (маркеры <<<TOOL>>> или native tool_calls). Без фреймворков и npm.
Модули только в js/. SYSTEM в js/agent-loop.js совпадает с system.md.
Id: log, prompt, send, mic, allowTools, summarize, ctxInfo. Не ставить прокси и Express, не читать .env.
Запуск: python -m http.server 8000
