# 版心越界检查：检测图表、文字是否超出左右边距或压到页脚。
# 用法：python3 tools/margin_check.py tjumain.pdf
import sys, subprocess, glob, os, tempfile, re
import numpy as np
from PIL import Image
pdf=sys.argv[1]; DPI=60; sc=DPI/72
tmp=tempfile.mkdtemp()
subprocess.run(['pdftoppm','-r',str(DPI),'-gray',pdf,os.path.join(tmp,'p')],check=True)
LEFT=73.7; RIGHT=595.28-73.7; TOP=73.7; BOT=841.89-73.7
for f in sorted(glob.glob(os.path.join(tmp,'p-*.pgm'))):
    pg=int(re.search(r'-(\d+)\.pgm',f).group(1))
    if pg==1: continue
    a=np.array(Image.open(f)).astype(int)
    y0=int((TOP-4)*sc); y1=int((BOT+2)*sc)
    xl=int((LEFT-3)*sc); xr=int((RIGHT+3)*sc)
    reg=a[y0:y1]
    lm=reg[:, :xl]; rm=reg[:, xr:]
    li=np.where((lm<215).any(axis=0))[0]; ri=np.where((rm<215).any(axis=0))[0]
    msg=[]
    if len(li): msg.append(f'L over {(xl-li[0])/sc:.0f}pt')
    if len(ri): msg.append(f'R over {(ri[-1]+1)/sc:.0f}pt')
    bot=a[int((BOT+3)*sc):int((BOT+22)*sc), int(LEFT*sc):int(RIGHT*sc)]
    if (bot<215).any(): msg.append('BOTTOM overflow')
    top=a[int((TOP-14)*sc):int((TOP-6)*sc), int(LEFT*sc):int(RIGHT*sc)]
    if msg:
        rows=np.where(((lm<215).any(axis=1)) | ((rm<215).any(axis=1)))[0]
        if len(rows): msg.append(f'y {(rows[0]+y0)/sc:.0f}-{(rows[-1]+y0)/sc:.0f}')
        print(pg,' '.join(msg))
