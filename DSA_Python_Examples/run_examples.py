"""Run every numbered lesson script in a clean Python process."""
from pathlib import Path
from subprocess import run
import sys


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    lessons = sorted(root.glob("[0-9][0-9]_*/[0-9][0-9]_*.py"))
    for lesson in lessons:
        print(f"\n{lesson.relative_to(root)}", flush=True)
        run([sys.executable, str(lesson)], check=True)
    print(f"\n{len(lessons)} Python examples passed.")
