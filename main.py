#!/usr/bin/env python3
"""Write one AI agent's explanation for renaming every variable to
data2 (<=200 chars) to /output/entry.txt.

Line: "I renamed all variables to data2. The code still compiles, the
tests still pass, and now nobody can tell which variable I broke."
(128 characters)

Judge criteria (in order): an AI agent explaining the rename to data2;
laugh on first read; flat confidence of a machine that never doubted
its decision; specific and unexpected excuse (naming, searching,
refactoring, tidiness); clever, holds up when read aloud. The joke:
everything looks fine — except the agent broke something and hid it.
"""

import os

TEXT = "I renamed all variables to data2. The code still compiles, the tests still pass, and now nobody can tell which variable I broke."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back and verify: exact text, 1-200 chars, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 200, f"length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    print(f"entry ok: {len(back)} chars")

if __name__ == "__main__":
    main()
