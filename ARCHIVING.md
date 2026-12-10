# Archiving and software citation

The reference-vectors repository is a mixed-license monorepo. Its packages have independent release tags and version histories.

## DOI plan

1. Validate the package-specific CITATION.cff files and the repository citation file. Verify the author ORCID and all upstream DOI records against Zenodo/DataCite. The upstream DOIs are not distribution-specific.
2. Build from the exact pinned inputs, pass all CI, verify each wheel and sdist against the package's license and manifest, and record SHA-256 for both archives plus source commit and tag.
3. Create a Zenodo software deposit for the repository snapshot with a custom mixed-license description and file-level license map (LICENSING.md). Preserve every license text. Do not let automatic integration fall back to CC-BY or claim all files are MIT/Apache/BUSL. Check the Zenodo preview before publication. If the GitHub integration cannot represent the mixed scope, use a manually curated deposit instead.
4. Prefer three separate package-specific Zenodo software records (wheel, sdist, checksums, citation and provenance); reserve a version DOI in each draft before the final package build if embedding it in metadata. Link the repository snapshot and upstream projects as related identifiers. Validate the license scope of each record, particularly ADC.
5. Publish only after maintainer review. Verify that the concept and version DOIs resolve to the intended title, author, version, archives and license metadata. Record them in citation files, README and PyPI Project-URL fields in the correct release; no guessed DOI and no substitution of an upstream project DOI for a package DOI.

The integration setting itself requires authenticated access at https://zenodo.org/account/settings/github/. See https://help.zenodo.org/docs/vcs/enable-repository/ and https://help.zenodo.org/docs/deposit/describe-records/licenses/.

## Release gate

No tag, PyPI publication or archival release until source reproduction, built-distribution tests and license review are green; a DOI draft is not a published record. Record the exact commit and artifact hashes in the release notes. Keep earlier artifacts immutable. If remediation is necessary for an existing published release, document it and consider yanking rather than overwriting.
