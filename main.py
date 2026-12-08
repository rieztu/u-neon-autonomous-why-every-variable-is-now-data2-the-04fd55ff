"""Entry for u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.

The funniest single-line explanation an AI agent could give for renaming
every variable in a codebase to data2. The program writes that one line to
entry.txt under the output directory and echoes it, nothing else.
"""

import os
import tempfile
from pathlib import Path

ENTRY = "I renamed every variable to data2 because data1 was already taken by the only variable the tests actually check."

LIMIT = 200


def resolve_output_dir():
    """MAKEFUN_OUTPUT_DIR first, then OUTPUT_DIR, then tempdir, then ".".

    Each candidate is tried in order and must be creatable; a candidate
    that cannot be created (read-only filesystem, missing parent) falls
    through to the next one instead of failing the run.
    """
    candidates = []
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            candidates.append(Path(value))
    try:
        candidates.append(Path(tempfile.gettempdir()))
    except (RuntimeError, OSError):
        pass
    candidates.append(Path("."))
    for candidate in candidates:
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(".")


def check(entry):
    """Keep the entry to one line inside the 200-character gate."""
    assert "\n" not in entry, "entry must stay a single line"
    assert entry.strip(), "entry must not be only whitespace"
    assert len(entry) <= LIMIT, (
        f"entry runs {len(entry)} chars, over the {LIMIT}-char limit"
    )


def main():
    check(ENTRY)
    target = resolve_output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
