from build import *
examples=[43,58,79,104,26]
def table(head,data):
 return '\n'.join('| '+' | '.join(map(str,r))+' |' for r in [head,['---']*len(head),*data])
def dist(heading,labels,values):
 return table([heading,'Pairs','Share'],[(v,values[k],f'{100*values[k]/120:.1f}%') for k,v in labels.items()])
topic_rows=[]
offset=0
for name,count in zip(topics,counts):
 topic_rows.append((name,f'{offset+1}–{offset+count}',count));offset+=count
assert offset==120
chap_rows=[]
for ch,p in zip(chapters,starts):
 ids=[r[0] for r in R if r[2]==ch]
 chap_rows.append((ch,p,len(ids),', '.join(ids)))
index=table(['ID','Question type','Difficulty'],[(i,types[r[0][0]],diff[r[0][1]]) for i,r in enumerate(rows,1)])
book='Lefèvre, E. (2008). *Reminiscences of a stock operator*. Wiley Investment Classics. Hoboken, NJ, John Wiley & Sons, Inc. Originally published in 1923 by George H. Doran and Company. Paperback ISBN 978-0-471-77088-6.'
report=f"""# Timing dataset validation report

The three CSVs contain the same 120 questions in the same order. Each question concerns a decision about when to enter, add, hold, reduce, exit, reverse, or wait. All 24 chapters contribute evidence. **Unresolved row-level issues identified in this review: 0.** Source interpretation and difficulty ratings remain open to independent academic review.

## Source and sampling

{book}

The uploaded PDF supplied all factual material. A coverage plan mapped ten topics to passages across the 24 chapters before drafting. Each row has one primary topic, one question type and one difficulty rating. Overlapping ideas count once in each distribution. The resulting sample emphasizes Chapter X because it develops the line of least resistance and tests it against price ranges. Coverage indicates the selection of passages, not the relative frequency of themes in the book.

Jesse Livermore is the project name for the trader as fictionalized by Lefèvre. Narrative events carry that attribution throughout. Other traders retain their identities. Hypothetical scenarios apply a documented principle, use conditional wording and carry an explicit flag in the reference summary. No independent biographical verification was attempted.

## Preprocessing

Python wrote the cited QA file and the parallel reference file with the standard CSV writer. It then reopened QA, removed one terminal parenthetical chapter and page citation plus its preceding space from each answer, and wrote Training. A byte comparison confirmed that this derivation preserved both input files. Prices, names, punctuation, historical details and question order survive the transformation exactly.

## Automated validation

Python decoded all three files as UTF-8 and reloaded them with strict CSV parsing. It compared every parsed cell to its intended value. The checks below passed.

| Check | Observed result |
| --- | --- |
| Rows excluding headers | 120 QA, 120 References, 120 Training |
| QA and Training schema | questions, answers, labels in that order, three fields per row |
| References schema | question_id, question, chapter, pdf_page, source_summary in that order, five fields per row |
| Reference IDs | Consecutive integers from 1 through 120 |
| Question text and order | 120 exact three-way matches |
| Labels | Timing in every labeled row |
| Missing or whitespace-only cells | 0 across the three files |
| Embedded line breaks or outer whitespace | 0 fields |
| Unique training questions and answers | 120 questions and 120 answers |
| Duplicate questions and answers | 0 of each, including after case and punctuation normalization |
| QA citations | 120 terminal references, one per answer, all with pages |
| Citations removed | 120 |
| Residual training references | 0 chapter, page or bracketed citation patterns detected |
| Answer preservation | 120 exact body matches, including numerical values |
| Training answer length | All 120 within 30–80 words |
| Alternate narrator names | 0 detected in the CSVs |
| Source locations | 120 chapter and page matches covering {len(used)} distinct PDF pages in the cited spans |

### Page verification

The PDF was extracted page by page. Chapter openings were identified by their Roman headings. Python checked the heading at each start, every cited page against its chapter boundaries, and the printed footer against the one-based PDF position, counting the cover as page 1. Every cited page matched. The answer uses print pagination and the reference field records PDF position. Ranges include both endpoints. Each row also had a passage keyword or phrase checked in its cited span. These location checks establish where to look. Assessing what the passage supports requires reading it.

### Similarity screening

Python compared all 7,140 pairs of questions and all 7,140 pairs of uncited answers using the Jaccard overlap of word sets, the number of shared terms divided by the number of distinct terms across both texts. The largest question overlap was {sq[0][0]:.3f} (IDs {sq[0][1]} and {sq[0][2]}). The largest answer overlap was {sa[0][0]:.3f} (IDs {sa[0][1]} and {sa[0][2]}). Word overlap can miss paraphrases, so the editorial review also examined decisions within recurring episodes.

## Qualitative assessment by AI

The review considered source support, timing relevance, question and answer agreement, standalone readability, terminology, grammar, numerical context and overlap. No unresolved substantive duplication or unsupported modern indicator was identified. This is an editorial judgment without an independent human rating.

- IDs 43 and 44 ask for a definition and a reason direction can remain uncertain. IDs 4 and 81 distinguish the approach of cotton delivery from the particular timing of a Saturday purchase.
- The revised Chesapeake example records that Williamson had already covered the short (ID 94). The Hot Springs account identifies the absence of the customary rally as the new evidence (ID 103).
- A second question about arranged quotations was replaced with the delayed Utah Copper exit (ID 78). The wheat examples distinguish waiting for a boundary, acting before the explanation and obtaining a price after the crossing.
- Other traders’ methods remain attributed. Hearne’s stop distance and the four-point observation in the 1916 short positions are tied to their individual examples.
- Exact text equality after removing citations establishes preservation during preprocessing. The interpretation of a passage and the historical reliability of the narrative are separate questions.

## Training text statistics

Counts use only questions and answers in the reloaded Training CSV. The tokenizer folds case, normalizes curly apostrophes, counts internal apostrophes and hyphens within words, and keeps decimal and comma-separated numbers intact. Currency signs and other punctuation are excluded. Labels, headers, source notes and citations contribute no tokens. Vocabulary is the union of word forms in both fields.

| Field | Minimum–maximum words | Mean words | Total words |
| --- | --- | --- | --- |
| Questions | {stat(ql)} |
| Answers | {stat(al)} |

**{sum(ql+al):,} words** across 120 pairs, with **{len(vocab):,} unique forms**. Of those forms, {sum(v==1 for v in vocab.values()):,} occur only once. A model tokenizer may produce different counts.

## Question types

{dist('Primary form',types,tc)}

## Topics

{table(['Primary topic','IDs','Pairs'],topic_rows)}

## Chapter coverage

The opening page and row IDs allow the chapter counts to be reproduced against References. Each row cites one contiguous span within one chapter.

{table(['Chapter','Opening PDF page','Pairs','Question IDs'],chap_rows)}

## Difficulty

{dist('Assigned difficulty',diff,dc)}

Basic questions isolate one observation or action. Intermediate questions connect a signal to its consequence. Advanced questions ask the reader to weigh conflicting evidence, interpret execution or distinguish stages in a complex operation. These are editorial ratings. Student difficulty has yet to be measured.

## Suitability and remaining limitations

The corpus supports a small supervised sequence-generation experiment and a traceable retrieval collection. A Transformer initialized from scratch has only {sum(ql+al):,} words here from which to learn both English and trading concepts. Repeated names, compact answers and related passages make memorization likely. Sparse vocabulary limits exposure to unfamiliar phrasing. A single class supplies no evidence for distinguishing the professor’s six labels. No training, retrieval evaluation or performance measurement took place.

For future evaluation, group related episodes before splitting. For example, keep the Anaconda questions together so that closely related evidence cannot cross the training and test boundary. Reserve independently written questions for testing. Evaluate the decision, reasoning, numerical accuracy and attribution separately. For RAG, also inspect whether the retrieved passage supports the response.

For expansion, collect genuine student questions, vary the conditions that would change a decision, and add independently checked paraphrases with passage citations. Keep variants with their source group and deduplicate before evaluating. Broader language coverage would require additional material under an explicitly expanded source policy.

## Row-level coding key

Join by reference ID. Topic follows the ID intervals above. This key keeps research metadata outside the model input.

{index}
"""
file('Validation_Report.md').write_text(report,encoding='utf-8')
for i in examples:print(Q[i-1])

