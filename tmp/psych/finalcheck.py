from report import *
paths=list(out.glob('Livermore_Psychology_*'))
assert len(paths)==5
assert all(not re.search(r"livingstone?|\blarry\b|\blawrence\b|TODO|FIXME|\ufffd",f.read_text(),re.I) for f in paths)
n=file('Presentation_Notes.md').read_text()
v=file('Validation_Report.md').read_text()
assert list(map(int,re.findall(r'^## (\d+)\.',n,re.M)))==list(range(1,21))
assert all('| '+Q[i-1][1]+' | '+T[i-1][1]+' |' in n and Q[i-1][0] in n for i in examples)
for t in [v,n]:
 assert f'{sum(ql+al):,}' in t and f'{len(vocab):,}' in t and str(len(cross)) in t
 for block in t.split('\n\n'):
  if block.startswith('|'):assert len(set(line.count('|') for line in block.strip().splitlines()))==1
assert list(inside)==[(55,59)] and len(cross)==19
assert len(used)==152 and len(pages)==348
assert all(hashlib.sha256(Path(k).read_bytes()).hexdigest()==h for k,h in json.loads((base/'prior.json').read_text()).items())
assert all(not re.search(r'\b(?:chapter|pages?)\b|\bp{1,2}\.\s*\d',q+' '+a,re.I) for q,a,l in T)
print('Verified',len(paths),'files. Prior hashes',nprior,'types',tc,'difficulty',dc,'pages',len(used),'word counts',stat(ql),stat(al),sum(ql+al),len(vocab))
