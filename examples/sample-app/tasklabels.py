"""Tiny starter app: deterministic local behavior, no network calls."""
import re
import sys


def normalize_label(label: str) -> str:
    """Lowercase and trim; a lab issue can extend it to replace spaces."""
    if not isinstance(label, str):
        raise TypeError("label must be text")
    value = re.sub(r"[^a-z0-9 _-]", "", label.strip().lower())
    return value[:32]


def task_status(label: str, state: str) -> str:
    if state not in {"open", "done"}:
        raise ValueError("state must be 'open' or 'done'")
    return f"{normalize_label(label)}: {state}"


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python tasklabels.py LABEL open|done")
    print(task_status(sys.argv[1], sys.argv[2]))
