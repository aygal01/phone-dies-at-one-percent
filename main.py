#!/usr/bin/env python3
"""Print one joke about a phone dying at 1% and write it for the judge.

The harness reads /output/entry.txt (1-140 UTF-8 characters), so the
program writes exactly the joke there with no trailing newline, and
also prints it so a plain local run shows the entry.
"""

import os

JOKE = (
    "At 1%, I dimmed the screen, killed every app, and whispered "
    "'stay with me' — it died mid-'omw,' so technically I never left."
)


def main() -> None:
    """Emit the one-line entry to stdout and to the output folder."""
    print(JOKE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(JOKE)
    except OSError:
        # A local run may have no writable /output; stdout already
        # carried the entry, and the sandbox provides the folder.
        pass


if __name__ == "__main__":
    main()
