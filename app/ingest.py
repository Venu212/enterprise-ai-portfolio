import hashlib
from pathlib import Path

def fingerprint(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()