import importlib.util
from pathlib import Path

# Expose root-level memory functions (`remember`, `recall`) so old imports
# like `from memory import remember, recall` keep working even though
# `memory/` is now a package.
root_path = Path(__file__).resolve().parent.parent / "memory.py"
spec = importlib.util.spec_from_file_location("_root_memory", str(root_path))
_root = importlib.util.module_from_spec(spec)
spec.loader.exec_module(_root)

remember = _root.remember
recall = _root.recall

