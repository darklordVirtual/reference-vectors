# SPDX-License-Identifier: Apache-2.0
"""Specification-derived reference vectors for AACP lab canonical JSON, strict JSON reading, forbidden aggregate keys, observation vantage and A-G coverage."""
from __future__ import annotations

import hashlib
import json
import shutil
from importlib import resources
from pathlib import Path
from typing import Any

from ._pin import PACKAGE_DIGEST

__all__ = ["PACKAGE_DIGEST", "export", "list_suites", "load", "path", "verify"]
__version__ = "0.1.4"

# Files in data/ that are not listed in MANIFEST.json: the manifest itself and SHA256SUMS (which covers the manifest).
_UNLISTED = frozenset({"MANIFEST.json", "SHA256SUMS"})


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


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verify() -> None:
    """Check the installed data against the digest pinned in code, not only against itself.

    Raises ValueError if a listed file is changed or missing, if MANIFEST.json does not
    reproduce PACKAGE_DIGEST, if SHA256SUMS disagrees with the files, or if data/ holds a
    file that no manifest lists.
    """
    root = _root()
    man = json.loads((root / "MANIFEST.json").read_text())
    listed = set()
    for f in man["files"]:
        rel = f["path"].removeprefix("data/")
        listed.add(rel)
        p = root / rel
        if not p.is_file() or _sha(p) != f["sha256"]:
            raise ValueError("digest mismatch: " + f["path"])
    lines = "\n".join(f"{f['sha256']}  {f['path']}" for f in man["files"]).encode()
    digest = "sha256:" + hashlib.sha256(lines).hexdigest()
    if digest != man["package_digest"]:
        raise ValueError("package_digest mismatch")
    if digest != PACKAGE_DIGEST:
        raise ValueError(f"package_digest {digest} is not the digest pinned in code ({PACKAGE_DIGEST})")
    for line in (root / "SHA256SUMS").read_text().splitlines():
        if line.strip():
            h, rel = line.split("  ", 1)
            p = root / rel
            if not p.is_file() or _sha(p) != h:
                raise ValueError("SHA256SUMS mismatch: " + rel)
    on_disk = {str(p.relative_to(root)).replace("\\", "/") for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    extra = sorted(on_disk - listed - _UNLISTED)
    if extra:
        raise ValueError("unlisted files in data/: " + ", ".join(extra))


def export(dest: str | Path) -> None:
    """Copy data/ to dest, which must not exist yet (FileExistsError otherwise)."""
    shutil.copytree(_root(), Path(dest))
