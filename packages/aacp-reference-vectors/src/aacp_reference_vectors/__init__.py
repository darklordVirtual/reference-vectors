# SPDX-License-Identifier: Apache-2.0
"""Specification-derived reference vectors for AACP lab canonical JSON, strict JSON reading, forbidden aggregate keys, observation vantage and A-G coverage."""
from __future__ import annotations

import hashlib
import json
import shutil
from importlib import resources
from pathlib import Path
from typing import Any

__all__ = ["export", "list_suites", "load", "path", "verify"]
__version__ = "0.1.1"


def _root() -> Path:
    return Path(str(resources.files(__package__) / "data"))


def list_suites() -> list[str]:
    return [s["suite"] for s in json.loads((_root() / "suites.json").read_text())]


def path(suite: str) -> Path:
    if suite not in list_suites():
        raise KeyError(suite)
    return _root() / suite


def load(suite: str) -> dict[str, Any]:
    """Return {filename: parsed JSON} for every .json file in the suite (MANIFEST.sha256 is skipped)."""
    return {p.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted(path(suite).glob("*.json"))}


def verify() -> None:
    root = _root()
    man = json.loads((root / "MANIFEST.json").read_text())
    for f in man["files"]:
        if hashlib.sha256((root / f["path"].removeprefix("data/")).read_bytes()).hexdigest() != f["sha256"]:
            raise ValueError("digest mismatch: " + f["path"])
    lines = "\n".join(f"{f['sha256']}  {f['path']}" for f in man["files"]).encode()
    if "sha256:" + hashlib.sha256(lines).hexdigest() != man["package_digest"]:
        raise ValueError("package_digest mismatch")


def export(dest: str | Path) -> None:
    shutil.copytree(_root(), Path(dest))
