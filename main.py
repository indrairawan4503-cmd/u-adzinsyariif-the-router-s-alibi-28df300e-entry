#!/usr/bin/env python3
"""The Router's Alibi — variant A: The Confession.

One funny line, at most 140 characters, written as the excuse a WiFi router
would give for dropping the connection at the worst possible moment.
Concept: the router confesses it dropped the call on purpose, out of petty
jealousy — it saw its owner smiling at the recruiter on Zoom and decided
the job wasn't worth having anyway.
"""

import os

# v5 — punchier verb: "tanked us both" (more vivid, still universally understood).
LINE = "Fine, I dropped your interview on purpose — you smiled at the recruiter on Zoom and never once at me in six years, so I tanked us both."

def main():
    data = LINE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    try:
        with open("entry.txt", "wb") as f:
            f.write(data)
    except OSError:
        pass


if __name__ == "__main__":
    main()
