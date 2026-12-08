"""The Honest Printer: write the office joke entry to entry.txt."""
import os
from pathlib import Path

ENTRY = "Our printer only works when nobody needs it, making it our most honest colleague: like everyone else here, it performs beautifully until there is a deadline."

# Exactly one sentence, so the deadline punchline closes the joke.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
