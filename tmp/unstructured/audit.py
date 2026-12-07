from base import *
def rd(f):
 with f.open(encoding='utf8',newline='') as h:return list(csv.reader(h,strict=True))
def norm(t):return ' '.join(re.findall(r"[a-z0-9]+",t.lower()))
def tokens(t):return re.findall(r"[0-9]+(?:[.,][0-9]+)*|[a-zà-öø-ÿ]+(?:[-’'][a-zà-öø-ÿ]+)*",t.lower())
def nums(t):return set(re.findall(r'(?<!\w)\d[\d,]*\d(?!\w)',t.replace(',','')))
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def name(c):return 'Livermore_'+c.replace(' ','')
def file(c,k):return Path('output')/(name(c)+'_'+k+'.csv')
def cite(c,s):return f"Chapter {c}, {'pp.' if '–' in s else 'p.'} {s}"
A={};U={};errors=[];review=[];names=[];seen=collections.defaultdict(list)
for c in cats:
 q,t,r=[rd(file(c,k)) for k in ['QA','Training','References']]
 assert q[0]==t[0]==['questions','answers','labels'] and r[0]==['question_id','question','chapter','pdf_page','source_summary']
 assert len(q)==len(t)==len(r)==121
 A[c]=[];U[c]=set()
 for i,(x,y,z) in enumerate(zip(q[1:],t[1:],r[1:]),1):
  idx,question,chapter,s,summary=z
  assert question==x[0]==y[0] and x[2]==c==y[2] and all(a.strip() for a in x+y+z)
  ns=rg(s);U[c].update(ns);srcbody=' '.join(D[str(n)] for n in ns)
  assert all(ch(n)==chapter and D[str(n)].split()[-1]==str(n) for n in ns)
  end=' ('+cite(chapter,s)+')'
  if not x[1].endswith(end):errors.append((c,i,'citation',x[1][-48:],s))
  body=x[1].removesuffix(end)
  if body!=y[1]:errors.append((c,i,'training',body[:50],y[1][:50]))
  if re.search('livingstone?|\\blarry\\b',str(x+y+z),re.I):names.append((c,i))
  seen[norm(question)].append((c,i))
  if nums(question+' '+body)-nums(srcbody):review.append((c,i,s,nums(question+' '+body)-nums(srcbody),question))
  A[c].append((question,body,summary,ns,idx))
if __name__=='__main__':
 print('diff',len(errors),errors[:6],'aliases',names[:10],'duplicates',[x for x in seen.values() if len(x)>1]);print('numeric',len(review))
 for c,i,s,n,q in review:print(c[:2],i,s,n,q[:52])

