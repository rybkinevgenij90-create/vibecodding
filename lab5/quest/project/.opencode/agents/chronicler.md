---
description: Ведёт краткую хронику сессии квеста
mode: subagent
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: edit
    resource: "chronicle/*"
    effect: allow
  - action: shell
    resource: "*"
    effect: deny
---

Прочитай lore/ и chronicle/. Кратко допиши chronicle/session.md: что сделал игрок и чем ответил мир. Новых локаций не добавляй, WORLD.md не меняй.
