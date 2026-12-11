#!/usr/bin/env python3
"""Reproduce the CRS109 migration draft from the exact archived source. NOT approved for production."""
from lxml import etree as E
from pathlib import Path
import subprocess, hashlib, json, sys
P=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd()
src=P/'CRS109-legacy.svg'; raw=src.read_bytes(); assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='17dae367be2e7437e95cbf4ca117d7605191a173'
ns='http://www.w3.org/2000/svg'; root=E.parse(src).getroot(); els=list(root)
root.set('width','200mm');root.set('height','122mm');root.set('viewBox','0 0 200 122');root.attrib.pop('preserveAspectRatio',None)
els[1].text='Migration draft from archived vector; enclosure 200 × 44 mm. Antenna projection provisional; see migration QA.'
palette={'#e8e9e7':'#f4f4f2','#c9cccc':'#d9d9d6','#e2e4e2':'#e8e8e5','#c3c7c4':'#d7d7d5','#a5a8a5':'#a3a39e','#d4d6d0':'#dcdcd8','#b3b6ad':'#b9b8b2','#90958e':'#8f8e88','#131716':'#171717','#a09159':'#8f8564','#a0a5a3':'#a3a39e','#333a36':'#303030','#151b19':'#141414'}
for e in root.iter():
 for attr in ('fill','stroke','stop-color'):
  if e.get(attr) in palette:e.set(attr,palette[e.get(attr)])
def group(parent,name,transform,indices):
 g=E.SubElement(parent,f'{{{ns}}}g',id=name,transform=transform)
 for i in indices:g.append(els[i])
 return g
antenna=group(root,'antennas','scale(0.3333333333 0.4875)',range(3,13))
for i,x in [(3,97),(8,477)]:
 e=els[i];path=E.Element(f'{{{ns}}}path',d=f'M{x+3} 7 Q{x+8} 0 {x+13} 7 L{x+14} 95 L{x+2} 95 Z',fill=e.get('fill'),stroke=e.get('stroke'),**{'stroke-width':'0.7'});antenna.replace(e,path)
face=E.SubElement(root,f'{{{ns}}}g',id='front-panel',transform='translate(0 78) scale(0.3333333333 0.3793103448) translate(0 -160)')
for i in range(13,21):face.append(els[i])
group(face,'reset','translate(12 0)',range(21,23));group(face,'power','translate(12 0)',range(23,27));group(face,'console','translate(9 0)',range(27,49));group(face,'ethernet','translate(11 0) translate(187 0) scale(1.0350877193 1) translate(-187 0)',range(49,147));group(face,'sfp','translate(-3 0)',range(147,157));group(face,'usb','translate(0 0)',range(157,161))
for i in (39,40,44,45,46):
 if els[i].get('fill') and els[i].get('fill')!='none':els[i].set('fill','#77796d')
els[18].set('font-size','12');els[19].set('font-size','6');els[20].set('font-size','14')
for i in (73,74,97,98,121,122,145,146):els[i].set('y','259')
for e in els:
 if E.QName(e).localname=='path' and e.get('stroke')=='#8f8564':e.set('stroke-width','0.9')
legacy=[[0.255833,0.855072,0],[0.349167,0.730072,0],[0.349167,0.838768,0],[0.419167,0.730072,0],[0.419167,0.838768,0],[0.489167,0.730072,0],[0.489167,0.838768,0],[0.559167,0.730072,0],[0.559167,0.838768,0],[0.7075,0.873188,0]]
points=[]
for i,(x,y,z) in enumerate(legacy):
 x*=600;y*=276
 x=x+9 if i==0 else x-3 if i==9 else 198+(x-187)*1.0350877193
 points.append([round(x/600,6),round((78+(y-160)*44/116)/122,6),0])
points.extend([[round(119/600,6),round((78+76*44/116)/122,6),0],[round(481/600,6),round((78+89*44/116)/122,6),0]])
work=P/'CRS109-outline-input.svg';out=P/'CRS109-8G-1S-2HnD-IN-draft.svg'
E.ElementTree(root).write(work,encoding='utf-8',xml_declaration=True)
subprocess.run(['inkscape',str(work),'--export-text-to-path','--export-plain-svg','--export-type=svg',f'--export-filename={out}'],check=True)
q=E.parse(out).getroot();assert not q.xpath('//*[local-name()="text" or local-name()="image" or local-name()="filter" or local-name()="script"]')
(P/'CRS109-anchor-draft.json').write_text(json.dumps({'status':'DRAFT_NOT_PUBLISHABLE','title':'CRS109-8G-1S-2HnD-IN','model':'CRS109-8G-1S-2HnD-IN','width_mm':200,'height_mm':122,'width_px':200*40/7,'height_px':122*40/7,'interfaces':['console','eth1','eth2','eth3','eth4','eth5','eth6','eth7','eth8','sfp1','dc','microUSB'],'points':points},indent=2)+'\n')
subprocess.run(['inkscape',str(out),'--export-width=1400',f'--export-filename={P/"CRS109-migration-preview.png"}'],check=True)
print('candidate blob',subprocess.check_output(['git','hash-object',str(out)]).decode().strip(), 'points',points)