sample='\n\n'.join(f"**{Q[i-1][0]}** (ID {i})\n\n{Q[i-1][1]}" for i in examples)
script="""What I learned from Jesse Livermore is that deciding which way a market might move is only part of a trade. The harder question is what needs to happen before acting makes sense.

The wheat example helped me understand that distinction. Wheat had been trading between a dollar ten and a dollar twenty. Someone wanted to know why Livermore would wait to buy above a dollar twenty when wheat was available at a dollar fourteen. The higher price gave him information. Buyers had finally overcome the selling that had stopped earlier advances.

Anaconda shows the other side of that reasoning. Livermore expected the stock to keep climbing after it crossed three hundred. When the advance faltered, the missing follow-through became a reason to sell. I learned to ask what a trade should look like if the original judgment is right.

That question shaped this dataset. It contains 120 pairs drawn from all 24 chapters of Edwin Lefèvre’s book. The questions cover entry, adding to a position, waiting, and exiting. Some ask for a concept, others reconstruct an episode, and twenty ask how the reasoning might apply in an imagined situation.

The project uses Livermore consistently for the trader in Lefèvre’s fictionalized account. AI assisted with drafting, source review and preparation of the files. Python checked that every question lines up with its reference and that removing citations preserves every answer.

The cited version lets a reader trace a chatbot response back to the book. The shorter version supplies training targets. With only 120 pairs, a model could memorize the examples. A useful next test would be whether it can explain a timing decision in a genuinely unfamiliar question."""
notes=f"""# Jesse Livermore and the timing of a trade

Presentation preparation for a graduate NLP project based on Edwin Lefèvre’s 2008 edition. The first-person passages are suggested speaking notes.

## 1. What I learned

I learned to separate a view about direction from a decision to act. In the coffee account, Livermore expected reduced imports to draw down supplies. The first contracts expired while the expected rise was still ahead. That example made the time available for a judgment to prove itself as important to me as the judgment itself. (Chapter XV, pp. 213–214)

## 2. Main principles

- **Choose a direction.** Business conditions help frame the trade. The line of least resistance describes which way prices currently move more easily. (Chapter VIII, pp. 101–102 and Chapter X, p. 136)
- **Decide what should happen next.** A purchase made in expectation of a rapid advance becomes questionable when that advance fails. (Chapter IX, p. 118)
- **Observe the response to orders.** A large purchase that fills surprisingly easily can reveal more available stock than the buyer expected. (Chapter VII, pp. 94–95)
- **Allow time for a sustained movement.** An ordinary setback can leave the main trend intact. Trying to sell and buy back on every dip can lose a valuable position. (Chapter V, pp. 71, 75–77)
- **Consider who can take the other side.** Large positions often need an exceptional flow of opposing orders to close efficiently. (Chapter XIV, pp. 205–206)

## 3. When to enter, add, hold and exit

| Decision | Evidence in the account | Example reference ID |
| --- | --- | --- |
| Wait | Neither side can move the market beyond its usual range. | 44 |
| Enter | Buyers overcome selling that repeatedly stopped earlier advances. | 58 |
| Add | The first trade shows a profit and further action supports the original view. | 79, 84 |
| Hold | A temporary rally leaves the reasons for a short intact. | 102 |
| Reduce | New buyers can absorb part of a large holding. | 19 |
| Close | Expected continuation fails or the broader trend turns. | 16, 66 |
| Reverse | Fresh evidence supports the opposite direction. Covering alone can also be sufficient. | 14, 104 |

These decisions depend on context. For example, a quick advance mattered to the Anaconda purchase. A long-term holding based on general conditions could tolerate an ordinary reaction.

## 4. Historical examples as portrayed by Lefèvre

| Episode | Evidence available at the time | Decision and lesson |
| --- | --- | --- |
| Wheat, X, p. 141 | Repeated selling had contained prices near $1.20. | Livermore bought after the crossing. The explanation for the demand came later. |
| Bethlehem Steel, XIV, pp. 199–201 | After weeks of waiting, the approach to par looked unusually convincing. | Purchases began just below 100. The watched level guided judgment flexibly. |
| May 9, 1901, III, pp. 45–46 | The ticker was far behind actual exchange prices. | Sale and repurchase orders arrived too late despite a correct broad forecast. |
| July cotton, XI, pp. 155–158 | Shorts had limited time. Later, publicity brought a rush of buying. | The reason to accumulate and the opportunity to liquidate arose at different times. |
| Tropical Trading, XVIII, pp. 258–263 | One rally appeared engineered. In a later operation genuine buying absorbed sales. | Livermore held through the first rally but covered and went long in the later episode. |

## 5. Dataset design

The professor’s Timing category asks when the trader should act. A plan allocated 120 rows across ten topics before drafting. Each item connects an observable condition to a decision and a reason. Personal circumstances or psychology appear only when they change that decision. The reference file provides the evidence for every row. The validation report maps IDs to topics, question forms and difficulty.

All 24 chapters contributed. The design favors relevant passages, so chapter counts vary. The 30 basic, 56 intermediate and 34 advanced questions move from individual signals to competing explanations and execution constraints.

## 6. Why vary the questions?

The 25 conceptual questions define ideas. The 25 explanatory questions ask why a particular observation matters. The 20 historical cases preserve the order in which information became available. The 20 hypothetical applications test transfer to an imagined situation. The 15 comparisons distinguish nearby decisions, such as covering and going long. The 15 mistake questions ask what evidence a trader missed or acted on too soon.

## 7. Names and terminology

Jesse Livermore is the project’s consistent name for the trader portrayed in the fictionalized narrative. Treat anecdotes as Lefèvre’s account. Other traders, including Partridge and Deacon White, keep their own names. Consistent naming helps retrieval connect questions about the same subject and reduces unnecessary vocabulary variation.

A **reaction** is a setback within an advance. A **rally** is a recovery. **Covering** buys back a short position. **Going long** establishes exposure to a rise. Keeping those last two actions distinct prevents a chatbot from turning every exit into an opposite entry.

## 8. Citation verification

The uploaded edition was extracted by PDF page and reviewed for timing evidence across all 24 chapters. Roman chapter openings and printed page footers were checked against one-based PDF positions. The numbers coincide for every cited span. Each QA answer ends with a citation. The parallel reference row summarizes what the passage establishes. For an imagined trade, the cited passage supports the reasoning and the reference summary flags the application.

For a classroom demonstration, open reference ID 58 and turn to PDF page 141. Locate the discussion of buying at $1.14 versus waiting for $1.20. Compare what was known before the purchase with the later explanation. This is a reproducible check a reader can perform.

## 9. Preparing for Transformer training and retrieval

The cited QA answers are self-contained passages suitable for retrieval. A system could index each question with its answer, retain the row ID as metadata and use the reference file to locate the source. Historical names, commodities and decision terms help identify the relevant episode.

Python created Training directly from QA by stripping the final citation from each answer. All 120 answer bodies match exactly. Questions can serve as inputs and citation-free answers as generation targets. The shared Timing label supports filtering. Store row IDs separately if shuffling so that citations remain recoverable.

## 10. Limitations

The training text contains {sum(ql+al):,} words and {len(vocab):,} distinct word forms under the report’s counting method. A small Transformer could memorize familiar episodes and struggle with new wording. One book limits vocabulary and perspective. Narrative examples offer no estimate of profitability. Difficulty ratings are judgments, and independent human source review remains useful.

A future evaluation could hold out entire episodes and collect unseen questions from students. Source-checked variants could broaden the training language while staying grouped with their original episode. Model performance remains unmeasured.

## 11. Five representative pairs

The following answers reproduce the cited QA fields. The training target in each case is the complete paragraph up to the final citation.

{sample}

## 12. Bibliography and AI assistance

{book}

The uploaded copy is the sole factual source. The title and publication details appear on PDF pages 3–4.

OpenAI Codex assisted with extracting and reviewing the text, planning coverage, drafting and revising questions and answers, assigning difficulty, mapping passages, writing and running Python validation, and preparing these notes and the script. The project brief supplied the category, counts, naming convention and file requirements. Qualitative review was AI-assisted. Independent student review and model evaluation are outside the work recorded here.

## 13. Suggested content for one slide

**When does Livermore act?**

- **Enter on evidence.** Wheat cleared a ceiling near $1.20.
- **Add selectively.** Look for favorable movement after the first trade.
- **Exit when expectations fail.** Anaconda stalled after crossing 300.
- **Dataset design.** 120 questions across 24 chapters, including 20 hypothetical applications.
- **Two uses.** Cited passages for retrieval and matching citation-free training targets.

*Slide footer — Lefèvre (2008), pp. 99, 118, 141. Small experimental corpus. Generalization remains untested.*

## 14. Suggested two-minute script

{script}
"""
file('Presentation_Notes.md').write_text(notes,encoding='utf-8')
for n in ['Validation_Report','Presentation_Notes']:
 doc=file(n+'.md').read_text(encoding='utf-8')
 assert not re.search('livingston',doc,re.I)
 assert 'None' not in doc
assert len(re.findall('^## [0-9]+[.]',notes,re.M))==14
print('script words',len(script.split()))

