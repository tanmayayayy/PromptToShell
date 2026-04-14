blocked_keywords = [
    "rm -rf",
    "shutdown",
    "format",
    "del /f",
    "mkfs",
    "rmdir",
    "del ",
]

def is_safe(cmd: str) -> bool:
    cmd = cmd.lower()
    return not any(b in cmd for b in blocked_keywords)