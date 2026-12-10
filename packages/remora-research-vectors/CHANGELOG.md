# Changelog

## 0.1.4 (unreleased)

Metadata and citation only; frozen vector bytes and package_digest unchanged.

- Add package-specific CITATION.cff, ORCID and explicitly labelled upstream project DOI.
- Include per-file provenance and citation in wheel and sdist.
- Clarify source versus archive versus package version and redistribution terms.
- Validate built distribution metadata, notices, citation and provenance in CI.

## 0.1.3

Vectors unchanged (same `package_digest`).

- CLI: `export` now reports every failure to write (unwritable or missing parent directory, a file in the way) in one line with exit code 1. 0.1.2 did this only when the target already existed and printed a traceback for other errors, although its notes said otherwise.

## 0.1.2

Vectors unchanged (same `package_digest`).

- `verify()` now checks the data against `PACKAGE_DIGEST`, pinned in code, so a MANIFEST.json rewritten to match changed data no longer passes. It also checks SHA256SUMS and refuses files in `data/` that no manifest lists.
- `MANIFEST.json` carries the package version (0.1.1 shipped `"version": "0.1.0"`).
- CLI: `--help` exits 0, `verify` and `export` report failures in one line with exit code 1 instead of a traceback, and `python -m remora_research_vectors` works.

## 0.1.1

Documentation only; vectors unchanged. The README verify command now works in an installed package, and the licence text appears once.

## 0.1.0

First release.
