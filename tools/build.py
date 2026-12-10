#!/usr/bin/env python3
"""Deterministic builder for the three vector packages. Usage: build.py [--check] [--src DIR]
Sources must be checked out at the pinned commits (HEAD is verified). Never imports code under test."""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PINS = {"remora": ("https://github.com/darklordVirtual/REMORA-research", "8b4fd712e66341eae5c0aa1a4fc23c36159266ac"),
        "aacp": ("https://github.com/darklordVirtual/agent-authority-conformance", "434e547b3d666bd485faa4323fdfa8963070e7b4"),
        "adc": ("https://github.com/agentic-datacenter/agentic-datacenter", "37feb2eab9be2d0f3a062b7fe9fc8e6129dbba18")}
AUTHOR = "Stian Skogbrott"
sha = lambda b: hashlib.sha256(b).hexdigest()

# (package, suite, src_repo, src_path, kind, expected_sha256 / package_digest, lifecycle, cases)
REM = [("signature/v1", "vectors/v1", "dir", "sha256:421816d5", "frozen", 15),
       ("signature/v2", "vectors/v2", "dir", "sha256:c75a9648", "frozen", 18),
       ("signature/v3", "vectors/v3", "dir", "sha256:dba23617", "frozen", 6),
       ("interop/runtime-surface-e7-v0.1", "artifacts/interop/runtime-surface-e7-v0.1", "interop", "sha256:01dfdb7885bdbb18c025bc013edc28b482b0631ae282aca877bd0953b865e4bf", "manifest: EXTERNAL_RUN_PENDING; register: EXTERNALLY_VERIFIED (#824)", 5),
       ("interop/effect-evidence-v1", "artifacts/interop/effect-evidence-v1", "interop", "sha256:26c437c65a5c3890a0672845dd9e1e54b03c38ae5f05a6fbe7131402b952034c", "REPRODUCED", 12),
       ("interop/exact-call-binding-v1", "artifacts/interop/exact-call-binding-v1", "interop", "sha256:48dd143c4e4f50d69063df8e2a2993a5d240a50d81dc4330b225015ea432c77c", "REPRODUCED", 15),
       ("interop/fresh-authority-v1", "artifacts/interop/fresh-authority-v1", "interop", "sha256:234c57d0ed79b0cd87e702b2efbc52e99af1c619bd7fed2aef7be5c14964b691", "REPRODUCED", 14),
       ("canonical-json/v1", "tests/golden/canonical_json_vectors_v1.json", "file", "699dae0da92830e22e564651483f52704bb571f2cbd9af5c45c9afae62172c82", "frozen", 15)]
ADC = [("mandate/v2", "mandate-vectors.json", "4602c3812d747eb6c506f7b2fa19d413b8a65b55a721b7474e07ab87883361b6", 30),
       ("mandate-grant-bound/v2", "mandate-vectors-grant-bound.json", "67a935a0b58e476159b076bc8a17a3e59298666d2068491b659bb72b55bd1620", 16),
       ("action-authorization/v1", "action-authorization-vectors.json", "8baf7f78e0152181cd87d140c38014ce977d78f271d0da946ae277f27afa4f3d", 19),
       ("canonical-json/v1", "canonical-vectors.json", "853c281ecb8698cfa570fe70cba054cb672a1af87fa5459d36c43f964da308d7", 24)]
AACP_OPS = {"lab.canonical_json": None, "lab.read_json": None, "lab.forbidden_keys": None,
            "oe08.observation_vantage": None, "coverage.component_matrix": None}
AACP_MANIFEST_SHA = "23434533345cee99d7be63dcf02f6a93c3dd7d3f33e18a9b3673471cb322a7d4"


def git(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, check=True).stdout


