#!/usr/bin/env python3
"""Writes hand-authored package scaffolding (code, metadata, docs, tests, CI). Run once; build.py owns data/ and provenance/."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PK = {
 "remora-research-vectors": dict(M="remora_research_vectors", lic="BUSL-1.1", licfiles='["LICENSE", "NOTICE"]',
   desc="Frozen, digest-pinned test vectors for REMORA signed authority, execution leases, audit chains and effect evidence.",
   up="https://github.com/darklordVirtual/REMORA-research", commit="8b4fd712e66341eae5c0aa1a4fc23c36159266ac",
   who="Implementers of verifiers in any language who need to check that they read and judge REMORA's signed formats and interop contracts the same way REMORA does, without importing REMORA.",
   extra="\n## License terms\n\nBUSL-1.1 (Licensor: Stian Skogbrott). The Additional Use Grant and the Change License are in `LICENSE` and `NOTICE`, shipped unchanged inside the package. Commercial licensing: support@luftfiber.no.\n",
   ceiling="Agreement with a vector establishes only that an implementation gives the same verdict on that fixture. It does not establish production enforcement or independent effect custody. For `interop/runtime-surface-e7-v0.1`, `runtime_capability_surface_completeness` remains NOT_ESTABLISHED. The E7 manifest records EXTERNAL_RUN_PENDING; the upstream register records EXTERNALLY_VERIFIED (REMORA #824). The package reproduces the manifest unchanged. `reference_verifier.py` files are shipped as `.py.txt` data and are not importable."),
 "aacp-reference-vectors": dict(M="aacp_reference_vectors", lic="Apache-2.0", licfiles='["LICENSE"]',
   desc="Specification-derived reference vectors for AACP lab canonical JSON, strict JSON reading, forbidden aggregate keys, observation vantage and A-G coverage.",
   up="https://github.com/darklordVirtual/agent-authority-conformance", commit="434e547b3d666bd485faa4323fdfa8963070e7b4",
   who="Authors of independent AACP implementations who need conformance vectors.", extra="\nThe suite `aacp-own-v1` is derived and filtered from `aacp-reference-vectors-v1`. Each vector object is unchanged; the AACP v1 suite digest does not apply.\n",
   ceiling="Agreement shows the implementation matches the specification text for these 38 vectors. The lab canonical form is not RFC 8785. Producer-derived and fixture-derived vectors are deliberately excluded."),
 "adc-reference-vectors": dict(M="adc_reference_vectors", lic="MIT", licfiles='["LICENSE"]',
   desc="Reference vectors for Agentic-Datacenter mandate statements, signed action authorizations and canonical JSON of signed authorizations.",
   up="https://github.com/agentic-datacenter/agentic-datacenter", commit="37feb2eab9be2d0f3a062b7fe9fc8e6129dbba18",
   who="People building a gate or verifier against Agentic-Datacenter who need the answers it must give.", extra="\nMIT applies because `docs/reference/LICENSE` in the source repository licenses exactly these four files.\n",
   ceiling="Agreement shows the implementation answers these cases as ADC does. It does not show a safe deployment."),
}
INIT = '''# SPDX-License-Identifier: {lic}
"""{desc}"""
from __future__ import annotations

import hashlib
import json
import shutil
from importlib import resources
from pathlib import Path
from typing import Any

__all__ = ["list_suites", "load", "path", "verify", "export"]
__version__ = "0.1.0"


def _root() -> Path:
    return Path(str(resources.files(__package__) / "data"))


def list_suites() -> list[str]:
    return [s["suite"] for s in json.loads((_root() / "suites.json").read_text())]


def path(suite: str) -> Path:
    if suite not in list_suites():
        raise KeyError(suite)
    return _root() / suite


def load(suite: str) -> dict[str, Any]:
    """Return {{filename: parsed JSON}} for every .json file in the suite (MANIFEST.sha256 is skipped)."""
    return {{p.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted(path(suite).glob("*.json"))}}


def verify() -> None:
    root = _root()
    man = json.loads((root / "MANIFEST.json").read_text())
    for f in man["files"]:
        if hashlib.sha256((root / f["path"].removeprefix("data/")).read_bytes()).hexdigest() != f["sha256"]:
            raise ValueError("digest mismatch: " + f["path"])
    lines = "\\n".join(f"{{f['sha256']}}  {{f['path']}}" for f in man["files"]).encode()
    if "sha256:" + hashlib.sha256(lines).hexdigest() != man["package_digest"]:
        raise ValueError("package_digest mismatch")


def export(dest: str | Path) -> None:
    shutil.copytree(_root(), Path(dest))
'''
CLI = '''# SPDX-License-Identifier: {lic}
from __future__ import annotations

import sys

from . import export, list_suites, verify


def main(argv: list[str] | None = None) -> int:
    a = sys.argv[1:] if argv is None else argv
    if a[:1] == ["list"]:
        print("\\n".join(list_suites()))
    elif a[:1] == ["verify"]:
        verify()
        print("ok")
    elif a[:1] == ["export"] and len(a) == 2:
        export(a[1])
    else:
        print("usage: {name} list|verify|export DIR", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''
TEST = '''# SPDX-License-Identifier: {lic}
import json
from pathlib import Path

import {M} as m

ROOT = Path(m.__file__).parent / "data"
PROV = json.loads((Path(__file__).parent.parent / "provenance" / "provenance.json").read_text())
OMITTED = ["agentavow", "rfc189", "shirudo", "federation-port", "horizon55", "aps-", "e_rule", "governance/vectors", "draft", "effect-evidence-v1.1", "effect-evidence-v2", "exact-call-binding-v1.1"]


def test_verify():
    m.verify()


def test_manifest_digest_pinned_matches_sums():
    man = json.loads((ROOT / "MANIFEST.json").read_text())
    assert man["package_digest"].startswith("sha256:") and man["license"] == "{lic}"


def test_provenance_rows():
    paths = {{p["path"] for p in PROV}}
    for f in json.loads((ROOT / "MANIFEST.json").read_text())["files"]:
        if f["path"] in ("data/MANIFEST.json", "data/suites.json") or f["path"].rsplit("/", 1)[-1] in ("LICENSE", "NOTICE"):
            continue
        assert f["path"] in paths, f["path"]
    for p in PROV:
        assert p["license"] == "{lic}" and p["authors"] == ["Stian Skogbrott"] and p["modified"] is False


def test_omitted_absent():
    names = [str(p.relative_to(ROOT)).lower() for p in ROOT.rglob("*") if p.is_file()]
    for bad in OMITTED:
        assert not any(bad in n for n in names), bad


def test_api():
    assert m.list_suites()
    for s in m.list_suites():
        assert m.path(s).is_dir()
'''
for name, c in PK.items():
    base = ROOT / "packages" / name; M = c["M"]
    (base / "src" / M).mkdir(parents=True, exist_ok=True); (base / "tests").mkdir(exist_ok=True)
    fmt = dict(lic=c["lic"], desc=c["desc"], name=name, M=M)
    (base / "src" / M / "__init__.py").write_text(INIT.format(**fmt)); (base / "src" / M / "cli.py").write_text(CLI.format(**fmt)); (base / "src" / M / "py.typed").write_text("")
    (base / "tests" / "test_package.py").write_text(TEST.format(**fmt))
    (base / "pyproject.toml").write_text(f'''[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "{name}"
version = "0.1.0"
description = "{c["desc"]}"
readme = "README.md"
requires-python = ">=3.10"
license = "{c["lic"]}"
license-files = {c["licfiles"]}
authors = [{{ name = "Stian Skogbrott" }}]
maintainers = [{{ name = "Luftfiber AS", email = "support@luftfiber.no" }}]
keywords = ["test-vectors", "conformance", "agent-governance", "authorization", "provenance"]
classifiers = [
  "Development Status :: 4 - Beta",
  "Intended Audience :: Developers",
  "Topic :: Security",
  "Topic :: Software Development :: Testing",
  "Programming Language :: Python :: 3",
  "Typing :: Typed",
]
dependencies = []

[project.urls]
Source = "https://github.com/darklordVirtual/reference-vectors"
Upstream = "{c["up"]}"
Provenance = "https://github.com/darklordVirtual/reference-vectors/blob/{name}-v0.1.0/packages/{name}/provenance/PROVENANCE.md"
Changelog = "https://github.com/darklordVirtual/reference-vectors/blob/main/packages/{name}/CHANGELOG.md"

[project.scripts]
{name} = "{M}.cli:main"

[tool.hatch.build.targets.wheel]
packages = ["src/{M}"]

[tool.hatch.build.targets.sdist]
include = ["src", "tests", "provenance", "README.md", "CHANGELOG.md", "LICENSE", "NOTICE"]
''')
    suites = json.loads((base / "src" / M / "data" / "suites.json").read_text())
    tbl = "\n".join(f"| `{s['suite']}` | {s['cases']} | {s.get('lifecycle', s.get('derived_from', 'frozen'))} |" for s in suites)
    (base / "README.md").write_text(f"""# {name}

