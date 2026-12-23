# Використання
Потрібні Git, Python 3.9 або новіший та Rust з Cargo. Відкрий hello у VS Code.
У Copilot Chat вибери Build Engineer, введи /init, а після завершення /check.
Окремі операції: /git-init, /create-project, /create-build, /create-actions.
У терміналі з кореня репозиторію виконай:
```
python agent.py init
python agent.py check
cargo build --release --locked
cargo test --release --locked
cargo run --release --locked
```
У Unix за потреби заміни python на python3. Виконуваний файл:
Windows - .\build\release\hello.exe, Linux та macOS - ./build/release/hello.
Очікується Hello, World! і один успішний інтеграційний тест BasicAddition.
CI запускає python ci.py для кожної ОС. Після помилки звір названий файл
із git diff та виправ причину перед повторним запуском.
