# adc-reference-vectors

Reference vectors for Agentic-Datacenter mandate statements, signed action authorizations and canonical JSON of signed authorizations.

For: People building a gate or verifier against Agentic-Datacenter who need the answers it must give.

## Install and verify

```
pip install adc-reference-vectors
adc-reference-vectors verify
cd src/adc_reference_vectors/data && sha256sum -c SHA256SUMS   # without Python
```

## Suites (source commit `37feb2eab9be2d0f3a062b7fe9fc8e6129dbba18`)

| suite | cases | lifecycle |
|---|---|---|
| `mandate/v2` | 30 | frozen |
| `mandate-grant-bound/v2` | 16 | frozen |
| `action-authorization/v1` | 19 | frozen |
| `canonical-json/v1` | 24 | frozen |

## Use from Python

```python
import adc_reference_vectors as m
m.list_suites(); m.load("mandate/v2"); m.path("mandate/v2"); m.export("out")
```

## What agreement proves, and does not

Agreement shows the implementation answers these cases as ADC does. It does not show a safe deployment.

## Origin and license

Sole copyright holder: Stian Skogbrott. License MIT. Bytes are unchanged from the pinned source (https://github.com/agentic-datacenter/agentic-datacenter). See `provenance/PROVENANCE.md`. AI assistance is recorded as Co-Authored-By trailers present in source history (REMORA `docs/AI_USE.md`).

MIT applies because `docs/reference/LICENSE` in the source repository licenses exactly these four files.

## Versioning

Frozen suites never change; a change is a new suite version.

## License terms

MIT (SPDX `MIT`), full text in `LICENSE`, shipped unchanged in the package. The licence covers exactly the four interface files named at the top of `LICENSE`; they may be implemented, copied into your own tests and shipped with your own work. Copyright (c) 2026 Stian Skogbrott. The package is provided as is, without warranty.