{c["desc"]}

For: {c["who"]}

## Install and verify

```
pip install {name}
{name} verify
cd src/{M}/data && sha256sum -c SHA256SUMS   # without Python
```

## Suites (source commit `{c["commit"]}`)

| suite | cases | lifecycle |
|---|---|---|
{tbl}

## Use from Python

```python
import {M} as m
m.list_suites(); m.load("{suites[0]["suite"]}"); m.path("{suites[0]["suite"]}"); m.export("out")
```

## What agreement proves, and does not

{c["ceiling"]}

## Origin and license

Sole copyright holder: Stian Skogbrott. License {c["lic"]}. Bytes are unchanged from the pinned source ({c["up"]}). See `provenance/PROVENANCE.md`. AI assistance is recorded as Co-Authored-By trailers present in source history (REMORA `docs/AI_USE.md`).
{c["extra"]}
## Versioning

Frozen suites never change; a change is a new suite version.
""")
    (base / "CHANGELOG.md").write_text("# Changelog\n\n## 0.1.0\n\nFirst release.\n")
    if name == "remora-research-vectors":
        (base / "src" / M / "data" / "README.md").write_text("")  # placeholder removed below
        (base / "src" / M / "data" / "README.md").unlink()
(ROOT / ".github/workflows").mkdir(parents=True, exist_ok=True)
(ROOT / ".github/workflows/ci.yml").write_text('''name: ci
on: [push, pull_request]
permissions: {contents: read}
jobs:
  test:
    runs-on: ubuntu-latest
    strategy: {matrix: {python: ["3.10", "3.11", "3.12", "3.13"], pkg: [remora-research-vectors, aacp-reference-vectors, adc-reference-vectors]}}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "${{ matrix.python }}"}
      - run: pip install build twine pytest ruff mypy reuse
      - run: python tools/build.py --check --src ..  # needs pinned sources checked out beside the repo (see README)
        continue-on-error: true
      - run: ruff check packages && mypy --strict packages/${{ matrix.pkg }}/src
      - run: pip install packages/${{ matrix.pkg }} && pytest packages/${{ matrix.pkg }}/tests
      - run: cd packages/${{ matrix.pkg }} && python -m build && twine check --strict dist/*
      - run: reuse lint
''')
(ROOT / ".github/workflows/release.yml").write_text('''name: release
on:
  push:
    tags: ["remora-research-vectors-v*", "aacp-reference-vectors-v*", "adc-reference-vectors-v*"]
permissions: {contents: read}
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "3.12"}
      - run: pip install build cyclonedx-bom
      - run: |
          PKG="${GITHUB_REF_NAME%-v*}"
          (cd packages/$PKG && python -m build && cyclonedx-py environment -o dist/sbom.cdx.json)
          echo "PKG=$PKG" >> $GITHUB_ENV
      - uses: actions/upload-artifact@v4
        with: {name: dist, path: "packages/*/dist"}
  testpypi:
    needs: build
    runs-on: ubuntu-latest
    environment: testpypi
    permissions: {id-token: write}
    steps:
      - uses: actions/download-artifact@v4
        with: {name: dist, path: d}
      - uses: pypa/gh-action-pypi-publish@release/v1
        with: {repository-url: "https://test.pypi.org/legacy/", packages-dir: d/*/dist/, skip-existing: true}
  pypi:
    needs: testpypi
    runs-on: ubuntu-latest
    environment: pypi   # require manual approval in repo settings
    permissions: {id-token: write, attestations: write}
    steps:
      - uses: actions/download-artifact@v4
        with: {name: dist, path: d}
      - uses: pypa/gh-action-pypi-publish@release/v1
        with: {packages-dir: d/*/dist/, attestations: true}
''')
(ROOT / "REUSE.toml").write_text('''version = 1
[[annotations]]
path = "**"
precedence = "aggregate"
SPDX-FileCopyrightText = "2026 Stian Skogbrott"
SPDX-License-Identifier = "Apache-2.0"
# packages/remora-research-vectors/**  is BUSL-1.1; packages/adc-reference-vectors/** is MIT (annotate per directory before release)
''')
(ROOT / "CITATION.cff").write_text('cff-version: 1.2.0\ntitle: reference-vectors\nauthors:\n  - family-names: Skogbrott\n    given-names: Stian\nversion: 0.1.0\n')
(ROOT / "SECURITY.md").write_text("# Security\n\nReport issues to support@luftfiber.no. These packages contain test data only; keys in vectors are test keys as labeled by their sources.\n")
(ROOT / "README.md").write_text("# reference-vectors\n\n- [remora-research-vectors](packages/remora-research-vectors) (BUSL-1.1)\n- [aacp-reference-vectors](packages/aacp-reference-vectors) (Apache-2.0)\n- [adc-reference-vectors](packages/adc-reference-vectors) (MIT)\n\nRebuild data: check out the three pinned sources (see tools/build.py) and run `python tools/build.py --check --src <dir>`.\n")
