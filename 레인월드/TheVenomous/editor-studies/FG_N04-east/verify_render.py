"""Compare a local Rained export to the approved east-camera study."""
from hashlib import sha256
from pathlib import Path

from PIL import Image

levels = Path(__file__).resolve().parent / "work" / "data" / "Levels"
expected = {
    "FG_N04.txt": "74c337782e9bbc615627d246c6b44e079dcb4cb7a228a5e529679b8e0c875b41",
    "FG_N04_1.png": "00b5098e1efa685ccc9c5dd3aa0be4f16941faf64e4a0fc33d7a82ad6983c4ee",
    "FG_N04_2.png": "68e4e59f5293903ea02d7932de7d73a9654913e6eb9a65d55fbbeb518d99f2ad",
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
