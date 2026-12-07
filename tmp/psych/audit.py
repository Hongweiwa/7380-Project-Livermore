from edit import *
import similar as s
for m in ['q','qa']:
 a,b=s.score(rows,m);print(m,[(round(v,2),i,j) for v,i,j in a[:16]])
 for v,i,k,j in b:
  if v>=.295:print(round(v,2),i,k[:2],j,s.old[k][j-1][0])
