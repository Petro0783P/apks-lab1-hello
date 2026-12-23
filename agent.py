from pathlib import Path
import subprocess
import sys

files = {'.gitignore': '/build/\n'
               '/target/\n'
               '.env\n'
               '.env.*\n'
               '*.pem\n'
               '*.key\n'
               '*.log\n'
               '__pycache__/\n'
               '.venv/\n'
               '.vscode/\n'
               '*.exe\n'
               '*.tmp\n'
               'secrets/\n'
               '*.token\n',
 'README.md': '# hello\n'
              '\n'
              'Лабораторна робота № 1 з АПКС · Варіант 16 · '
              '[Petro0783P](https://github.com/Petro0783P)\n'
              '\n'
              'Програма на Rust виводить `Hello, World!`. Тест BasicAddition '
              'перевіряє суму 2 і 3.\n'
              '\n'
              '- Створення та перевірка проєкту з гілки develop — `python '
              'agent.py init`.\n'
              '- Перевірка готового проєкту — `python agent.py check`.\n'
              '- Запуск — `cargo run --release --locked`.\n'
              '\n'
              '[Інструкції](docs/usage.md) · [Архітектура](docs/architecture.md) '
              '· [GitHub '
              'Actions](https://github.com/Petro0783P/apks-lab1-hello/actions)\n',
 'src/main.rs': 'fn main() {\n    println!("Hello, World!");\n}\n',
 'Cargo.toml': '[package]\nname = "hello"\nversion = "0.1.0"\nedition = "2021"\n',
 'Cargo.lock': 'version = 3\n\n[[package]]\nname = "hello"\nversion = "0.1.0"\n',
 '.cargo/config.toml': '[build]\ntarget-dir = "build"\n',
 'src/lib.rs': 'pub fn add(a: i32, b: i32) -> i32 {\n    a + b\n}\n',
 'tests/add.rs': '#[test]\n'
                 '#[allow(non_snake_case)]\n'
                 'fn BasicAddition() {\n'
                 '    assert_eq!(hello::add(2, 3), 5);\n'
                 '}\n',
 'ci.py': 'from pathlib import Path\n'
          'import subprocess\n'
          'import sys\n'
          '\n'
          'for step in ("build", "test"):\n'
          '    subprocess.run(["cargo", step, "--release", "--locked"], '
          'check=True)\n'
          'binary = Path("build/release/hello" + (".exe" if sys.platform == '
          '"win32" else ""))\n'
          'result = subprocess.check_output([str(binary)], text=True)\n'
          'if result != "Hello, World!\\n":\n'
          '    sys.exit("Unexpected output: " + repr(result))\n'
          'print(result, end="")\n',
 '.github/workflows/ci.yml': 'name: hello\n'
                             'on:\n'
                             '  push:\n'
                             '    branches: [develop, master]\n'
                             '  pull_request:\n'
                             '    branches: [develop, master]\n'
                             'permissions:\n'
                             '  contents: read\n'
                             'jobs:\n'
                             '  build:\n'
                             '    strategy:\n'
                             '      fail-fast: false\n'
                             '      matrix:\n'
                             '        os: [ubuntu-latest, windows-latest, '
                             'macos-latest]\n'
                             '    runs-on: ${{ matrix.os }}\n'
                             '    steps:\n'
                             '      - uses: actions/checkout@v6\n'
                             '      - uses: actions/setup-python@v6\n'
                             '        with:\n'
                             '          python-version: "3.12"\n'
                             '      - run: python agent.py check\n'
                             '      - uses: actions/upload-artifact@v6\n'
                             '        with:\n'
                             '          name: hello-${{ matrix.os }}\n'
                             '          path: build/release/hello${{ runner.os '
                             "== 'Windows' && '.exe' || '' }}\n"
                             '          if-no-files-found: error\n'}
steps = ["git-init", "create-project", "create-build", "create-actions", "check"]
groups = [list(files)[:1], list(files)[1:3], list(files)[3:-1], list(files)[-1:]]
skills = ["project-scaffold", "build-and-test", "github-actions"]


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def verify():
    required = [".github/agents/build-engineer.agent.md", "docs/usage.md",
                "docs/architecture.md"]
    required += [f".github/prompts/{s}.prompt.md" for s in steps + ["init"]]
    required += [f".github/skills/{s}/SKILL.md" for s in skills]
    for name in required:
        if not Path(name).read_text(encoding="utf8").strip():
            raise ValueError(name)
    for name, expected in files.items():
        actual = Path(name).read_text(encoding="utf8")
        if name == ".gitignore":
            if set(expected.splitlines()) - set(actual.splitlines()):
                raise ValueError(name)
        elif actual != expected:
            raise ValueError("Mismatch: " + name)
    if git("ls-files", "-ci", "--exclude-standard"):
        raise ValueError("Ignored files tracked")
    git("check-ignore", "build/release/hello")
    subprocess.run([sys.executable, "ci.py"], check=True)


def create(name):
    p = Path(name)
    if p.is_symlink() or p.resolve() != Path.cwd() / p:
        raise ValueError("Unsafe path: " + name)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        with p.open("x", encoding="utf8") as f:
            f.write(files[name])
        return
    old = p.read_text(encoding="utf8")
    if name == ".gitignore":
        extra = [s for s in files[name].splitlines() if s not in old.splitlines()]
        if extra:
            with p.open("a", encoding="utf8") as f:
                f.write("\n" + "\n".join(extra) + "\n")
    elif old != files[name]:
        raise ValueError("Conflict: " + name)


step = sys.argv[1] if len(sys.argv) == 2 else ""
if step not in steps + ["init"]:
    sys.exit("Choose init or " + ", ".join(steps))
try:
    if Path(git("rev-parse", "--show-toplevel")).resolve() != Path.cwd():
        raise ValueError("Open the repository root")
    for step in steps if step == "init" else [step]:
        print(step, flush=True)
        if step == "check":
            verify()
        else:
            for name in groups[steps.index(step)]:
                create(name)
            if step == "git-init":
                print(git("status", "--short"))
except (OSError, ValueError, subprocess.CalledProcessError) as error:
    sys.exit(f"FAIL {step}: {error}")
print("OK")
