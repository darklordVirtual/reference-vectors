# adc-reference-vectors

Reference vectors for Agentic-Datacenter mandate statements, signed action authorizations and canonical JSON of signed authorizations.

For: People building a gate or verifier against Agentic-Datacenter who need the answers it must give.

## Install and verify

```
pip install adc-reference-vectors
adc-reference-vectors verify
cd "$(python -c 'import importlib.resources as r, adc_reference_vectors; print(r.files(adc_reference_vectors) / "data")')" && sha256sum -c SHA256SUMS   # without Python, in any install (macOS: shasum -a 256 -c SHA256SUMS)
```

## Suites (source commit `37feb2eab9be2d0f3a062b7fe9fc8e6129dbba18`)

| suite | cases | lifecycle |
|---|---|---|
| `mandate/v2` | 30 | frozen |
| `mandate-grant-bound/v2` | 16 | frozen |
| `action-authorization/v1` | 5 authorizations, 14 queries | frozen |
| `canonical-json/v1` | 24 | frozen |

## Use from Python

```python
import adc_reference_vectors as m
m.list_suites(); m.load("mandate/v2"); m.path("mandate/v2"); m.export("out")
```

## What agreement proves, and does not

Agreement shows the implementation answers these cases as ADC does. It does not show a safe deployment.

## Origin and license

Copyright (c) 2026 Stian Skogbrott. This distribution contains separately licensed material. SPDX distribution expression: **MIT AND BUSL-1.1**.

- The two mandate vector files are covered by the explicit MIT exception at the pinned upstream `docs/reference/LICENSE` (shipped as `LICENSE`). The newly written package wrapper is MIT under this repository's REUSE mapping.
- `action-authorization-vectors.json` and `canonical-vectors.json` are not named in that MIT exception. Preserve the upstream ADC BUSL-1.1 terms for these two files; the complete upstream licence is shipped as `LICENSE-ADC-BUSL`. That licence has no Additional Use Grant; development, testing, evaluation, demonstration and research use are non-production uses. Other use requires a commercial licence where not otherwise granted. Contact support@luftfiber.no.
- The original upstream vector bytes and source pin are unchanged. Do not interpret the MIT exception as a grant covering the entire distribution. See the per-file provenance and both licence files.

The previous 0.1.3 MIT-only distribution metadata did not distinguish these two source licence scopes. This correction preserves the source licence terms, rather than granting new rights or determining the legal effect of an earlier release.

## Citation and provenance

Please cite Stian Skogbrott (ORCID https://orcid.org/0009-0007-0632-0100), *adc-reference-vectors*, version 0.1.4. Use the included CITATION.cff and record the exact suite, fixture identifiers, package digest, upstream commit and file SHA-256. The upstream project DOI is https://doi.org/10.5281/zenodo.24954553; it is not a DOI for this package or its exact pinned source. The pinned source is https://github.com/agentic-datacenter/agentic-datacenter/tree/37feb2eab9be2d0f3a062b7fe9fc8e6129dbba18. Both wheel and sdist include the per-file provenance and citation records. Follow FORCE11 software citation principles (https://doi.org/10.7717/peerj-cs.86).

## Versioning

Frozen suites never change; a change is a new suite version.
