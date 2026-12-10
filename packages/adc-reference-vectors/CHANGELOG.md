# Changelog

## 0.1.4 (unreleased)

Metadata, citation and source licence-scope correction; frozen vector bytes and package_digest unchanged. Distribution declares MIT AND BUSL-1.1, with both original licence texts. No new licence grant. Include package-specific citation, ORCID, upstream project DOI and per-file provenance in both wheel and sdist.

## 0.1.3

Vectors unchanged (same `package_digest`).

- CLI: `export` now reports every failure to write (unwritable or missing parent directory, a file in the way) in one line with exit code 1. 0.1.2 did this only when the target already existed and printed a traceback for other errors, although its notes said otherwise.

## 0.1.2

Vectors unchanged (same `package_digest`).

- `verify()` now checks the data against `PACKAGE_DIGEST`, pinned in code, so a MANIFEST.json rewritten to match changed data no longer passes. It also checks SHA256SUMS and refuses files in `data/` that no manifest lists.
- `MANIFEST.json` carries the package version (0.1.1 shipped `"version": "0.1.0"`).
- CLI: `--help` exits 0, `verify` and `export` report failures in one line with exit code 1 instead of a traceback, and `python -m adc_reference_vectors` works.

## 0.1.1

Documentation only; vectors unchanged. The README verify command now works in an installed package, and the licence text appears once. The AI-assistance statement now says that the source history has no Co-Authored-By trailers, and the action-authorization row shows 5 authorizations and 14 queries.

## 0.1.0

First release.
