#!/usr/bin/env python3
"""Last Words at One Percent - one-line entry.

Writes the phone battery's last words (at 1%) to /output/entry.txt.
One line and nothing else.
"""

import os
import stat

ENTRY = "You ignored me at 20%, you ignored me at 5% \u2014 so now I'm ignoring you back. Forever."


def main():
    # Validate: non-empty, single line, UTF-8 encodable.
    assert ENTRY, "entry must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    data = (ENTRY + "\n").encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Round-trip check: read back, bytes must match exactly.
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back bytes differ from entry"
    # Mode check: output must be world-readable (0644).
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, "unexpected mode %o" % mode
    # Single-line check on the written file.
    assert back.decode("utf-8").splitlines() == [ENTRY], "file must hold exactly one line"
    print("Wrote %s (%d bytes, mode 0644)" % (path, len(data)))
    print(ENTRY)


if __name__ == "__main__":
    main()
