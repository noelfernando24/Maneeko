#!/usr/bin/env python3
"""Generate a local TEST pass. Requires macOS sips, openssl and Pillow."""
import argparse, hashlib, json, os, pathlib, re, subprocess, tempfile, zipfile
from PIL import Image, ImageOps, ImageDraw
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parent.parent
def run(*args): subprocess.run(args,check=True)
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--team',required=True)
 p.add_argument('--cert',required=True,help='Pass signing certificate PEM')
 p.add_argument('--key',required=True,help='Private key PEM, kept outside repository')
 p.add_argument('--wwdr',required=True,help='Matching Apple intermediate certificate PEM')
 p.add_argument('--mascot',required=True,help='PNG export of original assets/manee-chef.svg')
 p.add_argument('--stamps',type=int,default=7,choices=range(11))
 p.add_argument('--programme',choices=['retail','business'],default='retail')
 p.add_argument('--output',required=True)
 a=p.parse_args()
 if not re.fullmatch('[A-Z0-9]{10}',a.team): p.error('Invalid Team ID')
 out=pathlib.Path(a.output).resolve()
 if out.suffix!='.pkpass': p.error('Output must end in .pkpass')
 cert,key,wwdr=[str(pathlib.Path(x).resolve()) for x in (a.cert,a.key,a.wwdr)]
 with tempfile.TemporaryDirectory() as td:
  d=pathlib.Path(td)
  data=json.loads((P/'pass.template.json').read_text())
  data['teamIdentifier']=a.team
  data['serialNumber']='MNK-TEST-'+a.programme.upper()+'-000124'
  data['barcodes'][0]['message']=data['serialNumber']
  data['storeCard']['headerFields'][0]['value']=f'{a.stamps} / 10'
  data['storeCard']['primaryFields'][0]['value']='2 free packs' if a.programme=='business' else '₹75 off'
  data['storeCard']['auxiliaryFields'][0]['value']='Reward unlocked (test)' if a.stamps==10 else f'{(10-a.stamps)*10} more packs' if a.programme=='business' else f'{10-a.stamps} more orders'
  if a.programme=='business':
   data['backgroundColor']='rgb(7,61,42)'
   data['storeCard']['backFields'][1]['value']='Minimum 10 paid packs per eligible fulfilled order; 100 eligible packs unlock 2 free packs.'
  (d/'pass.json').write_text(json.dumps(data,ensure_ascii=False))
  cat=Image.open(a.mascot).convert('RGBA')
  logo=Image.open(ROOT/'assets/header-logo.webp').convert('RGBA')
  for scale in (1,2,3):
   suffix='' if scale==1 else f'@{scale}x'
   for name,img,size in [('icon',cat,(29,29)),('logo',logo,(160,50))]:
    canvas=Image.new('RGBA',tuple(x*scale for x in size))
    art=ImageOps.contain(img,canvas.size)
    canvas.alpha_composite(art,((canvas.width-art.width)//2,(canvas.height-art.height)//2))
    canvas.save(d/f'{name}{suffix}.png')
   strip=Image.new('RGBA',(375*scale,144*scale),'#fff6e5')
   draw=ImageDraw.Draw(strip)
   for i in range(10):
    x=(25+(i%5)*72)*scale;y=(7+(i//5)*70)*scale
    draw.ellipse((x,y,x+60*scale,y+60*scale),fill='#ffd26b' if i<a.stamps else '#ded4bf')
    art=ImageOps.contain(cat,(48*scale,48*scale))
    if i>=a.stamps: art.putalpha(art.getchannel('A').point(lambda v:v//4))
    strip.alpha_composite(art,(x+6*scale,y+6*scale))
   strip.save(d/f'strip{suffix}.png')
  manifest={f.name:hashlib.sha1(f.read_bytes()).hexdigest() for f in d.iterdir()}
  (d/'manifest.json').write_text(json.dumps(manifest))
  run('openssl','smime','-binary','-sign','-signer',cert,'-inkey',key,'-certfile',wwdr,'-in',str(d/'manifest.json'),'-out',str(d/'signature'),'-outform','DER')
  run('openssl','smime','-verify','-binary','-inform','DER','-in',str(d/'signature'),'-content',str(d/'manifest.json'),'-noverify','-out',os.devnull)
  with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
   for f in d.iterdir(): z.write(f,f.name)
 print('Created test pass:',out)
if __name__=='__main__': main()
