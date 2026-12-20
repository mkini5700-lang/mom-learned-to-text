"""Mom Just Learned to Text: The One-Liner entry.

Writes a single deterministic text message to entry.txt in the output
directory named by OUTPUT_DIR or MAKEFUN_OUTPUT_DIR (default /output).
Standard library only; no network access.

Revision note: the tournament winner was tightened after a re-judge
against the runner-up. The dictation leak now lands in three fast
beats -- the leaked complaint, the all-caps panic, and the too-sweet
cover-up signed "-Mom" -- with every word earning its place.
"""

import os
import tempfile
from pathlib import Path

ENTRY = "Siri, tell Jake he never calls. NO, don't send that. Hi honey!! -Mom"


def output_dir() -> Path:
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        raw = (os.environ.get(name) or "").strip()
        if raw:
            return Path(raw)
    return Path("/output")


def main() -> None:
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be one non-blank line of 1-120 characters")

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(ENTRY.encode("utf-8"))
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
