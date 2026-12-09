# remora-research-vectors

Frozen, digest-pinned test vectors for REMORA signed authority, execution leases, audit chains and effect evidence.

For: Implementers of verifiers in any language who need to check that they read and judge REMORA's signed formats and interop contracts the same way REMORA does, without importing REMORA.

## Install and verify

```
pip install remora-research-vectors
remora-research-vectors verify
cd "$(python -c 'import importlib.resources as r, remora_research_vectors; print(r.files(remora_research_vectors) / "data")')" && sha256sum -c SHA256SUMS   # without Python, in any install (macOS: shasum -a 256 -c SHA256SUMS)
```

## Suites (source commit `8b4fd712e66341eae5c0aa1a4fc23c36159266ac`)

| suite | cases | lifecycle |
|---|---|---|
| `signature/v1` | 15 | frozen |
| `signature/v2` | 18 | frozen |
| `signature/v3` | 6 | frozen |
| `interop/runtime-surface-e7-v0.1` | 5 | manifest: EXTERNAL_RUN_PENDING; register: EXTERNALLY_VERIFIED (#824) |
| `interop/effect-evidence-v1` | 12 | REPRODUCED |
| `interop/exact-call-binding-v1` | 15 | REPRODUCED |
| `interop/fresh-authority-v1` | 14 | REPRODUCED |
| `canonical-json/v1` | 15 | frozen |

## Use from Python

```python
import remora_research_vectors as m
m.list_suites(); m.load("signature/v1"); m.path("signature/v1"); m.export("out")
```

## What agreement proves, and does not

Agreement with a vector establishes only that an implementation gives the same verdict on that fixture. It does not establish production enforcement or independent effect custody. For `interop/runtime-surface-e7-v0.1`, `runtime_capability_surface_completeness` remains NOT_ESTABLISHED. The E7 manifest records EXTERNAL_RUN_PENDING; the upstream register records EXTERNALLY_VERIFIED (REMORA #824). The package reproduces the manifest unchanged. `reference_verifier.py` files are shipped as `.py.txt` data and are not importable.

## Origin and license

Sole copyright holder: Stian Skogbrott. License BUSL-1.1. Bytes are unchanged from the pinned source (https://github.com/darklordVirtual/REMORA-research). See `provenance/PROVENANCE.md`. AI assistance is recorded as Co-Authored-By trailers present in source history (REMORA `docs/AI_USE.md`).

This package is **source-available, not open source**. It is licensed under the Business Source License 1.1 (SPDX `BUSL-1.1`), Licensor Stian Skogbrott. The full terms are in `LICENSE` and `NOTICE`, shipped unchanged in the package.

- **Always allowed:** copying, modifying, redistributing and non-production use. This includes running the vectors in tests, CI, evaluation and demonstrations.
- **Additional Use Grant:** production use without a commercial licence is limited to personal non-commercial use, non-commercial teaching and academic research, independent good-faith security research, internal use by non-profit community organisations, Research Use (studying, benchmarking, reproducing or falsifying REMORA and publishing the results) and 90-day shadow-mode research evaluation. Publishing results, favourable or not, never needs permission.
- **Not covered by the grant:** production use by or for a for-profit organisation, paid consulting, paid products, SaaS or hosted offerings, commercial redistribution, and providing substantially similar REMORA functionality to third parties. These need a separate REMORA Commercial License: support@luftfiber.no.
- **Change Date and Change License:** on 2030-07-25, or the fourth anniversary of the first public distribution of a version, whichever comes first, that version becomes available under GNU General Public License version 2.0 or later.
- **Third-party material:** `NOTICE` refers to `legal/THIRD_PARTY_NOTICES.md` and `legal/TRADEMARKS.md`. Those files are in the upstream REMORA repository (https://github.com/darklordVirtual/REMORA-research), not in this package. REMORA names and logos are not licensed for product branding.

This summary does not replace `LICENSE`; where they differ, `LICENSE` governs. Copyright (c) 2026 Stian Skogbrott.

## Versioning

Frozen suites never change; a change is a new suite version.
