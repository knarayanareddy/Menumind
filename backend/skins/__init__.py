"""Skin loader for the standalone MenuMind harness."""

from __future__ import annotations

import importlib
from types import ModuleType


def load_skin(name: str) -> ModuleType:
    """Import and return a skin module by name; importing registers its policy."""
    if not name or not name.replace("_", "").isalnum():
        raise ValueError("invalid skin name")
    return importlib.import_module(f"skins.{name}")
