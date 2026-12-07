from edit import *
import itertools,difflib
for i,(t,p,k,q,a,s) in enumerate(rows,1):
 if k.casefold() not in source(p).casefold() or len(a.split())<30: print('check',i,p,k,len(a.split()))
 print(i,p,q)
def sim(a,b):
 A,B=[set(re.findall('[a-z]+',s.lower())) for s in [a,b]]
 return len(A&B)/len(A|B)
for j in [3,4]:
 scores=sorted([(round(sim(r[j],s[j]),3),i+1,l+1) for (i,r),(l,s) in itertools.combinations(enumerate(rows),2)],reverse=True)
 print(scores[:18])
print([(p,pages[str(p)][:30]) for p in [9,23,39,49,67,81,93,101,115,133,147,161,179,193,211,221,239,255,265,279,287,305,327,339]])
