# reference-vectors

Research software distributions of frozen, source-pinned agent governance reference vectors. Maintainer: Stian Skogbrott, ORCID https://orcid.org/0009-0007-0632-0100.

| Package | Distribution license | Citation |
|---|---|---|
| [remora-research-vectors](packages/remora-research-vectors) | BUSL-1.1 | [CFF](packages/remora-research-vectors/CITATION.cff) |
| [aacp-reference-vectors](packages/aacp-reference-vectors) | Apache-2.0 | [CFF](packages/aacp-reference-vectors/CITATION.cff) |
| [adc-reference-vectors](packages/adc-reference-vectors) | MIT AND BUSL-1.1 | [CFF](packages/adc-reference-vectors/CITATION.cff) |

The table describes the proposed corrected distributions, not a retrospective change of published PyPI metadata or a new grant of rights. ADC 0.1.3's MIT-only metadata did not distinguish the upstream MIT exception from other ADC vectors. See [license scope](LICENSING.md). Do not infer a single permissive license from the repository.

## Reproducibility

Check out the three pinned sources (see tools/build.py) with full histories at their exact commits and run `python tools/build.py --check --src <dir>`. Each package has an independently pinned data digest, SHA256SUMS and per-file provenance. Citation records identify the exact package version, source commit and artifact hashes.

## Citation and archiving

Follow [FORCE11 software citation principles](https://doi.org/10.7717/peerj-cs.86). Use the package's CITATION.cff, not just this repository. Upstream project DOIs identify upstream projects, not these distribution artifacts. See [archive and DOI procedure](ARCHIVING.md) for DOI verification, mixed-license handling and release gates. No independent reference-vectors DOI has yet been verified. The [Zenodo deposit plan](zenodo/deposit-plan.json) records the intended metadata and explicitly leaves unissued identifiers unset.
