---
name: build-and-test
description: Налаштуй складання і тест.
---
Вхід (приклад): src/main.rs, add(2, 3).
Очікувані файли: Cargo.toml, src/lib.rs, tests/add.rs, ci.py, конфігурація Cargo.
Перевірка: Запусти python ci.py. Перевір BasicAddition і результат 5.
Помилка: помилка компіляції або сума не дорівнює 5. Зупинись і покажи причину без перезапису.