def ai_trailers(repo, path):
    out = git(repo, "log", "--follow", "--format=%(trailers:key=Co-Authored-By,valueonly,separator=%x1f)", "--", path)
    s = sorted({t.strip() for l in out.splitlines() for t in l.split("\x1f") if t.strip()})
    return s


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); ap.add_argument("--src", default=str(ROOT.parent))
    a = ap.parse_args(); src = Path(a.src)
    repos = {"remora": src / "remora/repo", "aacp": src / "aacp", "adc": src / "adc"}
    for k, r in repos.items():
        head = git(r, "rev-parse", "HEAD").strip()
        if head != PINS[k][1]: sys.exit(f"{k}: HEAD {head} != pin")
    files = {}  # relpath(from repo root) -> bytes

    def put(pkg, rel, data, prov):
        files[f"packages/{pkg}/{rel}"] = data; return prov

    prov = {"remora-research-vectors": [], "aacp-reference-vectors": [], "adc-reference-vectors": []}
    suites = {k: [] for k in prov}
    # ---- REMORA
    R = repos["remora"]; P = "remora-research-vectors"; M = "remora_research_vectors"
    for f, lic in (("LICENSE", "LICENSE"), ("NOTICE", "NOTICE")):
        files[f"packages/{P}/{lic}"] = (R / f).read_bytes()
        files[f"packages/{P}/src/{M}/data/{lic}"] = (R / f).read_bytes()
    for suite, sp, kind, pin, life, n in REM:
        base = R / sp
        members = [base] if kind == "file" else sorted(p for p in base.iterdir() if p.is_file() and p.name != "README.md" or p.name == "README.md" and kind == "interop")
        if kind == "file":
            assert sha(base.read_bytes()) == pin, suite
        elif kind == "dir":
            mf = (base / "MANIFEST.sha256").read_bytes()
            assert sha(mf).startswith(pin.split(":")[1]), suite
            members = sorted(p for p in base.iterdir() if p.is_file())
        else:
            assert json.loads((base / "manifest.json").read_text())["package_digest"] == pin, suite
            members = sorted(p for p in base.iterdir() if p.is_file())
        for m in members:
            rel_src = f"{sp}" if kind == "file" else f"{sp}/{m.name}"
            name = m.name + ".txt" if m.suffix == ".py" else m.name
            dest = f"src/{M}/data/{suite}/{name}"
            data = m.read_bytes(); files[f"packages/{P}/{dest}"] = data
            prov[P].append({"path": dest.replace(f"src/{M}/", ""), "sha256": sha(data),
                            "origin": {"repo": PINS["remora"][0], "commit": PINS["remora"][1], "path": rel_src, "sha256": sha(data), "vector_id": None},
                            "copyright": "Copyright (c) 2026 Stian Skogbrott", "license": "BUSL-1.1", "authors": [AUTHOR],
                            "ai_assistance": ai_trailers(R, rel_src) or None, "expected_source": None, "lifecycle": life,
                            "modified": False, "renamed_from": m.name if name != m.name else None})
        suites[P].append({"suite": suite, "cases": n, "pin": pin, "lifecycle": life, "source_path": sp})
    # ---- ADC
    A = repos["adc"]; P = "adc-reference-vectors"; M = "adc_reference_vectors"
    lic = (A / "docs/reference/LICENSE").read_bytes()
    files[f"packages/{P}/LICENSE"] = lic; files[f"packages/{P}/src/{M}/data/LICENSE"] = lic
    files[f"packages/{P}/LICENSE-ADC-BUSL"] = (A / "LICENSE").read_bytes()
    for suite, fn, h, n in ADC:
        data = (A / "docs/reference" / fn).read_bytes(); assert sha(data) == h, fn
        dest = f"src/{M}/data/{suite}/{fn}"; files[f"packages/{P}/{dest}"] = data
        rel_src = f"docs/reference/{fn}"
        prov[P].append({"path": dest.replace(f"src/{M}/", ""), "sha256": h,
                        "origin": {"repo": PINS["adc"][0], "commit": PINS["adc"][1], "path": rel_src, "sha256": h, "vector_id": None},
                        "copyright": "Copyright (c) 2026 Stian Skogbrott", "license": "MIT" if fn in {"mandate-vectors.json", "mandate-vectors-grant-bound.json"} else "BUSL-1.1", "authors": [AUTHOR],
                        "ai_assistance": ai_trailers(A, rel_src) or None, "expected_source": None, "lifecycle": "frozen", "modified": False})
        suites[P].append({"suite": suite, "cases": n, "file_sha256": h, "source_path": rel_src})
    # ---- AACP (filtered, derived suite aacp-own-v1)
    C = repos["aacp"]; P = "aacp-reference-vectors"; M = "aacp_reference_vectors"
    vdir = C / "vectors/aacp-reference-vectors-v1"
    assert sha((vdir / "MANIFEST.json").read_bytes()) == AACP_MANIFEST_SHA
    files[f"packages/{P}/LICENSE"] = (C / "LICENSE").read_bytes(); files[f"packages/{P}/src/{M}/data/LICENSE"] = (C / "LICENSE").read_bytes()
    total = 0
    for op in AACP_OPS:
        fn = f"{op}.json"; d = json.loads((vdir / fn).read_text()); keep = []
        for v in d["vectors"]:
            es = v["expected_source"]
            if es.startswith("specification:"): keep.append(v)
        d2 = {k: d[k] for k in ("contract", "operation", "specification")}; d2["suite"] = "aacp-own-v1"; d2["vectors"] = keep
        data = (json.dumps(d2, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()
        dest = f"src/{M}/data/aacp-own-v1/{fn}"; files[f"packages/{P}/{dest}"] = data
        rel_src = f"vectors/aacp-reference-vectors-v1/{fn}"; ai = ai_trailers(C, rel_src) or None
        for v in keep:
            prov[P].append({"path": dest.replace(f"src/{M}/", ""), "sha256": sha(canon(v)),
                            "origin": {"repo": PINS["aacp"][0], "commit": PINS["aacp"][1], "path": rel_src, "sha256": sha(canon(v)), "vector_id": v["id"],
                                       "sha256_form": "compact sorted-key UTF-8 JSON of the vector object"},
                            "copyright": "Copyright (c) 2026 Stian Skogbrott", "license": "Apache-2.0", "authors": [AUTHOR],
                            "ai_assistance": ai, "expected_source": v["expected_source"], "lifecycle": "derived", "modified": False})
        total += len(keep)
    assert total == 38, total
    suites[P].append({"suite": "aacp-own-v1", "cases": total, "derived_from": "aacp-reference-vectors-v1 (MANIFEST sha256 " + AACP_MANIFEST_SHA + "); that suite's digest does not apply"})

    # ---- per package: provenance, suites.json, MANIFEST, SHA256SUMS
    for P, M, lic in (("remora-research-vectors", "remora_research_vectors", "BUSL-1.1"), ("aacp-reference-vectors", "aacp_reference_vectors", "Apache-2.0"), ("adc-reference-vectors", "adc_reference_vectors", "MIT AND BUSL-1.1")):
        pre = f"packages/{P}/"
        files[pre + f"provenance/provenance.json"] = (json.dumps(prov[P], indent=2, ensure_ascii=False) + "\n").encode()
        rows = "\n".join(f"| `{r['path']}` | {r['origin']['vector_id'] or ''} | `{r['sha256'][:12]}` | {r['origin']['path']} | {', '.join(r['ai_assistance']) if r['ai_assistance'] else '-'} |" for r in prov[P])
        files[pre + "provenance/PROVENANCE.md"] = (f"# Provenance: {P}\n\nSole copyright holder: {AUTHOR}. License: {lic}. All bytes unchanged from the pinned sources"
            f" (AACP suite is filtered; vector objects unchanged). Source commit: {[PINS[k][1] for k in PINS if PINS[k][0].split('/')[-1].lower() in ('remora-research','agent-authority-conformance','agentic-datacenter') and ((k=='remora' and P.startswith('remora')) or (k=='aacp' and P.startswith('aacp')) or (k=='adc' and P.startswith('adc')))][0]}.\n"
            "Co-Authored-By trailers in source history are listed unchanged; see REMORA docs/AI_USE.md.\n\n| path | vector | sha256 | origin path | AI trailers |\n|---|---|---|---|---|\n" + rows + "\n").encode()
        files[pre + f"src/{M}/data/suites.json"] = (json.dumps(suites[P], indent=2) + "\n").encode()
        datafiles = sorted(k for k in files if k.startswith(pre + f"src/{M}/data/") and not k.endswith("MANIFEST.json"))
        ver = re.search(r'^version = "([^"]+)"', (ROOT / pre / "pyproject.toml").read_text(), re.M).group(1)
        man = {"package": P, "version": ver, "license": lic, "files": [{"path": k[len(pre + f"src/{M}/"):], "sha256": sha(files[k])} for k in datafiles]}
        man["package_digest"] = "sha256:" + sha("\n".join(f"{f['sha256']}  {f['path']}" for f in man["files"]).encode())
        files[pre + f"src/{M}/data/MANIFEST.json"] = (json.dumps(man, indent=2) + "\n").encode()
        files[pre + f"src/{M}/_pin.py"] = (f"# SPDX-License-Identifier: {'MIT' if P == 'adc-reference-vectors' else lic}\n# Written by tools/build.py: the package_digest of data/MANIFEST.json, pinned in code so verify() is not anchored only in the data it checks.\nPACKAGE_DIGEST = \"{man['package_digest']}\"\n").encode()
        allf = sorted(k for k in files if k.startswith(pre + f"src/{M}/data/") and not k.endswith("SHA256SUMS"))
        files[pre + f"src/{M}/data/SHA256SUMS"] = "".join(f"{sha(files[k])}  {k[len(pre + f'src/{M}/data/'):]}\n" for k in allf).encode()

    if a.check:
        bad = [k for k, v in files.items() if not (ROOT / k).exists() or (ROOT / k).read_bytes() != v]
        if bad: sys.exit("MISMATCH: " + ", ".join(bad[:10]))
        print(f"check ok: {len(files)} generated files identical"); return
    for k, v in files.items():
        p = ROOT / k; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(v)
    print(f"wrote {len(files)} files")

if __name__ == "__main__": main()
