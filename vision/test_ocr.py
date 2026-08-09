import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from ocr import read_screen


def clean_text(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines)


print("Reading screen...\n")

raw_text = read_screen()
text = clean_text(raw_text)

print("=" * 50)
print(text or "No readable text detected.")
print("=" * 50)