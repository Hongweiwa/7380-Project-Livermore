from build import *
import similar as sim
assert set(dc)==set(diff) and len(R)==len(Q)==len(T)==120
def table(head,vals):
 return '\n'.join('| '+' | '.join(map(str,v))+' |' for v in [head,['---']*len(head),*vals])
def ids(seq):return ', '.join(map(str,seq))
def bycode(j,labels):
 return table(['Classification','Count','Reference IDs'],[(name,sum(r[0][j]==k for r in rows),ids(i for i,r in enumerate(rows,1) if r[0][j]==k)) for k,name in labels.items()])
b=1;topicrows=[]
for name,n in zip(topics,counts):
 topicrows.append([name,n,f'{b}–{b+n-1}']);b+=n
chrows=[[c,cc[c],ids(i for i,r in enumerate(R,1) if r[2]==c)] for c in chapters]
spans=sum('–' in r[3] for r in R)
inside={};cross={}
for mode in ['q','qa']:
 a,b=sim.score(rows,mode)
 for d,ls in [(inside,a),(cross,b)]:
  for score,*key in ls:
   if score>=.30:d[tuple(key)]=max(d.get(tuple(key),0),score)
checks=[]
for name,legacy in sim.old.items():
 for j in [0,1]:
  assert not ({sim.norm(r[j]) for r in legacy}&{sim.norm(r[j]) for r in T})
 for kind in ['QA','Training','References']:
  raw=(out/f'Livermore_{name}_{kind}.csv').read_bytes()
  assert not raw.startswith(b'\xef\xbb\xbf') and raw.count(b'\r\n')==121
  if kind=='QA':assert all(rx.search(r[1]) for r in list(csv.reader(raw.decode().splitlines()))[1:])
 matches=[(i,j) for i,k,j in sorted(cross) if k==name]
 checks.append([name,14400,0,len(matches),ids(f'{i} / {j}' for i,j in matches)])
print(checks,inside)
bib='Lefèvre, E. (2008). *Reminiscences of a stock operator*. Wiley Investment Classics. John Wiley & Sons, Inc., Hoboken, NJ. Originally published in 1923 by George H. Doran and Company. Paperback ISBN 978-0-471-77088-6. Edition details appear on PDF pages 3–4.'
families=[
('Sugar at the Cosmopolitan',r'Cosmopolitan|bucket.shop drive'),
('Exchange transition and May 9',r'May (?:9|ninth)|Northern Pacific|delayed quotations|lagging tape|ticker lag|first exchange|first day.{0,30}exchange'),
('Partridge and holding through reactions',r'Partridge|Old Turkey'),
('Union Pacific, earthquake and Saratoga',r'Union Pacific|Saratoga|earthquake'),
('Railways and early money strain',r'Great Northern|Northern Pacific|St\. Paul|\bReading (?:shares|pool|short|initially)|railway (?:financ|payment|break|decline)|1906'),
('Anaconda and Palm Beach rally',r'Anaconda|Palm Beach rally'),
('Smelters and the European trip',r'Smelters|Aix.les.Bains'),
('Credit panic and recovery',r'panic of 1907|1907 panic|October 24|Money Post|Atterbury|emergency lending|banker.s appeal|disappearing bids|credit panic|virtually no credit'),
('Stratton, corn and oats',r'Stratton|corn short|corn position|bushels of corn'),
('July cotton and the newspaper',r'July cotton|cotton corner|Liverpool|newspaper.{0,25}cotton'),
('Thomas, cotton and wheat',r'Percy Thomas|Thomas.s|Thomas episode|profitable wheat|losing cotton'),
('Williamson and lost opportunities',r'Williamson|Marquand|Chesapeake|Southern Atlantic|lean years'),
('Bethlehem and the restart',r'Bethlehem|1915 comeback|restart trading|scarce starting capital'),
('1916 leadership and peace reports',r'1916|former leaders|old leaders|replacement leaders|Washington leak|alleged leak|peace reports'),
('Warfare announcement',r'warfare|submarine (?:policy|announcement)|German note|peace (?:prospects|forecast|negotiations)'),
('Coffee and wartime restrictions',r'coffee'),
('Borneo Tin',r'Borneo|Wisenstein'),
('Steel and Utah Copper',r'Utah|black cat|Washington.{0,40}Steel|bullish enough to hold'),
('Wheat and freight disruption',r'winter wheat|spring wheat|wheat sale|wheat demand|scattered buyers|transport delays|railroad strikes'),
('Guiana Gold',r'Guiana'),
('Hot Springs cotton reversal',r'Hot Springs|Philadelphia|cotton decline|small cotton declines'),
('Tropical and Equatorial',r'Tropical|Equatorial'),
('Keene and Amalgamated',r'Amalgamated'),
('Imperial Steel',r'Imperial Steel'),
('Petroleum Products',r'Petroleum Products|Prentiss|Pete Products'),
('Consolidated Stove, both assignments',r'Consolidated Stove|Barnes|Wolff|Stove assignment|promised financing'),
('Public explanations and railway weakness',r'New Haven|Intervale|bear raid'),
('Cotton range and attempted intervention',r'start a cotton|lift cotton|cotton advance|stopped buying|cotton.{0,40}range'),
('Wheat range',r'wheat.{0,55}(?:range|limit|boundary|1\.20)|Winnipeg')]
sets=['Adaptability','PersonalLife','StrategyDevelopment','Timing','RiskManagement']
refsets={};words={}
for n in sets:
 def loadfile(kind):
  with (out/f'Livermore_{n}_{kind}.csv').open(encoding='utf8',newline='') as f:return list(csv.reader(f,strict=True))[1:]
 rr=loadfile('References');tt=loadfile('Training')
 refsets[n]=rr
 words[n]=[(i,' '.join([q,a,r[4]])) for i,((q,a,l),r) in enumerate(zip(tt,rr),1)]
 assert all(q==r[1] for (q,a,l),r in zip(tt,rr))
