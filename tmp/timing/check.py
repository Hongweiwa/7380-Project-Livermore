import json,re,collections
from pathlib import Path
base=Path('tmp/timing')
pages=json.loads((base/'pages.json').read_text())
rows=[r.split('|') for r in (base/'rows').read_text().splitlines()]
def nums(p):
 a,*b=map(int,p.split('-'))
 return range(a,(b or [a])[0]+1)
def source(p):return ' '.join(pages[str(n)] for n in nums(p))
if __name__=='__main__':
 print(len(rows),collections.Counter(r[0][0] for r in rows))
 for i,(t,p,k,q,a,s) in enumerate(rows,1):
  if k.lower() not in source(p).lower() or len(a.split())<30: print(i,p,k,len(a.split()))
