"""Create the native Rained shadow mask for a source room on the S04–S07 route."""
from pathlib import Path
import re
import sys

from PIL import Image, ImageDraw


def write_lightmap(room, destination):
    source = room.read_text(encoding="utf-8")
    width, height = map(int, re.search(r"#size: point\((\d+), (\d+)\)", source).groups())
    w, h = width * 20 + 300, height * 20 + 300
    image = Image.new("RGB", (w, h), "white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, w, 230), fill="black")
    if room.stem == "FG_C01":
        # The wet western joint catches the only uninterrupted shaft of light.
        for polygon in (
            [(120,180),(380,180),(680,h),(280,h)],
            [(471,180),(510,180),(794,h),(712,h)],
            [(1010,175),(1150,175),(1370,h),(1170,h)],
            [(1660,175),(w,175),(w,h),(1920,h)],
        ):
            draw.polygon(polygon, fill="black")
    else:
        for x in range(190, w, 470):
            draw.polygon([(x, 150), (x+210, 150), (x+420, h), (x+130, h)], fill="black")
    draw.point((0, 0), fill="black")
    draw.point((w-1, h-1), fill="black")
    image.save(destination)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python make_fg_route_lightmap.py ROOM.txt OUTPUT.png")
    room = Path(sys.argv[1])
    if room.stem not in {"FG_B02", "FG_B03", "FG_B04", "FG_C01", "FG_C02"}:
        sys.exit("This recipe covers the five S04 to S07 route rooms.")
    write_lightmap(room, Path(sys.argv[2]))

