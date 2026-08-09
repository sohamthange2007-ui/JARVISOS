from vision.ocr import read_screen
from brain import ask

def explain_screen():
    text = read_screen()

    if not text:
        return "I couldn't read anything on the screen."

    prompt = f"""
Explain the following screen content in simple words:

{text[:3000]}
"""

    return ask(prompt)