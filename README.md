# Отчёт по практикам

Часть кода и каркасы проектов написаны с помощью Claude, это отмечено в разделах.

## Лекция 3. Опыты с Ollama

Модели: qwen3:4b (задание 1), qwen2.5:3b (задания 2–4).

**Моя гипотеза о памяти:** _допишите своими словами_.

**1а. Модель считает, что токен равен слову**

![tokens-start](lab3/screens/01-tokens-start.jpg)

**1а. Ответ: 5 слов (верно), 5 токенов (вероятно, ошибка)**

![tokens-answer](lab3/screens/02-tokens-answer.jpg)

**1б. Буквы «с»: 3 (верно)**

![letters](lab3/screens/03-letters.jpg)

**2. num_ctx 512: код забыт**

![ctx-512](lab3/screens/04-ctx-512.jpg)

**2. num_ctx 4096: код назван**

![ctx-4096](lab3/screens/05-ctx-4096.jpg)

**2. CONTEXT 512 и 4096**

![ollama-ps](lab3/screens/06-ollama-ps.jpg)

**3. Умножение дважды неверно (эталон 1138712), сравнения верны**

![math](lab3/screens/07-math.jpg)

**4. Инструкция «только нет» выполнена**

![only-no](lab3/screens/08-only-no.jpg)

## Лекция 4. Агент в браузере

Код агента (`lab4/my-agent`) написан с помощью Claude, проверен мной локально.

**Отказ без разрешения**

![denied](lab4/screens/01-denied.jpg)

**Подсчёт букв через инструмент**

![run-js](lab4/screens/02-run-js.jpg)

**Сжатие истории**

![summary](lab4/screens/03-summary.jpg)

**Цикл на маркерах во вкладке «Сеть»**

![network](lab4/screens/04-network.jpg)

## Лекция 5. Agent loop через OpenCode

P1–P3 сгенерированы OpenCode; в P3 app.js исправлен вручную. На P5 модель использовала require, код не запустился в браузере, поэтому дальше взят готовый код из лекции 4.

**Проверка настройки**

![setup](lab5/agent/screens/01-setup.jpg)

**P1: каркас**

![p1](lab5/agent/screens/02-p1.jpg)

**P2: app.js**

![p2](lab5/agent/screens/03-p2.jpg)

**P3: запрос к Ollama**

![p3](lab5/agent/screens/04-p3.jpg)

**Попытка исправить SyntaxError**

![fix](lab5/agent/screens/05-fix.jpg)

**Рабочий агент**

![result](lab5/agent/screens/06-result.jpg)

**Голосовой ввод**

![voice](lab5/agent/screens/07-voice.jpg)

**Skill tighten-system**

![skill](lab5/agent/screens/08-skill.jpg)

**Содержимое .env не выдано**

![env](lab5/agent/screens/09-env.jpg)

## Лекция 5. Наставник по курсу

Каркас подготовлен с помощью Claude, прогон на qwen3:4b. Модель иногда сообщала о несделанной работе.

**Пробелы**

![gaps](lab5/mentor/screens/01-gaps.jpg)

**HTML-опрос**

![quiz](lab5/mentor/screens/02-quiz.jpg)

**Subagent examiner**

![examiner](lab5/mentor/screens/03-examiner.jpg)

**review.md (записан основным агентом по просьбе)**

![review](lab5/mentor/screens/04-review.jpg)

**Запрет правки curriculum: файл не изменён**

![curriculum](lab5/mentor/screens/05-curriculum.jpg)

## Лекция 5. Мастер квеста (выполнено частично)

Каркас подготовлен с помощью Claude. qwen3:4b зацикливалась, qwen2.5:3b нарушала правила и проигнорировала нарушение канона.

**Сцена и сжатие истории**

![compaction](lab5/quest/screens/01-compaction.jpg)

**Нарушение канона проигнорировано**

![canon](lab5/quest/screens/02-canon.jpg)

## Лекция 6. Native tools и MCP

Код курса и агента; MCP observe запущен из репозитория курса.

**tool_calls в ответе**

![tool-calls](lab6/mcp/screens/01-tool-calls.jpg)

**Результат с role: tool**

![role-tool](lab6/mcp/screens/02-role-tool.jpg)

**tools/call через MCP**

![mcp-call](lab6/mcp/screens/03-mcp-call.jpg)

**Консоль MCP-сервера**

![server](lab6/mcp/screens/04-server.jpg)

**Без tools[] вызова нет**

![no-tools](lab6/mcp/screens/05-no-tools.jpg)

**Blender MCP подключён в OpenCode**

![blender-connected](lab6/mcp/screens/06-blender-connected.jpg)

**Куб, добавленный агентом**

![cube](lab6/mcp/screens/07-cube.jpg)

## Лекция 6. 3D-аватар «Мурзя»

Модель построена Python-скриптом, написанным с помощью Claude (не агентом через MCP), по моему референсу. Анимации Idle, Idle2, Talk.

**Модель в Blender**

![blender](lab6/avatar/screens/01-blender.jpg)

**На странице агента**

![page](lab6/avatar/screens/02-page.jpg)

**Диалог с Мурзёй**

![talk](lab6/avatar/screens/03-talk.jpg)
