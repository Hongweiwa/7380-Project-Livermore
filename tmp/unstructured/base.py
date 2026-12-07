from pathlib import Path
import re,json,csv,hashlib,collections,itertools,statistics,math
w=Path('tmp/unstructured');o=Path('unstructured_data');src=next(Path('.').glob('*.pdf'));D=json.loads((w/'pages.json').read_text())
cs='I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV'.split()
st=[9,23,39,49,67,81,93,101,115,133,147,161,179,193,211,221,239,255,265,279,287,305,327,339]
def ch(p):return cs[sum(i<=p for i in st)-1]
cats=['Personal Life','Strategy Development','Timing','Risk Management','Adaptability','Psychology']
def rg(s):
 a,*b=map(int,s.replace('–','-').split('-'));return list(range(a,(b or [a])[0]+1))
def spans(line):
 for v in line.split('|')[0].split(';'):
  s,k=v.split(':');ns=rg(s);t=' '.join(D[str(n)] for n in ns)
  if k.lower() not in t.lower() or any(ch(n)!=ch(ns[0]) or D[str(n)].split()[-1]!=str(n) for n in ns):print('ERROR',s,k)
  yield s,k,ns
if __name__=='__main__':
 for i in range(1,7):
  if (w/str(i)).exists():
   for l in (w/str(i)).read_text().splitlines()[2:]:
    if l and not l.startswith('#'):list(spans(l))

