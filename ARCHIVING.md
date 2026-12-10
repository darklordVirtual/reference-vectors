# Archiving and software citation

The reference-vectors repository is a mixed-license monorepo. Its packages have independent release tags and version histories.

## Repository discovery and connection

The repository is public and the owner has admin access (verified 2026-12-10). The repository does not need a metadata file to appear in the GitHub integration list. On 2026-12-01 Zenodo announced a change to GitHub permissions and may require reauthorization: https://blog.zenodo.org/2026/12/01/2026-12-01-gitlab/. On https://zenodo.org/account/settings/github/ reauthorize if prompted, choose Sync now and refresh. Check the linked GitHub account is darklordVirtual. If the repository is still absent, contact Zenodo support with the public repo URL; do not create a webhook manually or expose tokens.

Do not turn on automatic ingestion for this mixed-license monorepo until Zenodo confirms the archive's exact license scope can be represented. The legacy .zenodo.json license field accepts a single controlled-vocabulary license, not a mixed file-level map: https://developers.zenodo.org/#representation. Do not select a permissive fallback or use an unsupported SPDX expression. Zenodo's manual deposit UI supports multiple and custom licenses: https://help.zenodo.org/docs/deposit/describe-records/licenses/. The prepared [deposit plan](zenodo/deposit-plan.json) is a human-reviewed input record, not an API payload or an active .zenodo.json. It contains the creator ORCID, titles, related upstream identifiers, pinned revisions, scope and pending DOI fields. Use it to fill the deposit form without guessing identifiers.

## DOI plan

1. Validate the package-specific CITATION.cff files and the repository citation file. Verify the author ORCID and all upstream DOI records against Zenodo/DataCite. The upstream DOIs are not distribution-specific.
2. Build from the exact pinned inputs, pass all CI, verify each wheel and sdist against the package's license and manifest, and record SHA-256 for both archives plus source commit and tag.
3. Create a Zenodo software deposit for the repository snapshot with a custom mixed-license description and file-level license map (LICENSING.md). Preserve every license text. Do not let automatic integration fall back to CC-BY or claim all files are MIT/Apache/BUSL. Check the Zenodo preview before publication. If the GitHub integration cannot represent the mixed scope, use a manually curated deposit instead.
4. Prefer three separate package-specific Zenodo software records (wheel, sdist, checksums, citation and provenance); reserve a version DOI in each draft before the final package build if embedding it in metadata. Link the repository snapshot and upstream projects as related identifiers. Validate the license scope of each record, particularly ADC.
5. Publish only after maintainer review. Verify that the concept and version DOIs resolve to the intended title, author, version, archives and license metadata. Record them in citation files, README and PyPI Project-URL fields in the correct release; no guessed DOI and no substitution of an upstream project DOI for a package DOI.

The integration setting itself requires authenticated access at https://zenodo.org/account/settings/github/. See https://help.zenodo.org/docs/vcs/enable-repository/ and https://help.zenodo.org/docs/deposit/describe-records/licenses/.

## Release gate

No tag, PyPI publication or archival release until source reproduction, built-distribution tests and license review are green; a DOI draft is not a published record. Record the exact commit and artifact hashes in the release notes. Keep earlier artifacts immutable. If remediation is necessary for an existing published release, document it and consider yanking rather than overwriting.
