# 扫描表格单元格与正文中只剩 1--3 个字的孤行。
# 用法：python3 tools/short_lines.py tjumain.pdf 起始页 结束页
import sys,subprocess,re
import xml.etree.ElementTree as ET
pdf=sys.argv[1]; first=int(sys.argv[2]); last=int(sys.argv[3])
xml=subprocess.run(['pdftotext','-bbox-layout','-f',str(first),'-l',str(last),pdf,'-'],capture_output=True,text=True).stdout
xml=re.sub(r'<!DOCTYPE[^>]*>','',xml)
root=ET.fromstring(xml.replace('xmlns="http://www.w3.org/1999/xhtml"',''))
for pi,page in enumerate(root.iter('page')):
    for blk in page.iter('block'):
        lines=list(blk.iter('line'))
        if len(lines)<2: continue
        for i in range(1,len(lines)):
            ln=lines[i]; prev=lines[i-1]
            txt=''.join(w.text or '' for w in ln.iter('word'))
            x0=float(ln.get('xMin'));w=float(ln.get('xMax'))-x0
            px0=float(prev.get('xMin'));pw=float(prev.get('xMax'))-px0
            h=float(ln.get('yMax'))-float(ln.get('yMin'))
            core=re.sub(r'[。，、；：）)\.\s]','',txt)
            ncjk=len(re.findall(r'[\u4e00-\u9fff]',core))
            if abs(x0-px0)<3 and pw>3*w and len(core)<=3 and core and not re.fullmatch(r'[\d\-–—/]+',core) and float(ln.get('yMin'))>70:
                ptxt=''.join(w.text or '' for w in prev.iter('word'))
                print(first+pi, repr(ptxt[-12:]), '->', repr(txt))
