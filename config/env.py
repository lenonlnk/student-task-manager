"""Tiny, dependency-free loader for a local ``.env`` file.

Settings are read from environment variables (12-factor style). For local
development it is convenient to keep them in a ``.env`` file next to
``manage.py`` instead of exporting them in every terminal. Variables that are
already set in the real environment always win over the file.
"""

import os
from pathlib import Path


def load_env_file(path: Path) -> None:
    """Load KEY=VALUE pairs from *path* into ``os.environ`` (if the file exists)."""
    if not path.is_file():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def env_bool(name: str, default: bool = False) -> bool:
    """Read a boolean flag such as ``DJANGO_DEBUG=true``."""
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def env_list(name: str, default: str = "") -> list[str]:
    """Read a comma-separated list such as ``DJANGO_ALLOWED_HOSTS=a,b``."""
    value = os.environ.get(name, default)
    return [item.strip() for item in value.split(",") if item.strip()]
