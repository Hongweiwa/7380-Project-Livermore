import json,re
p=json.load(open('tmp/pdfs/pages.json'))
terms=re.compile(r'\b(risk\w*|loss\w*|losing|lost|margin\w*|capital|danger\w*|mistake\w*|ruin\w*|debt\w*|bankrupt\w*|stop\w*|protect\w*|safety|safe\w*|caution\w*|liquidat\w*|averag\w*|pyramid\w*|cash|credit\w*|borrow\w*|wrong|cover\w*|insurance|surplus|recover\w*|ignor\w*|warning\w*)\b',re.I)
starts=[9,23,39,49,67,81,93,101,115,133,147,161,179,193,211,221,239,255,265,279,287,305,327,339,349]
for c,(a,b) in enumerate(zip(starts,starts[1:]),1):
 out=[]
 for page in p[a-1:b-1]:
  t=re.sub(r'\s+',' ',page['text'])
  # Read every page's highest-density continuous passage plus its opening context.
  words=t.split(); candidates=[]
  for i in range(0,max(1,len(words)-100),35):
   w=' '.join(words[i:i+140]); matches=terms.findall(w)
   score=len(matches)+len(set(x.lower() for x in matches))
   candidates.append((score,i,w))
  score,i,w=max(candidates)
  out.append(f'[PDF/printed p. {page["pdf_page"]}] '+w)
 open(f'tmp/pdfs/screen-{c:02}.txt','w').write('\n\n'.join(out))
