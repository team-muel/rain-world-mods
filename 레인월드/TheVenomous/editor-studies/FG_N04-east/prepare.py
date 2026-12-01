"""Prepare this checkout's private Rained data using a user-supplied data catalog."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parent

def prepare(source):
    source=source.resolve()
    target=ROOT/'work/data'
    if source==target.resolve() or source in target.resolve().parents or target.resolve() in source.parents:
        raise ValueError('Provide a separate base catalog outside this checkout.')
    items=('Cast','Graphics','Effects','Materials','Props','effectsInit.txt','editorConfig.txt')
    for name in items:
        if not (source/name).exists(): raise FileNotFoundError(source/name)
    for name in items:
        a,b=source/name,target/name
        if a.is_dir() and not b.exists(): shutil.copytree(a,b)
        elif a.is_file() and not b.exists(): b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(a,b)
    for name in ('Levels','LevelEditorProjects'): (target/name).mkdir(exist_ok=True)
    # First setup builds the six original source bitmaps. On later opens keep
    # direct edits to the native bitmaps; explicit regeneration is separate.
    required=('Vault Ribs','Rear Racks','Mother Bed','Entrance Roots','Bank Ferns','East Root Fork')
    originals=[ROOT/'assets'/('FGN04 '+n+'.png') for n in required]
    if not any(f.exists() for f in originals):
        subprocess.run([sys.executable,'-B',str(ROOT/'make_art.py')],check=True)
    if not all(f.is_file() for f in originals):
        raise FileNotFoundError('Incomplete original art. Restore the missing PNG or run make_art.py explicitly.')
    # Compose from the supplied base every time. Preserve unrelated categories.
    marker=b'-["FG N04 Nursery Study"'
    lines=(source/'Props/Init.txt').read_bytes().splitlines(keepends=True)
    keep=[];skip=False
    for line in lines:
        if line.startswith(b'-['): skip=line.startswith(marker)
        if not skip: keep.append(line)
    merged=b''.join(keep).rstrip()+b'\r\n'+(ROOT/'assets/catalog.txt').read_bytes().replace(b'\r\n',b'\n').replace(b'\n',b'\r\n')
    (target/'Props/Init.txt').write_bytes(merged)
    for f in (ROOT/'assets').glob('FGN04 *.png'): shutil.copy2(f,target/'Props'/f.name)
    # Reproduce the approved N04 native light mask. Keep locally edited masks.
    mask=ROOT/'editor/FG_N04.png'
    if not mask.exists():
        im=Image.new('RGB',(2220,1380),'black');d=ImageDraw.Draw(im)
        d.polygon([(790,140),(1280,140),(940,1380),(400,1380)],fill='white')
        d.polygon([(1360,140),(1480,140),(1290,1380),(1060,1380)],fill='white')
        im.save(mask)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('base_data',type=Path)
    prepare(parser.parse_args().base_data)

