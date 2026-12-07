from data import *
import csv,math,itertools,hashlib
from collections import defaultdict
old={}
for name in ['PersonalLife','Timing','RiskManagement','StrategyDevelopment','Adaptability']:
 def reader(kind):
  path=Path('output')/f'Livermore_{name}_{kind}.csv'
  with path.open(encoding='utf8',newline='') as f:
   h,*v=csv.reader(f,strict=True)
  assert len(v)==120 and h==(['question_id','question','chapter','pdf_page','source_summary'] if kind=='References' else ['questions','answers','labels'])
  return v
 a,b,c=map(reader,['QA','Training','References'])
 assert all(x[0]==y[0]==z[1] for x,y,z in zip(a,b,c))
 old[name]=[(q,a) for q,a,l in b]
stop=set("the a an in to of with at it is was this how why what which when and or for on from as by had has have some can could would might that his its they did does do than he there their make be been about after into during through before more so trading trader traders livermore livermores jesse according book account narrative market markets stock stocks suppose imagine method approach strategy example".split())
def terms(s):
 words=re.findall(r'[a-z]+|\d+(?:[.,]\d+)*',s.casefold())
 return [w.removesuffix('s') for w in words if w not in stop and len(w)>1]
def norm(s):return ' '.join(re.findall(r'\w+',s.casefold()))
def score(rows,field):
 cur=[(r[3],r[4]) for r in rows]
 legacy=sum(old.values(),[])
 docs=cur+legacy
 bag=[Counter(terms(q if field=='q' else q+' '+a)) for q,a in docs]
 df=Counter(k for b in bag for k in b)
 vectors=[]
 for b in bag:
  v={k:(1+math.log(n))*(1+math.log((len(bag)+1)/(1+df[k]))) for k,n in b.items()}
  z=math.sqrt(sum(n*n for n in v.values()))
  vectors.append({k:n/z for k,n in v.items()})
 def cos(i,j):return sum(v*vectors[j].get(k,0) for k,v in vectors[i].items())
 inside=sorted([(cos(i,j),i+1,j+1) for i,j in itertools.combinations(range(120),2)],reverse=True)
 outside=sorted([(cos(i,j),i+1,list(old)[(j-120)//120],(j-120)%120+1) for i in range(120) for j in range(120,len(docs))],reverse=True)
 return inside,outside
def show(rows,limit=25):
 for mode in ['q','qa']:
  a,b=score(rows,mode)
  print(mode,'inside',[(round(s,2),i,j) for s,i,j in a[:limit]])
  for s,i,k,j in b[:limit]:print(round(s,2),i,k[:2],j,old[k][j-1][0])
if __name__=='__main__':show(rows)
