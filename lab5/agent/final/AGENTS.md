# my-agent
Учебный agent loop в браузере: Ollama /api/chat, один tool run_js. Без фреймворков, npm, Express и прокси.
Модули только в js/. id: log, prompt, send, mic, allowTools, summarize, ctxInfo.
Вызов инструмента: <<<TOOL>>>{"name":"run_js","arguments":{"code":"..."}}<<<END>>>. Не больше 5 шагов.
За один запрос меняй только названные файлы.
