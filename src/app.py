"""A tiny app. The point of this repository is the CI setup, not the code."""

import re


def greet(name: str) -> str:
    """Return a greeting for ``name``."""
    name = name.strip()
    if not name:
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"


def slugify(text: str) -> str:
    """Turn ``text`` into a lowercase, hyphen-separated slug."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
