from make import *
def tbl(h,rows):return '\n'.join('| '+' | '.join(map(str,r))+' |' for r in [h,['---']*len(h),*rows])
flat=[(c,p['passage_id'],t.replace('**Interpretation.** ','')) for c in cats for p,t in zip(P[c],texts[c])]
allqa=[(c,x[4],x[1]) for c in cats for x in A[c]]
def lex(t):return set(norm(t).split())-set('the a an and to of at in for he his she it that with on as by this is which when are can was were from be its more they their has or have livermore'.split())
def jac(x,y):return len(x&y)/len(x|y)
def pairs(rows):
 v=[(c,k,lex(t)) for c,k,t in rows]
 return sorted([(jac(x,y),a,i,b,j) for (a,i,x),(b,j,y) in itertools.combinations(v,2)],reverse=True)
dp=pairs(flat);qp=pairs(allqa)
def ng(t,n):
 a=norm(t).split();return set(zip(*(a[i:] for i in range(n))))
def copied(n):
 known=set().union(*(ng(t,n) for _,_,t in allqa))
 return [(id,known&ng(t,n)) for c,id,t in flat if known&ng(t,n)]
similarities={};linked={}
for c in cats:
 aa=[lex(x[1]) for x in A[c]];bb=[lex(t) for t in texts[c]]
 similarities[c]=max((jac(x,y),i+1,j) for i,x in enumerate(aa) for j,y in enumerate(bb))
 linked[c]=[x[4] for x in A[c] if not set(x[3])&set.union(*(pages(p) for p in P[c]))]
if __name__=='__main__':
 print('closest',dp[:7]);print('within',[t for t in dp if t[1]==t[3]][:3]);print('qa',qp[:5]);print('copied',copied(14)[:5]);print('cross',similarities)
 print('total',sum(m['word_count'] for m in M),'pages',sorted(allpages-allcsv),'passages',len(flat),'spans',sum(len(p['sources']) for c in cats for p in P[c]))
 for c in cats:print(c,[(i,p['heading'][:12]) for i,p in enumerate(P[c]) if re.search('Imperial|Thomas|Bethlehem|wheat|Tropical|Guiana|Chester|Cammack|salesman|solicitation|reputation|Winnipeg|Williamson|creditor|Stove|Sugar|Watts|comparison|reversing|before its|Keene',p['heading'])])

