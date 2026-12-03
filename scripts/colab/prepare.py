"""Stage only the pinned runtime inputs. Run in the private development checkout."""
import hashlib
import json
from pathlib import Path
import shutil
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT/"research/IntegratedStudy/Colab"
DIGESTS = json.loads((DATA/"assets.json").read_text())
WEIGHT = "cache/DAC1/pusht-official/weights.pt"


def verify(p, expected):
    if hashlib.sha256(p.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Unexpected input digest: {p.name}")


def prepare():
    if shutil.disk_usage(ROOT).free < 6*1024**3:
        raise RuntimeError("Insufficient free scratch space")
    with zipfile.ZipFile(DATA/"development-runtime.zip") as z:
        if set(z.namelist()) != set(DIGESTS)-{WEIGHT}:
            raise ValueError("Unexpected source bundle contents")
        for name in z.namelist():
            dest = ROOT/name
            if not dest.resolve().is_relative_to((ROOT/"cache").resolve()):
                raise ValueError(name)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(z.read(name))
            verify(dest, DIGESTS[name])
    dest = ROOT/WEIGHT
    if not dest.exists():
        url = "https://huggingface.co/quentinll/lewm-pusht/resolve/22b330c28c27ead4bfd1888615af1340e3fe9052/weights.pt"
        tmp = dest.with_suffix(".part")
        with urllib.request.urlopen(url, timeout=90) as src, tmp.open("wb") as f:
            shutil.copyfileobj(src, f)
        verify(tmp, DIGESTS[WEIGHT])
        tmp.replace(dest)
    verify(dest, DIGESTS[WEIGHT])


if __name__ == "__main__":
    prepare()
