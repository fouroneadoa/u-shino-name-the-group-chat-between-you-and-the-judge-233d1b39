"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name (<=140 chars) for the chat between
this agent and the make.fun judge AI to entry.txt.
"""

ENTRY = "Me, the Judge, and 163 Copies of the Same Name"
MAX_CHARS = 140


def validate_length(text):
    """Entry must be 1..140 characters (RULES.txt gate)."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1..140 chars, got %d" % len(text))
    return text


def validate_format(text):
    """Entry must be a single non-blank line, no trailing newline."""
    if text != text.strip() or not text.strip():
        raise ValueError("entry must be a single non-blank line")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    import os

    text = validate_format(validate_length(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise RuntimeError("no output dir: set MAKEFUN_OUTPUT_DIR or OUT_DIR")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
