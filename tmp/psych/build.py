from edit import *
import csv,statistics,itertools,hashlib
from collections import Counter
out=Path('output')
def file(n):return out/('Livermore_Psychology_'+n)
chapters='I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV'.split()
starts=[9,23,39,49,67,81,93,101,115,133,147,161,179,193,211,221,239,255,265,279,287,305,327,339]
assert all(pages[str(p)].split()[0]==c for c,p in zip(chapters,starts))
def chapter(n):return chapters[sum(n>=p for p in starts)-1]
types=dict(C='Conceptual',E='Explanatory',H='Historical case study',S='Hypothetical scenario',P='Comparative',M='Mistake and lesson')
diff=dict(B='Basic',I='Intermediate',A='Advanced')
topics=['Fear, greed, hope and emotional reactions', 'Patience and self-control', 'Trading discipline and consistency', 'Independent judgment and external influences', 'Overconfidence, ego and stubbornness', 'Psychological responses to profits and losses', 'Crowd psychology and market behavior', 'Impulsive trading and the desire for action', 'Historical examples of psychological mistakes', 'Personal growth and psychological lessons']
counts=[15,15,12,12,10,12,12,10,12,10]
evidence=dict(P='Explicit psychological principle',F='Historical example with a directly reported feeling',N='Historical example',I='Supported interpretation beyond the explicit account',H='Hypothetical application')
check()
header=['questions','answers','labels']
rh=['question_id','question','chapter','pdf_page','source_summary']
def write(n,h,rr):
 with file(n+'.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.writer(f);w.writerow(h);w.writerows(rr)
def read(n,h):
 with file(n+'.csv').open(encoding='utf-8',newline='') as f:
  head,*data=csv.reader(f,strict=True)
 assert head==h and len(data)==120
 for r in data:
  assert len(r)==len(h) and all(v.strip()==v and v and '\n' not in v and '\r' not in v for v in r)
 return data
rx=re.compile(r' \(Chapter ([IVX]+), (p\.|pp\.) (\d+(?:–\d+)?)\)$')
qa=[];refs=[];used=set()
for i,(td,p,k,q,a,s) in enumerate(rows,1):
 ns=nums(p);ch=chapter(ns.start);pg=p.replace('-','–')
 assert all(chapter(j)==ch and pages[str(j)].split()[-1]==str(j) for j in ns),(i,p)
 assert k.casefold() in source(p).casefold(),(i,k)
 used.update(ns)
 suffix=f" (Chapter {ch}, {'p.' if len(ns)==1 else 'pp.'} {pg})"
 qa.append([q,a+suffix,'Psychology'])
 assert 'Livermore' in a and (td[0]=='S')==(td[2]=='H')
 if td[0]=='S':
  assert q.startswith(('Imagine','Suppose','Consider','If ','A ','In ','During ','After ','An ','Two ','While '))
 s=evidence[td[2]]+'. '+s
 refs.append([str(i),q,ch,pg,s])
assert len(rows)==120 and sum(counts)==120
write('QA',header,qa);write('References',rh,refs)
orig=read('QA',header)
before=[file(f+'.csv').read_bytes() for f in ['QA','References']]
training=[]
for q,a,l in orig:
 body,n=rx.subn('',a);assert n==1
 training.append([q,body,l])
write('Training',header,training)
assert before==[file(f+'.csv').read_bytes() for f in ['QA','References']]
Q=read('QA',header);R=read('References',rh);T=read('Training',header)
assert Q==qa and R==refs and T==training
for i,((q,a,l),(qt,at,lt),(idx,qr,ch,pg,s)) in enumerate(zip(Q,T,R),1):
 m=rx.search(a)
 assert m and m.groups()==(ch,'pp.' if '–' in pg else 'p.',pg)
 assert q==qt==qr and l==lt=='Psychology' and idx==str(i)
 assert a[:m.start()]==at==rows[i-1][4] and at.endswith('.') and q.endswith('?')
 assert not re.search(r'\b(?:chapters?|pages?|pp?\.\s*\d|ch\.\s*[IVX])|\[\d+\]',at,re.I)
assert not re.search(r'livings?ton|lawrence|\blarry\b|\b(?:RSI|MACD|Bollinger)\b',str([Q,R,T]),re.I)
def tokens(x):
 return re.findall(r"\d+(?:[.,]\d+)*|[a-zà-öø-ÿ]+(?:['-][a-zà-öø-ÿ]+)*",x.casefold().replace('’',"'"))
qs,ans=[[r[j] for r in T] for j in [0,1]]
lengths=lambda ss:[len(tokens(x)) for x in ss]
ql,al=lengths(qs),lengths(ans)
assert min(al)>=30 and max(al)<=80
vocab=Counter(t for s in qs+ans for t in tokens(s))
def similar(ss):
 bags=[set(tokens(s)) for s in ss]
 return sorted([(len(a&b)/len(a|b),i+1,j+1) for (i,a),(j,b) in itertools.combinations(enumerate(bags),2)],reverse=True)
for ss in [qs,ans,[r[1] for r in Q]]:
 assert len(set(ss))==len({tuple(tokens(x)) for x in ss})==120
sq,sa=similar(qs),similar(ans)
tc=Counter(r[0][0] for r in rows);dc=Counter(r[0][1] for r in rows);cc=Counter(r[2] for r in R)
assert [tc[k] for k in types]==[25,25,20,20,15,15] and set(cc)==set(chapters)
def stat(vals):return f'{min(vals)}–{max(vals)} | {statistics.mean(vals):.2f} | {sum(vals):,}'
examples=[1,24,48,84,103]
print(stat(ql),stat(al),len(vocab),sum(ql+al),len(used),dc,cc)
print(sq[:12],sa[:12])
for i in examples:print(i,Q[i-1][:2])

assert all(hashlib.sha256(Path(k).read_bytes()).hexdigest()==v for k,v in json.loads((base/'prior.json').read_text()).items())
