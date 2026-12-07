from pathlib import Path
from collections import Counter
import json,re
base=Path('tmp/personal')
pages=json.loads(Path('tmp/timing/pages.json').read_text())
rows=[r.split('|') for r in (base/'rows').read_text().splitlines()]
def nums(p):
 a,*b=map(int,p.split('-'))
 return range(a,(b or [a])[0]+1)
def source(p):return ' '.join(pages[str(n)] for n in nums(p))
def fix(i,p=None,k=None,q=None,a=None,s=None,td=None):
 for j,v in enumerate([td,p,k,q,a,s]):
  if v:rows[i-1][j]=v
def check():
 print(len(rows),*[Counter(r[0][j] for r in rows) for j in range(3)])
 for i,(td,p,k,q,a,s) in enumerate(rows,1):
  if k.lower() not in source(p).lower() or len(a.split())<30 or 'Livermore' not in a:print(i,p,k,len(a.split()),q)
if __name__=='__main__':check()
