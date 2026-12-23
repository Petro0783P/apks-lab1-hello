---
name: github-actions
description: Додай міжплатформний CI.
---
Вхід (приклад): ci.py, build/release/hello.
Очікувані файли: .github/workflows/ci.yml.
Перевірка: Звір три ОС, push і pull_request, запуск ci.py та артефакти.
Помилка: немає macos-latest. Зупинись і покажи причину без перезапису.
