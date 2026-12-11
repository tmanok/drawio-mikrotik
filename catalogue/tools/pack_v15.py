#!/usr/bin/env python3
"""Append a QA-approved SVG to a v1.5 category library, locally only."""
import argparse, base64, hashlib, json, math, re
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

SCALE = 40 / 7

def entries(raw):
    root = ET.fromstring(raw)
    if root.tag != 'mxlibrary':
        raise ValueError('Expected mxlibrary root')
    return json.loads(root.text)

def append_entry(raw, svg, spec):
    root = ET.fromstring(svg)
    if root.tag != '{http://www.w3.org/2000/svg}svg':
        raise ValueError('Expected SVG root')
    for node in root.iter():
        if node.tag.rsplit('}',1)[-1] in {'text','image','filter','script','foreignObject'}:
            raise ValueError(f'Forbidden element: {node.tag}')
        for k,v in node.attrib.items():
            if k.rsplit('}',1)[-1].lower().startswith('on'):
                raise ValueError('Event handler')
            if k.rsplit('}',1)[-1]=='href' and not v.startswith('#'):
                raise ValueError('External reference')
            if re.search(r'url\s*\(\s*[\"\']?(?!#)[^#\s]',v):
                raise ValueError('External URL')
    def mm(k):
        value=root.attrib[k]
        if not re.fullmatch(r'[0-9]+(?:\.[0-9]+)?mm',value):
            raise ValueError('Use explicit mm dimensions')
        return float(value[:-2])
    width,height=mm('width'),mm('height')
    _,_,vw,vh=map(float,root.attrib['viewBox'].split())
    if min(width,height,vw,vh)<=0 or not math.isclose(width/height,vw/vh,rel_tol=.001):
        raise ValueError('Invalid dimensions or stretched viewBox')
    if not all(math.isclose(actual,spec[key],abs_tol=.001) for actual,key in [(width,'width_mm'),(height,'height_mm')]):
        raise ValueError('Dimensions disagree with reviewed spec')
    w,h=round(width*SCALE,2),round(height*SCALE,2)
    pts=spec['points']; names=spec['interfaces']; title=spec['title']
    if not pts or len(pts)!=len(names) or len(set(names))!=len(names) or len({tuple(p) for p in pts})!=len(pts):
        raise ValueError('Expected one unique point per named interface')
    if any(len(p)!=3 or not all(isinstance(v,(float,int)) and math.isfinite(v) for v in p) or not (0<=p[0]<=1 and 0<=p[1]<=1 and p[2]==0) for p in pts):
        raise ValueError('Invalid normalized anchor')
    old=entries(raw)
    if any(e['title']==title for e in old):
        raise ValueError('Duplicate title; identity/alias checks also required')
    encoded=base64.b64encode(svg).decode('ascii')
    style='shape=image;verticalLabelPosition=bottom;labelBackgroundColor=default;verticalAlign=top;aspect=fixed;imageAspect=0;editableCssRules=.*;image=data:image/svg+xml,'+encoded+';points='+json.dumps(pts,separators=(',',':'))+';'
    model=ET.Element('mxGraphModel'); tree=ET.SubElement(model,'root')
    ET.SubElement(tree,'mxCell',{'id':'0'}); ET.SubElement(tree,'mxCell',{'id':'1','parent':'0'})
    cell=ET.SubElement(tree,'mxCell',{'id':'2','parent':'1','style':style,'value':'','vertex':'1'})
    ET.SubElement(cell,'mxGeometry',{'width':f'{w:.2f}','height':f'{h:.2f}','as':'geometry'})
    entry={'xml':ET.tostring(model,encoding='unicode',short_empty_elements=True),'w':w,'h':h,'aspect':'fixed','title':title}
    end=re.search(rb'\s*\]\s*</mxlibrary>\s*$',raw)
    if not end: raise ValueError('Unexpected category library ending')
    serialized=escape(json.dumps(entry,ensure_ascii=False,indent=1)).encode('utf-8')
    result=raw[:end.start()]+(b',' if old else b'')+b'\n '+serialized+raw[end.start():]
    new=entries(result)
    assert new[:-1]==old and new[-1]==entry
    st=ET.fromstring(new[-1]['xml']).find('.//mxCell[@id="2"]').attrib['style']
    assert base64.b64decode(st.split('image=data:image/svg+xml,',1)[1].split(';',1)[0],validate=True)==svg
    assert json.loads(st.split('points=',1)[1].split(';',1)[0])==pts
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('library',type=Path);p.add_argument('svg',type=Path);p.add_argument('spec',type=Path);p.add_argument('output',type=Path);p.add_argument('--draft',action='store_true');a=p.parse_args()
    if a.output.resolve()==a.library.resolve(): raise SystemExit('Refuse in-place edit')
    spec=json.loads(a.spec.read_text()); svg=a.svg.read_bytes()
    if not a.draft and (spec.get('status')!='QA_APPROVED' or spec.get('svg_sha256')!=hashlib.sha256(svg).hexdigest()): raise SystemExit('Reviewed SVG SHA-256 and QA_APPROVED required; use --draft only for local testing')
    a.output.write_bytes(append_entry(a.library.read_bytes(),svg,spec))
if __name__=='__main__':main()
