"""Compare a local Rained export to the approved split-trunk study."""
from hashlib import sha256
from pathlib import Path

from PIL import Image

levels = Path(__file__).resolve().parent / "work" / "data" / "Levels"
expected = {
    "FG_N03.txt": "8d1be2993d44e48df8e76403da5ffec5bcc3239243921e8049702e41631d1ae5",
    "FG_N03_1.png": "4f0d566495616244a2585e15b3c68afbbc2e4e90cb19706d7d9d77b896888635",
    "FG_N03_2.png": "8c9ba2ea6933919d5eacf2a985d8b5950a459b5aadf6dc94da91265f8a29d386",
}
for name, digest in expected.items():
    path = levels / name
    if path.suffix == ".png":
        with Image.open(path) as image:
            if image.size != (1400, 800):
                raise SystemExit(f"Unexpected camera dimensions: {name} {image.size}")
            data = image.convert("RGBA").tobytes()
    else:
        data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise SystemExit(f"Export differs from the reviewed study: {name}")
    print(f"Verified {name}")
