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


def test_pin_matches_manifest():
    man = json.loads((ROOT / "MANIFEST.json").read_text())
    assert man["package_digest"] == m.PACKAGE_DIGEST


def test_manifest_version_is_package_version():
    assert json.loads((ROOT / "MANIFEST.json").read_text())["version"] == m.__version__


def _copy(tmp_path, monkeypatch):
    import shutil

    cp = tmp_path / "data"
    shutil.copytree(ROOT, cp, ignore=shutil.ignore_patterns("__pycache__"))
    monkeypatch.setattr(m, "_root", lambda: cp)
    return cp


def _forge(cp, target):
    import hashlib

    man = json.loads((cp / "MANIFEST.json").read_text())
    rel = "data/" + str(target.relative_to(cp)).replace("\\", "/")
    for f in man["files"]:
        if f["path"] == rel:
            f["sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
    lines = "\n".join(f"{f['sha256']}  {f['path']}" for f in man["files"]).encode()
    man["package_digest"] = "sha256:" + hashlib.sha256(lines).hexdigest()
    (cp / "MANIFEST.json").write_text(json.dumps(man))


def test_verify_rejects_changed_file(tmp_path, monkeypatch):
    import pytest

    cp = _copy(tmp_path, monkeypatch)
    target = cp / "suites.json"
    target.write_text(target.read_text() + " ")
    with pytest.raises(ValueError, match="digest mismatch"):
        m.verify()


def test_verify_rejects_consistently_forged_manifest(tmp_path, monkeypatch):
    import pytest

    cp = _copy(tmp_path, monkeypatch)
    target = cp / "suites.json"
    target.write_text(target.read_text() + " ")
    _forge(cp, target)
    with pytest.raises(ValueError, match="pinned in code"):
        m.verify()


def test_verify_rejects_unlisted_file(tmp_path, monkeypatch):
    import pytest

    cp = _copy(tmp_path, monkeypatch)
    (cp / "extra.json").write_text("{}")
    with pytest.raises(ValueError, match="unlisted"):
        m.verify()


def test_verify_rejects_sha256sums_drift(tmp_path, monkeypatch):
    import pytest

    cp = _copy(tmp_path, monkeypatch)
    s = cp / "SHA256SUMS"
    s.write_text(s.read_text().replace(s.read_text()[:4], "0000", 1))
    with pytest.raises(ValueError, match="SHA256SUMS"):
        m.verify()


def test_cli(tmp_path, capsys):
    from aacp_reference_vectors import cli

    assert cli.main(["--help"]) == 0
    assert cli.main(["bogus"]) == 2
    assert cli.main(["verify"]) == 0
    out = tmp_path / "out"
    assert cli.main(["export", str(out)]) == 0 and (out / "MANIFEST.json").is_file()
    assert cli.main(["export", str(out)]) == 1
    assert "already exists" in capsys.readouterr().err


def test_python_m():
    import subprocess
    import sys

    r = subprocess.run([sys.executable, "-m", "aacp_reference_vectors", "verify"], check=False, capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.strip() == "ok"
