"""Validate catalogue links and notebook structure without running training cells."""
import json
from pathlib import Path
import re
import sys


def check(root):
    catalogue = set(re.findall(r"[\w.-]+\.ipynb", (root / "README.md").read_text(encoding="utf-8")))
    notebooks = {p.name for p in root.glob("*.ipynb")}
    errors = [f"Missing notebook: {name}" for name in sorted(catalogue - notebooks)]
    errors += [f"Unlisted notebook: {name}" for name in sorted(notebooks - catalogue)]
    for name in sorted(notebooks):
        try:
            data = json.loads((root / name).read_text(encoding="utf-8-sig"))
            cells = data["cells"]
            if not isinstance(cells, list) or not any(
                c.get("cell_type") == "code" and "".join(c["source"]).strip() for c in cells
            ):
                errors.append(f"No code cells: {name}")
        except (KeyError, TypeError, ValueError, AttributeError, OSError):
            errors.append(f"Invalid notebook: {name}")
    return errors


if __name__ == "__main__":
    errors = check(Path(__file__).resolve().parent)
    print("\n".join(errors) or "Notebook catalogue and code cells verified.")
    sys.exit(bool(errors))
