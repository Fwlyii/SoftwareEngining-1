# 排版自检：检查页面占位（低于 45% 或出现大块空白）与段末短行。
# 用法：python3 tools/layout_check.py tjumain.pdf 起始页 结束页
import os, tempfile
tmp = tempfile.mkdtemp()
import sys, subprocess, re, numpy as np
from PIL import Image
import xml.etree.ElementTree as ET
pdf=sys.argv[1]; first=int(sys.argv[2]); last=int(sys.argv[3])
# geometry: A4 595.28x841.89; margins 2.6cm=73.7pt; head 6mm + headsep 6.5mm above text
TOP=73.7; BOT=841.89-73.7; LEFT=73.7; RIGHT=595.28-73.7
DPI=40; sc=DPI/72
subprocess.run(['pdftoppm','-r',str(DPI),'-gray','-f',str(first),'-l',str(last),pdf,os.path.join(tmp,'p')],check=True)
import glob
files=sorted(glob.glob(os.path.join(tmp,'p-*.pgm')))
print("== page fill (<0.45) and big vertical gaps (>0.22 of text height)")
for f in files:
    pg=int(re.search(r'-(\d+)\.pgm',f).group(1))
    a=np.array(Image.open(f))
    y0=int(TOP*sc); y1=int(BOT*sc); x0=int(LEFT*sc); x1=int(RIGHT*sc)
    reg=a[y0:y1, x0:x1]
    rows=np.where((reg<200).sum(axis=1)>0)[0]
    if len(rows)==0: print(pg,'EMPTY'); continue
    fill=(rows[-1]+1)/reg.shape[0]
    gaps=np.diff(rows); g=gaps.max()/reg.shape[0]
    flag=[]
    if fill<0.45: flag.append(f'fill={fill:.2f}')
    if g>0.22: flag.append(f'gap={g:.2f}@{rows[np.argmax(gaps)]/reg.shape[0]:.2f}')
    if flag: print(pg,' '.join(flag))
print("== short last lines (body-size text, width < 52pt)")
xml=subprocess.run(['pdftotext','-bbox-layout','-f',str(first),'-l',str(last),pdf,'-'],capture_output=True,text=True).stdout
xml=re.sub(r'<!DOCTYPE[^>]*>','',xml)
root=ET.fromstring(xml.replace('xmlns="http://www.w3.org/1999/xhtml"',''))
for pi,page in enumerate(root.iter('page')):
    for blk in page.iter('block'):
        lines=list(blk.iter('line'))
        for i,ln in enumerate(lines):
            x0=float(ln.get('xMin'));x1=float(ln.get('xMax'));y0=float(ln.get('yMin'));y1=float(ln.get('yMax'))
            h=y1-y0; w=x1-x0
            words=''.join(wd.text or '' for wd in ln.iter('word'))
            if i>0 and 10.5<h<14.5 and w<52 and y0>TOP and y1<BOT-20:
                prev=lines[i-1]; pw=float(prev.get('xMax'))-float(prev.get('xMin'))
                if pw>300 and not re.fullmatch(r'[\d\s\-–—]+',words):
                    print(first+pi, f'y={y0:.0f}', repr(words))
