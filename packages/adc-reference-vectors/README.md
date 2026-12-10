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

Sole copyright holder: Stian Skogbrott. License MIT. Bytes are unchanged from the pinned source (https://github.com/agentic-datacenter/agentic-datacenter). See `provenance/PROVENANCE.md`. No Co-Authored-By trailers exist in the source history of these files, so none are recorded; see REMORA `docs/AI_USE.md` for the AI-use policy.

MIT applies because `docs/reference/LICENSE` in the source repository licenses exactly these four files.

MIT (SPDX `MIT`), full text in `LICENSE`, shipped unchanged in the package. The licence covers exactly the four interface files named at the top of `LICENSE`; they may be implemented, copied into your own tests and shipped with your own work. Copyright (c) 2026 Stian Skogbrott. The package is provided as is, without warranty.

## Citation and provenance

Please cite Stian Skogbrott (ORCID https://orcid.org/0009-0007-0632-0100), *adc-reference-vectors*, version 0.1.4. Use the included CITATION.cff and record the exact suite, fixture identifiers, package digest, upstream commit and file SHA-256. The upstream project DOI is https://doi.org/10.5281/zenodo.24954553; it is not a DOI for this package or its exact pinned source. The pinned source is https://github.com/agentic-datacenter/agentic-datacenter/tree/37feb2eab9be2d0f3a062b7fe9fc8e6129dbba18. Both wheel and sdist include the per-file provenance and citation records. Follow FORCE11 software citation principles (https://doi.org/10.7717/peerj-cs.86).

## Versioning

Frozen suites never change; a change is a new suite version.
