import os

SEARCH_ROOT = r"C:\Users\Jarvis"


def find_file(filename):
    filename = filename.lower()

    for root, dirs, files in os.walk(SEARCH_ROOT):
        for file in files:
            if filename in file.lower():
                return os.path.join(root, file)

    return None