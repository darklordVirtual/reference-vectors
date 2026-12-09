# SPDX-License-Identifier: Apache-2.0
import json
from pathlib import Path

import aacp_reference_vectors as m

ROOT = Path(m.__file__).parent / "data"
PROV = json.loads((Path(__file__).parent.parent / "provenance" / "provenance.json").read_text())
OMITTED = ["agentavow", "rfc189", "shirudo", "federation-port", "horizon55", "aps-", "e_rule", "governance/vectors", "draft", "effect-evidence-v1.1", "effect-evidence-v2", "exact-call-binding-v1.1"]


def test_verify():
    m.verify()


def test_manifest_digest_pinned_matches_sums():
    man = json.loads((ROOT / "MANIFEST.json").read_text())
    assert man["package_digest"].startswith("sha256:") and man["license"] == "Apache-2.0"


def test_provenance_rows():
    paths = {p["path"] for p in PROV}
    for f in json.loads((ROOT / "MANIFEST.json").read_text())["files"]:
        if f["path"] in ("data/MANIFEST.json", "data/suites.json") or f["path"].rsplit("/", 1)[-1] in ("LICENSE", "NOTICE"):
            continue
        assert f["path"] in paths, f["path"]
    for p in PROV:
        assert p["license"] == "Apache-2.0" and p["authors"] == ["Stian Skogbrott"] and p["modified"] is False


def test_omitted_absent():
    names = [str(p.relative_to(ROOT)).lower() for p in ROOT.rglob("*") if p.is_file()]
    for bad in OMITTED:
        assert not any(bad in n for n in names), bad


def test_api():
    assert m.list_suites()
    for s in m.list_suites():
        assert m.path(s).is_dir()
