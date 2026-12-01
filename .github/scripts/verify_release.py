"""Check the release tag against both distribution metadata records before upload."""

import sys
import tarfile
from email.parser import BytesParser
from pathlib import Path
from zipfile import ZipFile

import tomllib


def verify_release(tag: str) -> None:
    with Path("pyproject.toml").open("rb") as stream:
        project = tomllib.load(stream)["project"]
    expected = project["version"]
    if tag.removeprefix("v") != expected:
        raise SystemExit(f"Tag {tag} does not match project version {expected}")

    (wheel,) = Path("dist").glob("*.whl")
    (sdist,) = Path("dist").glob("*.tar.gz")
    with ZipFile(wheel) as wheel_archive:
        (metadata_path,) = (
            p for p in wheel_archive.namelist() if p.endswith(".dist-info/METADATA")
        )
        wheel_metadata = wheel_archive.read(metadata_path)
    with tarfile.open(sdist) as sdist_archive:
        (pkg_info,) = (
            p for p in sdist_archive.getnames() if p.split("/")[1:] == ["PKG-INFO"]
        )
        sdist_metadata = sdist_archive.extractfile(pkg_info).read()
    for path, raw in ((wheel, wheel_metadata), (sdist, sdist_metadata)):
        metadata = BytesParser().parsebytes(raw, headersonly=True)
        if metadata["Name"] != project["name"] or metadata["Version"] != expected:
            raise SystemExit(
                f"{path}: got {metadata['Name']} {metadata['Version']}, "
                f"expected {project['name']} {expected}"
            )


if __name__ == "__main__":
    verify_release(sys.argv[1])
