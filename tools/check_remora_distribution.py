"""Check the actual built REMORA distribution, not only pyproject.toml."""
from email.parser import BytesParser
from hashlib import sha256
import json
from pathlib import Path
import sys
import tarfile
import zipfile


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def validate(read, prefix, metadata_path, citation, provenance, licenses):
    metadata = BytesParser().parsebytes(read(metadata_path))
    require(metadata["Name"] == "remora-research-vectors", "wrong package")
    version = metadata["Version"]
    require(metadata["License-Expression"] == "BUSL-1.1", "wrong SPDX expression")
    require(tuple(map(int, metadata["Metadata-Version"].split("."))) >= (2, 4),
            "metadata version too old")
    require(not any(x.startswith("License ::") for x in metadata.get_all("Classifier", [])),
            "legacy licence classifier")
    require(set(metadata.get_all("License-File", [])) >= {"LICENSE", "NOTICE"},
            "missing declared licence files")
    urls = dict(x.split(", ", 1) for x in metadata.get_all("Project-URL", []))
    require(urls.get("Upstream project DOI") == "https://doi.org/10.5281/zenodo.24954853",
            "missing upstream DOI")
    require(urls.get("Author ORCID") == "https://orcid.org/0009-0007-0632-0100",
            "missing ORCID")
    require(f"remora-research-vectors-v{version}/" in urls.get("Citation", ""),
            "citation does not identify this release")
    cff = read(citation).decode()
    require(f'version: "{version}"' in cff and "BUSL-1.1" in cff
            and "0009-0007-0632-0100" in cff, "citation mismatch")
    require(b"Stian Skogbrott" in read(licenses + "/NOTICE"), "missing copyright")
    require(b"Additional Use Grant" in read(licenses + "/LICENSE"), "missing licence grant")
    for name in ("LICENSE", "NOTICE"):
        require(read(licenses + "/" + name) == read(prefix + "data/" + name),
                "packaged licence/notice mismatch")
    require(read(provenance + "/PROVENANCE.md"), "missing human-readable provenance")
    records = json.loads(read(provenance + "/provenance.json"))
    require(records, "empty provenance")
    manifest = json.loads(read(prefix + "data/MANIFEST.json"))
    require(manifest["version"] == version, "manifest version mismatch")
    require(manifest["license"] == "BUSL-1.1", "manifest licence mismatch")
    for item in manifest["files"]:
        require(sha256(read(prefix + item["path"])).hexdigest() == item["sha256"],
                "manifest hash mismatch: " + item["path"])
    digest = "sha256:" + sha256("\n".join(
        f"{item['sha256']}  {item['path']}" for item in manifest["files"]
    ).encode()).hexdigest()
    require(digest == manifest["package_digest"], "package digest mismatch")
    for item in records:
        require(item["license"] == "BUSL-1.1", "unexpected provenance licence")
        require(sha256(read(prefix + item["path"])).hexdigest() == item["sha256"],
                "provenance hash mismatch: " + item["path"])
    return version, digest


def main():
    dist = Path(sys.argv[1])
    wheels = list(dist.glob("*.whl"))
    sdists = list(dist.glob("*.tar.gz"))
    require(len(wheels) == len(sdists) == 1, "expected one wheel and one sdist")
    with zipfile.ZipFile(wheels[0]) as archive:
        metadata = next(n for n in archive.namelist() if n.endswith(".dist-info/METADATA"))
        info = metadata.rsplit("/", 1)[0]
        result = validate(archive.read, "remora_research_vectors/", metadata,
                          "remora_research_vectors/CITATION.cff",
                          "remora_research_vectors/provenance", info + "/licenses")
    with tarfile.open(sdists[0]) as archive:
        metadata = next(n for n in archive.getnames() if n.count("/") == 1 and n.endswith("/PKG-INFO"))
        root = metadata.rsplit("/", 1)[0]

        def read(name):
            stream = archive.extractfile(name)
            if stream is None:
                raise SystemExit("missing file: " + name)
            return stream.read()

        other = validate(read, root + "/src/remora_research_vectors/", metadata,
                         root + "/CITATION.cff", root + "/provenance", root)
    require(result == other, "wheel and sdist disagree")
    print("REMORA distribution metadata, citations, licences and hashes verified:", result)


if __name__ == "__main__":
    main()
