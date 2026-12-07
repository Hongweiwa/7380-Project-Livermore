from pathlib import Path
import re,json,csv,collections
from pypdf import PdfReader
p=Path('tmp/unstructured')
pdf=next(Path('.').glob('*.pdf'))
d={str(i):' '.join(x.extract_text().split()) for i,x in enumerate(PdfReader(pdf).pages,1)}
print(len(d),sum(d[k]!=' '.join(v.split()) for k,v in json.load(open('tmp/timing/pages.json')).items()))
(p/'pages.json').write_text(json.dumps(d))
used=set()
for f in sorted(Path('.').rglob('*_QA.csv')):
 def rd(s):
  with open(str(f).replace('_QA.',s),encoding='utf8') as h:return list(csv.reader(h,strict=True))
 q,t,r=map(rd,['_QA.','_Training.','_References.'])
 print(f,len(q)-1,collections.Counter(x[2] for x in q[1:]),q[0],r[0],r[1][:4],q[1][1][-55:])
 for x in r[1:]:
  for a,b in re.findall(r'(\d+)(?:[–-](\d+))?',x[3]):used.update(range(int(a),int(b or a)+1))
print('uncited',sorted(set(range(9,345))-used))
print('notebook',[(len(''.join(c['source'])),len(c.get('outputs',[]))) for c in json.load(open('JesseLivermore_Assignment.ipynb'))['cells']])
