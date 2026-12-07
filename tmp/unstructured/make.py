from polish import *
from audit import *
o.mkdir(exist_ok=True)
title='Reminiscences of a Stock Operator'
bib='Edwin Lefèvre, *Reminiscences of a Stock Operator*, 2008 edition, John Wiley & Sons, Wiley Investment Classics. ISBN 978-0-471-77088-6.'
book={'title':title,'author':'Edwin Lefèvre','edition':'2008','publisher':'John Wiley & Sons','isbn':'978-0-471-77088-6'}
O=['9-13:grammar school;179-181:Chicago;305-306:Barnes;325:dressmaker','94-95:reaction;123-124:probabilities;241-243:Utah;285-286:manipulation','45-46:ticker;94-95:reaction;203-205:leaders;241-243:Utah','104-106:margins;186-189:Williamson;241-243:Utah','45-47:execution;203-205:leaders;251-254:Hot Springs;262-263:buying','145-146:hope;171-172:wheat;187-188:gratitude;199-201:tempted']
assert all(D[str(i)].split()[0]==c for i,c in zip(st,cs))
def sources(line):
 ans=[]
 for s,k,ns in spans(line):
  assert k.lower() in ' '.join(D[str(n)] for n in ns).lower(),(s,k)
  assert all(ch(p)==ch(ns[0]) and D[str(p)].split()[-1]==str(p) for p in ns)
  ans.append(dict(source_file=src.name,chapter=ch(ns[0]),chapter_title=None,printed_page_start=ns[0],printed_page_end=ns[-1],pdf_page_start=ns[0],pdf_page_end=ns[-1],citation=cite(ch(ns[0]),s.replace('-','–'))))
 return ans
def pages(p):return {n for r in p['sources'] for n in range(r['pdf_page_start'],r['pdf_page_end']+1)}
def source_line(id,ss):return '*Lefèvre (2008), '+'. '.join(x['citation'] for x in ss)+'.*  ·  `'+id+'`'
M=[];P={};texts={};counts={};allpages=set();allcsv=set.union(*U.values())
for j,c in enumerate(cats,1):
 doc='livermore_'+c.lower().replace(' ','_');f='Livermore_'+c.replace(' ','_')+'_Unstructured.md'
 h,intro,*body=lines(j)
 parts=['# '+h,'**Knowledge category**  ·  '+c+'  \n**Document ID**  ·  `'+doc+'`  \n**Primary source**  ·  '+bib+'  \n**Source file**  ·  `'+src.name+'`',
 'Jesse Livermore is the consistent subject name for the trader portrayed in Lefèvre’s fictionalized narrative. The overview synthesizes the cited passages. The text paraphrases the book and identifies interpretive readings through attribution, qualifying language or an explicit interpretation label. It supplies no independent biographical verification. Other people’s stories are attributed in context. Roman numerals identify the book’s untitled chapters. The printed pages cited here match one-based PDF positions.']
 sections=[];texts[c]=[];P[c]=[]
 for l in ['# Overview',O[j-1]+'|Overview|'+intro]+body:
  if l.startswith('# '):
   group=l[2:];parts.append('## '+group);sections.append({'heading':group,'passages':[]});continue
  spec,head,para=l.split('|');ss=sources(l)
  id=doc+'_'+str(len(P[c])).zfill(3)
  if head!='Overview':parts.append('### '+head)
  para=para.replace(' ~ ','\n\n**Interpretation.** ')
  assert len(tokens(para))>=48,(c,head)
  parts.extend([para,source_line(id,ss)])
  p={'passage_id':id,'heading':head,'sources':ss,'word_count':len(tokens(para.replace('**Interpretation.** ','')))}
  sections[-1]['passages'].append(p);P[c].append(p);texts[c].append(para);allpages.update(pages(p))
 assert all(g['passages'] for g in sections)
 (o/f).write_text('\n\n'.join(parts)+'\n',encoding='utf-8')
 cnt=sum(p['word_count'] for p in P[c]);csused=[a for a in cs if any(s['chapter']==a for p in P[c] for s in p['sources'])]
 M.append(dict(document_id=doc,filename=f,title=h,category=c,language='English',source_books=[book],source_files=[src.name],source_sha256=sha(src),word_count=cnt,section_count=len(sections),subsection_count=len(P[c])-1,passage_count=len(P[c]),chapters=csused,source_verification_status='Verified chapter and page locations against the supplied PDF. AI-assisted interpretation of the narrative. No independent historical verification.',sha256=sha(o/f),sections=sections))
 cover=set.union(*[pages(p) for p in P[c]])
 counts[c]=(len(cover),sum(bool(set(a[3])&cover) for a in A[c]),len(cover-U[c]),sorted(cover-allcsv))
(o/'metadata.json').write_text(json.dumps(M,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
if __name__=='__main__':
 for c,m in zip(cats,M):
  print(c,m['word_count'],m['section_count'],m['passage_count'],counts[c],[(a[4],a[0][:26]) for a in A[c] if not set(a[3])&set.union(*[pages(p) for p in P[c]])][:20])
 print('pages',len(allpages),'gaps',sorted(n for n in range(9,345) if D[str(n)] and n not in allpages))

