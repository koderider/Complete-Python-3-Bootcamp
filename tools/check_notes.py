"""Run every ```python block in notes/*.md and fail if any raises.

Convention used in the notes:
  ```python  -> runnable, self-contained, checked by this script
  ```py      -> illustrative only (needs input, network, a newer Python, etc.)

Blocks in one file share a namespace, top to bottom, like notebook cells.
Usage:  python tools/check_notes.py [notes/some-file.md ...]
"""

from __future__ import annotations

import contextlib
import io
import re
import sys
import traceback
import types
from pathlib import Path

BLOCK = re.compile(r"^```python\n(.*?)^```", re.DOTALL | re.MULTILINE)
NOTES = Path(__file__).resolve().parent.parent / "notes"


def check(path: Path) -> list[str]:
    errors: list[str] = []
    module = types.ModuleType(f"notes_{path.stem.replace('-', '_')}")
    sys.modules[module.__name__] = module  # dataclasses etc. look the module up
    namespace = module.__dict__
    text = path.read_text(encoding="utf-8")
    for number, match in enumerate(BLOCK.finditer(text), 1):
        line = text[: match.start()].count("\n") + 1
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(match.group(1), f"{path.name}:{line}", "exec"), namespace)  # noqa: S102 - running the snippets is the point
        except Exception:  # noqa: BLE001 - report every failure
            errors.append(f"{path.name} block {number} (line {line}):\n{traceback.format_exc(limit=1)}")
    return errors


def main(argv: list[str]) -> int:
    files = [Path(a) for a in argv] or sorted(NOTES.glob("*.md"))
    failures = [e for f in files for e in check(f)]
    for failure in failures:
        print(failure)
    blocks = sum(len(BLOCK.findall(f.read_text(encoding="utf-8"))) for f in files)
    print(f"{blocks - len(failures)}/{blocks} runnable blocks passed in {len(files)} files")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