famtable=table(['Episode','Adaptability','Personal Life','Strategy','Timing','Risk'],[[f]+[ids(i for i,t in words[n] if re.search(p,t,re.I)) or '—' for n in sets] for f,p in families])
chapmap=table(['Chapter','Adaptability','Personal Life','Strategy','Timing','Risk'],[[ch]+[ids(i for i,r in enumerate(refsets[n],1) if ch in re.findall(r'\b[IVX]+\b',r[2])) or '—' for n in sets] for ch in chapters])
assert all(any(c in chapters for c in re.findall(r'\b[IVX]+\b',r[2])) for n in sets for r in refsets[n])
nprior=len(json.loads((base/'prior.json').read_text()))
report=f"""# Adaptability | Validation report

**Release decision.** All three CSVs contain 120 aligned records. The set is suitable for a supervised course experiment and for building a cited retrieval collection. Reliability on unseen questions remains unmeasured.

## Source and coverage plan

{bib}

The supplied PDF was the sole factual source. Earlier project files were consulted for consistency and possible overlap. Before drafting, the coverage plan assigned 120 questions to ten topics, with candidate episodes across all 24 chapters. Each item needed a change in conditions or information, a response and an explanation. A continued holding qualified when the change left the original judgment intact. The final topic counts match the plan.

The name Livermore identifies the trader in Lefèvre’s fictionalized narrative. A narrated transaction is evidence of what the book portrays. It does not independently establish a biographical fact. Other participants retain their own names and decisions. Examples of market operations describe historical practice.

## Automated file checks

Python wrote standard comma-delimited UTF-8 CSV with CRLF endings, no byte order mark and normal quoting of embedded punctuation. A strict reload checked column count and order, complete cells, identifiers, exact records, trimmed text and absence of embedded line breaks.

| File | Exact columns | Data rows |
| --- | --- | ---: |
| QA | questions, answers, labels | 120 |
| References | question_id, question, chapter, pdf_page, source_summary | 120 |
| Training | questions, answers, labels | 120 |

All reference IDs are consecutive from 1 to 120. Questions match exactly across files in order. All 240 label cells contain Adaptability. All answers explicitly identify Livermore. The alternate narrator names are absent. File hashes for {nprior} pre-existing output files were unchanged.

## Citation verification

Text was extracted from the 348-page PDF in reading order and checked against the earlier page transcription. Chapter openings establish Roman numeral boundaries. On every cited page, the printed footer agrees with the one-based PDF position, including front matter in the count. The two numbering systems therefore share the locator written in References. A range includes both endpoints.

Python checked every cited page, a text anchor in each passage, chapter membership and agreement between the inline suffix and reference row. There are **120 citations** covering {len(used)} distinct pages, with {120-spans} single-page citations, {spans} ranges and no unpaginated fallbacks. A text match confirms location. The judgment that a passage supports the condition, response and reasoning came from AI-assisted reading.

## Training equivalence

The saved QA file was read back as the input. An anchored pattern removed exactly one final parenthetical chapter and page citation and the space introducing it. Nothing else was rewritten. Python verified exact equality of all 120 remaining answer strings, including numbers, punctuation and qualifications. QA and References stayed byte-identical while Training was produced. There were **120 removals**, zero remaining citation markers and zero substantive string differences.

## Training statistics

These figures use the reloaded Training questions and answers only. Labels, headers and source notes are excluded. Word counting case-folds text, normalizes curly apostrophes and keeps internal apostrophes and hyphens. Numbers count as words with internal decimal or thousands separators preserved. The vocabulary counts distinct word forms across both fields. A model tokenizer will produce different counts.

| Field | Minimum–maximum words | Mean words | Total words |
| --- | --- | --- | ---: |
| Questions | {stat(ql)} |
| Answers | {stat(al)} |

| Metric | Result |
| --- | ---: |
| Pairs | 120 |
| Unique questions | 120 |
| Unique answers | 120 |
| Total words | {sum(ql+al):,} |
| Distinct word forms | {len(vocab):,} |
| Forms occurring only once | {sum(v==1 for v in vocab.values()):,} |
| Duplicate questions | 0 |
| Duplicate answers | 0 |
| Missing cells across all three files | 0 |
| Answers outside 30–80 words | 0 |
| Known unresolved record defects after review | 0 |
| Unavailable cross-category comparisons | 1 |

## Question types

{bycode(0,types)}

## Topics

{table(['Primary topic','Count','Reference IDs'],topicrows)}

## Difficulty

{bycode(1,diff)}

Basic items ask for one straightforward adjustment. Intermediate items link evidence and action. Advanced items assess competing interpretations, multiple constraints or the limits of an inference. Difficulty is an editorial estimate without learner testing.

## Evidence

{bycode(2,evidence)}

Question type and evidence are separate judgments. An explanation can use a narrated case. An interpretation can draw on an episode while going beyond a direct statement. Each reference summary names the main basis. For scenarios, the citation supports the principle applied to the imagined facts. A scenario is never evidence that the imagined transaction occurred.

## Chapter coverage

{table(['Chapter','Count','Adaptability IDs'],chrows)}

Each item has one contiguous supporting passage and counts once. Representation varies with the available examples. The source has more detail on some adjustments, including panic, changing market leadership and large selling assignments.

## Duplicate screening within Adaptability

Python found 120 distinct questions and 120 distinct answers both verbatim and after word normalization. It ranked word-set overlap between questions and between answers. A second screen compared all 7,140 within-set pairs in two ways, using questions alone and questions joined to citation-free answers.

The second screen used word-level TF-IDF cosine similarity across 600 records. It omitted common words and frequent project terms, removed a final s from terms, and used logarithmic term counts and smoothed inverse document frequency. A score of at least 0.30 in either comparison flagged a pair once. This heuristic retrieves candidates for reading. It cannot establish semantic equivalence.

There were {len(inside)} within-set flags ({ids(f'{i} / {j}' for i,j in sorted(inside))}). IDs 7 and 119 share Petroleum Products. One interprets poor demand after a small rise and the other examines a dispute over whether existing positions caused the revised advice. IDs 21 and 117 concern different lost opportunities. No unresolved interchangeable pair was identified.

## Cross-dataset checks

All 12 earlier CSVs for the four available categories were parsed. The checks covered schema, UTF-8 encoding, record alignment, naming conventions and terminal QA citations. The new set uses the same third-person style and Roman numeral locators. Normalized comparisons found zero identical questions and zero identical training answers across categories.

{table(['Earlier category','Pairs compared','Exact questions','Potential pairs','Adaptability ID / earlier ID'],checks)}

Across 57,600 comparisons, **{len(cross)} potential pairs** involving {len(set(i for i,k,j in cross))} Adaptability rows met the screen. The editorial assessment found **zero unresolved substantial duplicates**. Some answers necessarily share evidence. For instance, ID 59 asks which belief survived a rule change and which action changed. Timing 110 examines the time available to close. ID 115 focuses on what Livermore actually did when the expected buying failed to appear. Risk Management 28 considers control over exposure.

**Unavailable check.** There was no Psychology dataset in the project. Duplication, style and leakage against that category remain untested. Repeat the comparison when it is available.

## Qualitative review

Drafts were reviewed against the book for the initial condition, changed evidence, response, actor and known outcome. The editing pass checked natural wording, self-contained answers, topic boundaries and whether individual prices or quantities had been turned into unsupported rules. A draft about Deacon White repeated earlier questions about testing Sugar. Its replacement examines Walker and Hood revising a decision after a renewed recommendation failed. Other revisions distinguish retaining a position, reducing participation and abandoning a plan.

OpenAI Codex assisted with extraction, comparison, drafting, editing and Python validation. No independent human review or performance evaluation is claimed. Zero known record defects reflects this review. Historical ambiguity, imperfect similarity screening and editorial judgments about category boundaries remain limitations.

## Suitability and next evaluation

- **Training from scratch.** With {sum(ql+al):,} words and only 120 targets, memorization is a serious risk. Names and recurring episodes can predict much of an answer. Vocabulary is narrow and many forms appear once. The constant label cannot independently teach category discrimination.
- **Generalization.** Reserve unfamiliar episodes and genuinely new wording. Assess whether a response identifies the changed condition, chooses a supported adjustment and preserves uncertainty. Report results by category and episode along with a simple retrieval baseline. No model was trained or tested here.
- **Augmentation.** Collect independently written paraphrases, shorter conversational queries, cases with similar initial conditions but different outcomes, and questions whose evidence is insufficient. Review each against the book. Assign related material to a split before generating variants. A general language model would require considerably more varied licensed material.
- **Retrieval.** Index each cited question and answer together. Attach the reference ID, chapter, page and evidence summary as metadata after checking the question. Evaluate retrieval accuracy and answer support separately. If evaluation concerns unseen episodes, exclude their answers from the retrieval index as well.

## Preventing leakage across future splits

The tables below use one-based row numbers in each category’s CSV, excluding the header. Prefix the number with its category when joining files. QA and Training are two versions of one record. Keep them together, along with references, paraphrases and scenarios derived from the same passage.

### Related episode candidates

These are candidate groups for a shared split. A case-specific name or phrase was matched in questions, answers or summaries across all five available categories. A dash means no match under that rule. Overlap is intentional. For example, a cotton question can discuss both the July operation and the later Thomas episode. Read such links before merging groups. A name match can also capture an unrelated event.

{famtable}

### Complete chapter index for checking related passages

{chapmap}

For a conservative test, reserve entire chapters and inspect the episode table for related accounts elsewhere. For a finer split, join rows supported by the same episode or overlapping passages, then merge groups linked by a shared learning objective. Check the earthquake and Saratoga accounts separately even though both involve Union Pacific. Check the two Tropical campaigns together because comparison questions reveal both outcomes. Assign complete groups to training, validation or test, check the achieved balance, and rescan across splits. These are proposed groupings. No partition was generated.

## Source

{bib}
"""
file('Validation_Report.md').write_text(report,encoding='utf8')

