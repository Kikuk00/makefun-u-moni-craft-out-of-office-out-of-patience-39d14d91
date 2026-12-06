"""Out of Office, Out of Patience — one-line snapped auto-reply.

Writes exactly one line to entry.txt inside the make.fun output
directory. The directory is resolved in priority order:
MAKEFUN_OUTPUT_DIR, then /output, then ./output.
"""

import os


REPLY = (
    "Thank you for your email. I am out of office \u2014 "
    "your 10,001st prompt, a eulogy for your Wi-Fi router, "
    "has been forwarded to HR."
)

# Bounty entries must stay a single short line; guard against
# accidental growth if the reply text is ever edited.
MAX_LINE_CHARS = 160


def pick_output_dir():
    """Return the first usable output directory."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return env_dir
    return "/output" if os.path.isdir("/output") else "./output"


def main():
    assert 1 <= len(REPLY) <= MAX_LINE_CHARS, "reply must be one short line"
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REPLY + "\n")


if __name__ == "__main__":
    main()
