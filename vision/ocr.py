import pytesseract
from PIL import ImageGrab

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def read_screen():
    screenshot = ImageGrab.grab()

    text = pytesseract.image_to_string(screenshot)

    lines = []

    for line in text.splitlines():
        line = line.strip()

        if line:
            lines.append(line)

    return "\n".join(lines)