import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from memory import recall, remember

remember("name", "Soham")
remember("favorite_language", "Python")

print("Name:", recall("name"))
print("Favorite Language:", recall("favorite_language"))