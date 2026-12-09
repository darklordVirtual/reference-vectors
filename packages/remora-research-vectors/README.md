# remora-research-vectors

Frozen, digest-pinned test vectors for REMORA signed authority, execution leases, audit chains and effect evidence.

For: Implementers of verifiers in any language who need to check that they read and judge REMORA's signed formats and interop contracts the same way REMORA does, without importing REMORA.

## Install and verify

```
pip install remora-research-vectors
remora-research-vectors verify
cd src/remora_research_vectors/data && sha256sum -c SHA256SUMS   # without Python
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

## License terms

BUSL-1.1 (Licensor: Stian Skogbrott). The Additional Use Grant and the Change License are in `LICENSE` and `NOTICE`, shipped unchanged inside the package. Commercial licensing: support@luftfiber.no.

## Versioning

Frozen suites never change; a change is a new suite version.
