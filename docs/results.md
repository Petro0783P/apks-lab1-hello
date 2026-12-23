# Перевірка на Windows x86_64

- Rust 1.100.1, Cargo 1.100.1, профіль release.
- `python agent.py init` та повторний запуск — OK, робоча копія чиста.
- `python agent.py check` — OK. Тест BasicAddition пройдено (1 passed, 0 failed).
- `build/release/hello.exe` вивів Hello, World!
- `git check-ignore build/release/hello.exe` підтвердив ігнорування збірки.
- Контрольна помилка у src/main.rs — Mismatch під час check і Conflict під час init. Обидва коди завершення дорівнювали 1. Після виправлення check повернув 0.

[Запуски hello на GitHub](https://github.com/Petro0783P/apks-lab1-hello/actions/workflows/ci.yml)
