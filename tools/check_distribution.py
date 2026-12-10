"""Validate both built distributions, including licence scope and citation metadata."""
from email.parser import BytesParser
from hashlib import sha256
import json
from pathlib import Path
import sys
import tarfile
import zipfile

CONFIG = {
    "remora-research-vectors": ("BUSL-1.1", "10.5281/zenodo.24954853", {"LICENSE", "NOTICE"},
                                "8b4fd712e66341eae5c0aa1a4fc23c36159266ac"),
    "aacp-reference-vectors": ("Apache-2.0", "10.5281/zenodo.24954774", {"LICENSE"},
                               "434e547b3d666bd485faa4323fdfa8963070e7b4"),
    "adc-reference-vectors": ("MIT AND BUSL-1.1", "10.5281/zenodo.24954553", {"LICENSE", "LICENSE-ADC-BUSL"},
                              "37feb2eab9be2d0f3a062b7fe9fc8e6129dbba18"),
}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def digest(data):
    return sha256(data).hexdigest()


def validate(read, prefix, metadata_path, citation, provenance, licenses):
    metadata = BytesParser().parsebytes(read(metadata_path))
    name = metadata["Name"]
    require(name in CONFIG, "unknown package")
    lic, doi, license_files, pin = CONFIG[name]
    version = metadata["Version"]
    # SPDX expressions can be serialized with either order of AND operands.
    require(set(metadata["License-Expression"].split(" AND ")) == set(lic.split(" AND ")),
            "wrong SPDX expression")
    require(tuple(map(int, metadata["Metadata-Version"].split("."))) >= (2, 4), "metadata too old")
    require(not any(x.startswith("License ::") for x in metadata.get_all("Classifier", [])),
            "legacy licence classifier")
    require(set(metadata.get_all("License-File", [])) >= license_files, "missing licence declarations")
    urls = dict(x.split(", ", 1) for x in metadata.get_all("Project-URL", []))
    require(urls.get("Upstream project DOI") == "https://doi.org/" + doi, "missing upstream DOI")
    require(urls.get("Author ORCID") == "https://orcid.org/0009-0007-0632-0100", "missing ORCID")
    require(f"{name}-v{version}/" in urls.get("Citation", ""), "citation not versioned")
    cff = read(citation).decode()
    require(f'version: "{version}"' in cff and "0009-0007-0632-0100" in cff
            and doi in cff and pin in cff, "citation mismatch")
    manifest = json.loads(read(prefix + "data/MANIFEST.json"))
    require(manifest["package"] == name and manifest["version"] == version, "manifest identity mismatch")
    require(manifest["license"] == lic, "manifest licence mismatch")
    for item in manifest["files"]:
        require(digest(read(prefix + item["path"])) == item["sha256"], "file hash mismatch: " + item["path"])
    package_digest = "sha256:" + digest("\n".join(
        f"{item['sha256']}  {item['path']}" for item in manifest["files"]
    ).encode())
    require(package_digest == manifest["package_digest"], "package digest mismatch")
    sums = read(prefix + "data/SHA256SUMS").decode().splitlines()
    for line in sums:
        checksum, path = line.split("  ", 1)
        require(digest(read(prefix + "data/" + path)) == checksum, "SHA256SUMS mismatch: " + path)
    require(any(line.endswith("  MANIFEST.json") for line in sums), "manifest checksum absent")
    require(read(licenses + "/LICENSE") == read(prefix + "data/LICENSE"), "licence text mismatch")
    if name == "remora-research-vectors":
        require(read(licenses + "/NOTICE") == read(prefix + "data/NOTICE"), "notice mismatch")
        require(b"Additional Use Grant" in read(licenses + "/LICENSE"), "missing grant")
    if name == "adc-reference-vectors":
        require(b"Business Source License 1.1" in read(licenses + "/LICENSE-ADC-BUSL"),
                "missing original ADC BUSL terms")
    require(read(provenance + "/PROVENANCE.md"), "missing human-readable provenance")
    records = json.loads(read(provenance + "/provenance.json"))
    require(records, "empty provenance")
    for record in records:
        origin = record["origin"]
        require(origin["commit"] == pin, "source revision mismatch")
        data = read(prefix + record["path"])
        if name == "aacp-reference-vectors":
            vector = next(v for v in json.loads(data)["vectors"] if v["id"] == origin["vector_id"])
            data = json.dumps(vector, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
        expected_license = lic
        if name == "adc-reference-vectors":
            expected_license = ("MIT" if origin["path"].rsplit("/", 1)[-1] in
                                {"mandate-vectors.json", "mandate-vectors-grant-bound.json"} else "BUSL-1.1")
        require(record["license"] == expected_license, "wrong per-file licence")
        require(digest(data) == record["sha256"] == origin["sha256"], "provenance digest mismatch")
    return name, version, package_digest


def main():
    dist = Path(sys.argv[1])
    wheels = list(dist.glob("*.whl"))
    sdists = list(dist.glob("*.tar.gz"))
    require(len(wheels) == len(sdists) == 1, "expected one wheel and one sdist")
    with zipfile.ZipFile(wheels[0]) as archive:
        metadata = next(n for n in archive.namelist() if n.endswith(".dist-info/METADATA"))
        info = metadata.rsplit("/", 1)[0]
        name = BytesParser().parsebytes(archive.read(metadata))["Name"]
        module = name.replace("-", "_")
        result = validate(archive.read, module + "/", metadata,
                          module + "/CITATION.cff", module + "/provenance", info + "/licenses")
    with tarfile.open(sdists[0]) as archive:
        metadata = next(n for n in archive.getnames() if n.count("/") == 1 and n.endswith("/PKG-INFO"))
        root = metadata.rsplit("/", 1)[0]

        def read(name):
            stream = archive.extractfile(name)
            if stream is None:
                raise SystemExit("missing file: " + name)
            return stream.read()

        other = validate(read, root + "/src/" + module + "/", metadata,
                         root + "/CITATION.cff", root + "/provenance", root)
    require(result == other, "wheel and sdist disagree")
    print("Distribution metadata, citations, licences and hashes verified:", result)


if __name__ == "__main__":
    main()
