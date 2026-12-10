# AACP vector intake review (2026-12-10)

This is an inventory, not a new frozen suite, release, or proof of implementation conformance. Preserve existing v0.1.3 / v0.1.4 data and package digests. Expand in a separate versioned release after source and licence review.

## Pinned frozen suite

Source: https://github.com/darklordVirtual/agent-authority-conformance/tree/434e547b3d666bd485faa4323fdfa8963070e7b4/vectors/aacp-reference-vectors-v1. The manifest enumerates 86 cases in nine operations. The existing PyPI distribution contains 38 specification-derived cases, excluding 24 fixture-derived and 24 producer-derived cases.

| Operation | Published in package | Fixture-derived candidates | Producer-derived (hold) |
|---|---:|---:|---:|
| lab.canonical_json | 11 | 0 | 0 |
| lab.read_json | 5 | 0 | 0 |
| lab.forbidden_keys | 5 | 0 | 0 |
| coverage.component_matrix | 3 | 3 | 0 |
| oe08.observation_vantage | 14 | 0 | 1 |
| e_rule.evaluate | 0 | 21 | 0 |
| agentavow.tool_key | 0 | 0 | 13 |
| agentavow.tool_digest | 0 | 0 | 4 |
| agentavow.binding | 0 | 0 | 6 |
| Total | 38 | 24 | 24 |

Fixture-derived does not itself establish ownership: check the original fixture history and applicable licence, authors, notices and source hash before inclusion. Do not flatten AgentAvow or RFC189 producer material into an AACP-authored Apache-2.0 distribution. Reference external artifacts rather than bundle until permissions and attribution are verified.

## Additional branch candidates

| Branch / immutable revision | Candidate | Decision |
|---|---|---|
| contrib/pr3-evidence-obligations-and-fixtures / f5f5fce6bb395a56b393a3439710939ccf6358fe | 25 synthetic fixtures (7 authority dependency validity, 9 evidence-authority separation, 9 lifecycle consistency) | Draft; require upstream review and frozen revision; include separately from v1 if approved |
| contrib/pr2-authorization-assurance-profiles / 72b8f4bbf1f77d443aa88dabd9b4384bc3cdd69c | Three profile specifications | Required context; already incorporated in PR3 branch; no extra fixture count |
| contrib/pr1-maap-crosswalk-effect-observation / c5b855aef36e7719a3758ccb7ffb54104401355b | MAAP crosswalk and observation methodology | Cite original MAAP research; no new frozen fixtures |
| hardening/observer-independence-evidence / 09a295b51f5277c989d70b3461315b6d3e48d8d9 | Revision 2 profile and unit tests | Candidate for a separately frozen v2 suite; do not replace OE-08 v1 |
| dot/aarc-vector-catalog-v01 / 1aba2d8425c2421512346e253a96fe2030b38d81 | 18 AARC catalogue entries, 9 invariants | Non-normative catalogue; not 18 executable AACP fixtures; check underlying source and licences separately |
| vectors/reference-v1 / bc36b851a3dc79cc3dd4a67e1a55c36b746b66f0 | Original frozen 86-case suite | Already represented in main; do not duplicate |

Other reviewed branches contain assessment/binding records, documentation, old merged history, or implementation-specific probe/test code; no additional independently frozen reference suite established. Do not bundle assessment artifacts, private or unreviewed test code as published reference vectors.

## Release proposal

A separate expansion may reach 87 cases (38 + 24 fixture-derived candidates + 25 draft-profile cases), contingent on independent intake review and upstream freezing. This is a candidate count, not a publication claim. Keep the legacy suite intact and assign new suite identifiers. Require one exact source revision per imported suite, licence scope per file, preserved copyright notices, named contributors, upstream citations, source and packaged SHA-256, expected-answer independence and explicit claim ceilings. Validate the actual wheel and sdist. Do not count mutation executions or catalogue entries as additional cases. No third-party redistribution by default. No changes to existing tags or published distributions.