paired='\n\n'.join(f"### Example {i} · {types[rows[i-1][0][0]]}\n\n**{Q[i-1][0]}**\n\n"+table(['QA answer','Training answer'],[[Q[i-1][1],T[i-1][1]]]) for i in examples)
script="""The most interesting thing I learned about Jesse Livermore is that the same price movement could lead him to make very different decisions.

For example, Edwin Lefèvre describes a time when Livermore expected a large rally while he was selling short. He knew the rally could erase much of his paper profit. He kept the position because he still believed the wider decline was intact.

In the cotton market, the evidence changed in a different way. For weeks, buyers had returned after heavy selling. Livermore finally accepted that his short position was wrong and closed it. The next day, the usual recovery failed to appear. He sold short again.

Those decisions sound inconsistent until we ask what had changed. In the first case, the rally fitted the forecast. In the second, the behavior that justified closing the trade had disappeared.

That distinction shaped the Adaptability dataset. Each question focuses on what changed, how Livermore responded, and why. The collection includes 120 examples across all 24 chapters, with explanations, comparisons, historical cases, mistakes and clearly marked hypothetical situations.

AI assisted with drafting and source checks. Each academic answer includes a chapter and page reference. Python created the training version by removing that citation and verified that the rest of every answer stayed identical.

One limitation is that several questions can come from the same episode. For future testing, I would keep those questions together across categories. That would make it easier to tell whether the model can reason about an unfamiliar change in conditions or simply remembers a familiar story."""
notes=f"""# Jesse Livermore | Adaptability

Presentation preparation for the question *How does the trader adjust under different or adverse market conditions?* The first-person passages are suggested remarks. Adapt them to your own reading.

## 1. What I learned

I found it useful to ask which part of a trading judgment had changed. A decline might weaken confidence in one stock, alter the outlook for a whole industry or create a chance to close a short position. The appropriate response depends on which explanation the evidence supports. Livermore sometimes changed the size of a trade, sometimes changed sides and sometimes held through a large movement.

## 2. Responding to changing market conditions

A clear way to discuss an episode is to reconstruct the earlier expectation, identify the observation that challenged it, describe the response and check what remained uncertain. This is a teaching framework drawn from the narrative. Livermore gives no universal formula for choosing among these responses.

| Change | Response in the book | Evidence |
| --- | --- | --- |
| A rally is large but consistent with the decline | Keep the short position | V, p. 78 |
| One stock disappoints while the industry outlook remains favorable | Keep the initial Utah Copper holding and stop adding | XVII, pp. 240–243 |
| Selling no longer produces the customary recovery in cotton | Reopen a short position that had just been closed | XVII, pp. 251–253 |
| Official restrictions alter the terms of a coffee trade | Sell the contracts despite retaining the supply forecast | XV, pp. 215–217 |

## 3. Bull and bear markets

The 1916 transition illustrates a gradual response. Earlier leaders weakened while other stocks still rose. Livermore sold the former leaders, took short positions in them and bought replacements. When the replacements also faltered and weakness became general, Livermore expanded the bearish position. The breadth of the change determined how much of the earlier judgment to revise. (Chapter XIV, pp. 203–205)

## 4. Uncertainty, volatility and unexpected events

- **Incomplete information.** Interrupted wires left Livermore with a single troubling Anaconda quotation. Restored reports revealed how the recovery actually developed. Its failure to continue prompted a sale. (Chapter IX, pp. 117–118)
- **Panic.** Disappearing bids in 1907 made still larger paper gains look difficult to realize. Livermore began covering and then bought shares for a recovery. (Chapter IX, pp. 130–131)
- **Changed rules.** A maximum coffee price and a deadline for closing contracts restricted what the trader could do. Commercial confidence could not remove that constraint. (Chapter XV, pp. 215–217)

## 5. Reconsidering an opinion when evidence conflicts

In a later Tropical Trading campaign, industry prospects looked poor. The stock nevertheless rose against considerable selling. Livermore closed the short position and bought shares while retaining a bearish view of the general market. The most useful detail is the narrow scope of the revision. Evidence about one stock warranted changing that position. The wider forecast could still stand. (Chapter XVIII, pp. 262–263)

## 6. Successful adaptations in the narrative

**Cotton at Hot Springs.** Repeated rebounds justified closing a losing short. Their disappearance justified reconsidering it almost immediately. After renewed selling and a sharp break, Livermore covered in Philadelphia and recovered nearly the previous loss. The sequence explains why consistency could require opposite actions on successive days. (Chapter XVII, pp. 251–254)

**Consolidated Stove.** Unexpected demand allowed the bank’s block to be sold during a rise. In a later assignment, enthusiasm had faded. Revised terms and buyers attracted by the decline allowed the remaining pool holdings to be sold. The same stock called for two different approaches. (Chapter XXII, pp. 318–320 and 323–324)

## 7. Unsuccessful adaptations and lessons

**Delayed quotations.** During the May 9 panic, Livermore switched from selling to buying after learning how low the sales had been executed. Prices changed again before the new orders reached the floor. Speed of decision could not compensate for stale information. (Chapter III, pp. 45–46)

**Cotton and Percy Thomas.** Livermore adopted a bullish interpretation, then increased purchases as cotton disappointed. When reducing overall commitments, Livermore sold profitable wheat and retained the weaker cotton. The adjustment reduced total exposure but left the least convincing position in place. (Chapter XII, pp. 170–172)

## 8. Flexibility and consistency

A consistent question runs through the cases. Does the evidence that justified the position still hold? If a rally fits a larger decline, holding can be reasonable. If expected buyers disappear, the original argument needs another look. The line of least resistance describes the direction in which prices encounter less opposition. That direction can change, and a narrow range can leave it unclear. (Chapter V, p. 78. Chapter X, pp. 136–140.)

## 9. Dataset design

The coverage plan was prepared before drafting. It assigned one principal objective to each question and distributed examples across ten topics. Each answer names Livermore and includes enough context to be read independently. Reference summaries separate stated principles, narrated examples, supported interpretations and hypothetical applications.

{table(['Topic','Pairs','Row IDs'],topicrows)}

All 24 chapters contribute. Difficulty estimates are {dc['B']} basic, {dc['I']} intermediate and {dc['A']} advanced. The validation report gives row-level classifications and chapter counts.

## 10. Why different question types were included

| Type | Count | Learning objective |
| --- | ---: | --- |
| Conceptual | 25 | Identify what a change can mean |
| Explanatory | 25 | Connect changed evidence to a decision |
| Historical case study | 20 | Reconstruct what happened in sequence |
| Hypothetical scenario | 20 | Apply a documented principle to an imagined situation |
| Comparative | 15 | Explain why similar changes can call for different actions |
| Mistakes and lessons | 15 | Identify missing, delayed or excessive adjustments |

## 11. Boundaries with the other five categories

A question belongs here when removing the change in circumstances would remove the main reason for the answer.

| Other category | Its emphasis | Adaptability question about related material |
| --- | --- | --- |
| Personal Life | Experience and background | How did new constraints change participation? |
| Strategy Development | Construction of the method | Which part of a plan stopped fitting the evidence? |
| Timing | Point of entry or exit | What changed enough to justify reversing an earlier decision? |
| Risk Management | Protection from loss | Why did a change in demand alter the desired position? |
| Psychology | Emotion and judgment | What observable development called for a different response? |

## 12. Naming and terminology

Jesse Livermore is the standardized name for the trader portrayed in the book. A consistent subject helps link related passages across categories. The source remains a fictionalized account. An anecdote about another trader stays attributed to that person.

Terminology matters especially for reversals. Buying to cover closes a short position. A further purchase can establish a long position. Keeping those actions distinct prevents an answer from implying that every exit expresses the opposite forecast.

## 13. Source verification

The uploaded 2008 edition supplied all factual evidence. Chapter headings and printed page footers were checked against PDF positions. They agree on every cited page. Each reference row identifies the evidence and explains the link to the answer. A hypothetical case cites the underlying principle.

Python checked locators, passage anchors, citation formatting and alignment. AI-assisted reading addressed whether the passage supported the interpretation. For a live demonstration, open reference ID 59, go to printed page 216 and locate the maximum price and deadline. Those terms explain why Livermore closed the coffee contracts.

## 14. Transformer and retrieval preparation

Training was derived from the saved QA file by removing one terminal citation per answer. Python verified identical questions, order, labels and remaining answer text. A small Transformer can use each question as input and the clean answer as its target.

For retrieval-augmented generation, preserve the full cited QA passage and attach the matching reference metadata. The evidence classification helps distinguish a hypothetical answer from a narrated event. Keep both versions of each pair together during evaluation.

## 15. Limitations

The book provides one retrospective literary account. Some explanations are uncertain, and historical outcomes cannot validate a universal rule. AI-assisted source judgments merit independent checking.

The training set contains {sum(ql+al):,} words and {len(vocab):,} distinct word forms. A model trained from scratch could memorize phrasing and recurring episodes. Hold out related cases together across categories, then test unfamiliar wording and new situations. The validation report identifies candidate groups. Psychology was unavailable for comparison. No training, retrieval application or performance evaluation was undertaken.

## 16. Five representative question-answer pairs

Each shared question has the label Adaptability. The table displays both complete answer strings exactly as saved.

{paired}

## 17. Bibliography and AI assistance

{bib}

OpenAI Codex assisted with PDF extraction and interpretation, coverage planning, drafting and editing the questions and answers, Python generation and validation, cross-category comparisons, and preparation of these notes and the script. Previous project files were used for comparison only. This record makes no claim that a student independently checked every passage.

## 18. Suggested content for one shared slide

**Adaptability — What changed in the evidence?**

- **Hold.** An expected rally left the larger decline intact.
- **Reverse.** Cotton stopped rebounding after sales.
- **Exit.** Official restrictions changed what the coffee contracts could earn.

**Dataset** — 120 pairs, 24 chapters, cited retrieval and citation-free training.

*Slide footer — Lefèvre (2008), pp. 78, 215–217, 251–254.*

Use this block on one slide alongside a neighboring category if needed to stay within the team’s five-slide limit. Explain the cotton sequence aloud.

## 19. Suggested two-minute presentation script

{script}
"""
file('Presentation_Notes.md').write_text(notes,encoding='utf8')
print('script words',len(script.split()))

