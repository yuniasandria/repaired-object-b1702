#!/usr/bin/env python3
"""Two-line image prompt entry for repaired object bounty."""
import os

LINE1 = "Arm's-length photo, subject off-centre in hard window light, one repaired object close, room untidied."
LINE2 = "A glued repair seam in side light."

def get_output_path():
    """Determine output path from ENTRY_OUT or default."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out is None:
        return "/output/entry.txt"
    if os.path.isdir(entry_out) or not entry_out.endswith(".txt"):
        return os.path.join(entry_out, "entry.txt")
    return entry_out

def main():
    output_path = get_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    content = LINE1 + "\n" + LINE2 + "\n"
    assert len(content) <= 140, f"Entry too long: {len(content)} chars (max 140)"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    main()
