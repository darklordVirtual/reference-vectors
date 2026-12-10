# aacp-reference-vectors

Specification-derived reference vectors for AACP lab canonical JSON, strict JSON reading, forbidden aggregate keys, observation vantage and A-G coverage.

For: Authors of independent AACP implementations who need conformance vectors.

## Install and verify

```
pip install aacp-reference-vectors
aacp-reference-vectors verify
cd "$(python -c 'import importlib.resources as r, aacp_reference_vectors; print(r.files(aacp_reference_vectors) / "data")')" && sha256sum -c SHA256SUMS   # without Python, in any install (macOS: shasum -a 256 -c SHA256SUMS)
```

## Suites (source commit `434e547b3d666bd485faa4323fdfa8963070e7b4`)

| suite | cases | lifecycle |
|---|---|---|
| `aacp-own-v1` | 38 | aacp-reference-vectors-v1 (MANIFEST sha256 23434533345cee99d7be63dcf02f6a93c3dd7d3f33e18a9b3673471cb322a7d4); that suite's digest does not apply |

## Use from Python

```python
import aacp_reference_vectors as m
m.list_suites(); m.load("aacp-own-v1"); m.path("aacp-own-v1"); m.export("out")
```

## What agreement proves, and does not

Agreement shows the implementation matches the specification text for these 38 vectors. The lab canonical form is not RFC 8785. Producer-derived and fixture-derived vectors are deliberately excluded.

## Origin and license

Sole copyright holder: Stian Skogbrott. License Apache-2.0. Bytes are unchanged from the pinned source (https://github.com/darklordVirtual/agent-authority-conformance). See `provenance/PROVENANCE.md`. AI assistance is recorded as Co-Authored-By trailers present in source history (REMORA `docs/AI_USE.md`).

The suite `aacp-own-v1` is derived and filtered from `aacp-reference-vectors-v1`. Each vector object is unchanged; the AACP v1 suite digest does not apply.

Apache License 2.0 (SPDX `Apache-2.0`), full text in `LICENSE`, shipped unchanged in the package. You may use, copy, modify and redistribute the vectors, including commercially, under the terms of that licence. Copyright (c) 2026 Stian Skogbrott. The package is provided as is, without warranty.

## Citation and provenance

Please cite Stian Skogbrott (ORCID https://orcid.org/0009-0007-0632-0100), *aacp-reference-vectors*, version 0.1.4. Use the included CITATION.cff and record the exact suite, fixture identifiers, package digest, upstream commit and file SHA-256. The upstream project DOI is https://doi.org/10.5281/zenodo.24954774; it is not a DOI for this package or its exact pinned source. The pinned source is https://github.com/darklordVirtual/agent-authority-conformance/tree/434e547b3d666bd485faa4323fdfa8963070e7b4. Both wheel and sdist include the per-file provenance and citation records. Follow FORCE11 software citation principles (https://doi.org/10.7717/peerj-cs.86).

## Versioning

Frozen suites never change; a change is a new suite version.
