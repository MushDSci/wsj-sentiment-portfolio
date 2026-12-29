"""Restore the five original CSV files next to their archives using standard Python."""

import hashlib
import lzma
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

DATA = Path(__file__).resolve().parent / "Data"
BUFFER = 1024 * 1024


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(BUFFER), b""):
            digest.update(block)
    return digest.hexdigest()


def restore(target, expected):
    if target.exists():
        if sha256(target) != expected:
            raise ValueError(f"{target.name} has changed. Move it aside before extracting.")
        print(f"Verified  {target.name}")
        return
    archive = target.with_suffix(".csv.xz")
    digest = hashlib.sha256()
    temp = None
    try:
        with NamedTemporaryFile(dir=DATA, suffix=".tmp", delete=False) as output:
            temp = Path(output.name)
            with lzma.open(archive, "rb") as source:
                for block in iter(lambda: source.read(BUFFER), b""):
                    digest.update(block)
                    output.write(block)
        if digest.hexdigest() != expected:
            raise ValueError(f"Checksum mismatch for {target.name}. Download the archive again.")
        os.replace(temp, target)
        print(f"Restored  {target.name}")
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def main():
    for entry in (DATA / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        checksum, name = entry.split()
        if Path(name).name != name or not name.endswith(".csv"):
            raise ValueError(f"Unexpected CSV name {name!r}")
        restore(DATA / name, checksum)


if __name__ == "__main__":
    try:
        main()
    except (OSError, EOFError, ValueError, lzma.LZMAError) as exc:
        raise SystemExit(f"Could not prepare data. {exc}") from exc
