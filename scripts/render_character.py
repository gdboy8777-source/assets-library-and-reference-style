"""Render one reusable character without the showreel stage or titles."""
import argparse,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
from models import C,fragment,doc
from audited_face_v4 import EXPRESSIONS
import cairosvg
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--character',choices=C,default='mitu')
p.add_argument('--view',choices=['front','threequarter','profile','back'],default='front')
p.add_argument('--expression',choices=[x[0] for x in EXPRESSIONS],default='neutral')
p.add_argument('--output',type=Path,default=ROOT/'local/character.svg')
a=p.parse_args();a.output.parent.mkdir(parents=True,exist_ok=True)
s=doc(fragment(a.character,a.view,a.expression))
if a.output.suffix.lower()=='.png':cairosvg.svg2png(bytestring=s.encode(),write_to=str(a.output))
else:a.output.write_text(s)
print(a.output)
