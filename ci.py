from pathlib import Path
import subprocess
import sys

for step in ("build", "test"):
    subprocess.run(["cargo", step, "--release", "--locked"], check=True)
binary = Path("build/release/hello" + (".exe" if sys.platform == "win32" else ""))
result = subprocess.check_output([str(binary)], text=True)
if result != "Hello, World!\n":
    sys.exit("Unexpected output: " + repr(result))
print(result, end="")
