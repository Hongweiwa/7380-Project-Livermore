# Passage classification and retrieval audit

The two new Markdown files already had records in `livermore_knowledge`. The import changed payload fields only. All 5,310 point IDs, 1,536-dimensional vectors, original text blocks and original source objects matched the pre-import snapshot. A second import wrote zero changes.

The [Adaptability map](Jesse_Livermore_Adaptability_QA.md) and [Timing map](Jesse_Livermore_Timing_QA.md) link each classification to the original Markdown lines. IDs are local to the source file. The other four knowledge documents were already indexed and kept their existing labels.

## Coverage

| Primary category | Adaptability file | Timing file | Classified | Review | Linked duplicates | Collection before | Collection after |
|---|---:|---:|---:|---:|---:|---:|---:|
| Personal Life | 133 | 54 | 187 | 2 | 62 | 77 | 264 |
| Strategy Development | 252 | 300 | 552 | 6 | 129 | 103 | 655 |
| Timing | 95 | 369 | 464 | 3 | 114 | 1114 | 559 |
| Risk Management | 102 | 82 | 184 | 2 | 47 | 1531 | 1715 |
| Adaptability | 353 | 56 | 409 | 3 | 59 | 1218 | 527 |
| Psychology | 165 | 158 | 323 | 11 | 109 | 1267 | 1590 |
| Total | 1100 | 1019 | 2119 | 27 | 520 | 5310 | 5310 |

Collection counts include preserved support material. The two files contain 152 front matter, index and section blocks. Those records retain their original document category and are excluded from search. The earlier collection records were left intact.

## Method and limitations

The project chat model classified the meaning of each existing question and explanation without filenames, section titles or theme tags as classification cues. Multiple passes compared the main teaching point. Conflicting assignments were reconciled using the dominant topic and targeted review. A career episode can illustrate a trading rule, and executing a rule can differ from adapting it to new conditions. The review list identifies close calls. These labels have not been independently graded by a human panel.

Of the 2,119 passages, 1,397 changed primary category and 722 retained it. 416 have one secondary category. Manual filters use only the exact primary category. Secondary labels are descriptive. The original file category remains in `document_category` to keep point identities stable.

Duplicate screening compared normalized evidence, heading and body similarity, and stored vector neighbors. Candidate paraphrases were checked for matching facts and context. The maps link 124 normalized answer matches and 396 near matches to a representative. Search returns the highest-ranked matching member per group so different topic filters can still find the appropriate original citation. No duplicate record was deleted. Similarity screening can miss paraphrases or group passages that differ in emphasis.

References were checked against the supplied Markdown, including exact source lines, links and any chapter or page information present. The cited books and external websites were not independently checked. The source files themselves flag conflicting historical accounts and passages requiring verification. Missing page numbers remain missing.

## Passages for review

Each link opens the original passage. A blank secondary field means no additional category was assigned.

| File and ID | Primary | Secondary | Original heading |
|---|---|---|---|
| [Adaptability Q121](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L933) | Personal Life | Risk Management | What happened when Livermore sold short too early in the 1906–1907 bear market? |
| [Adaptability Q131](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L1003) | Psychology | Adaptability | How did Livermore summarise what success required in Chapter VIII? |
| [Adaptability Q135](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L1033) | Psychology | Strategy Development | How did Livermore react to a brokerage office full of bullish talk during a rally? |
| [Adaptability Q221](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L1645) | Personal Life | Risk Management | Why was the 1915 comeback described as the most critical period of Livermore's career? |
| [Adaptability Q256](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L1892) | Adaptability | Psychology | Whose recipe for success did Livermore cite about sticking to facts? |
| [Adaptability Q270](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L1994) | Adaptability | Psychology | What lets a trader act instantly when the unexpected happens? |
| [Adaptability Q302](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L2224) | Strategy Development | Adaptability | What did Livermore say about the rewards of manipulation in his day compared with Keene's? |
| [Adaptability Q304](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L2238) | Strategy Development | Adaptability | What did floor traders want, according to Livermore? |
| [Adaptability Q358](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L2628) | Psychology | Strategy Development | What did Livermore say a trader must ignore when the market reaches an extreme? |
| [Adaptability Q459](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L3345) | Strategy Development | Timing | Why can a corporate insider tell you when to buy but not when to sell? |
| [Adaptability Q566](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L4114) | Psychology | Timing | What two essentials of success did Livermore name to Wyckoff? |
| [Adaptability Q670](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L4868) | Strategy Development | Adaptability | A trader has been long for a year and made good money, but the leading stocks have stopped making new highs and fail to recover after drops. How would Livermore's rules apply? |
| [Adaptability Q1025](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L7401) | Strategy Development |  | A trader asks: "Is Livermore's advice investment advice for me?" How should the chatbot answer? |
| [Adaptability Q1064](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L7676) | Risk Management | Timing | Glossary: what is a "kindly fate"? |
| [Adaptability Q1097](../../additional_knowledge/Jesse_Livermore_Adaptability_QA.md#L7907) | Timing | Psychology | Glossary: what is a "stale" stock? |
| [Timing Q153](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L1156) | Psychology | Strategy Development | Could anyone beat the market as a whole at all times, according to Livermore? |
| [Timing Q182](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L1365) | Psychology | Timing | How did Livermore wait out the years of lost opportunity after Williamson & Brown? |
| [Timing Q307](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L2266) | Psychology | Strategy Development | What must a trader ignore when the market reaches an extreme? |
| [Timing Q328](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L2415) | Timing | Psychology | What should a trader do when a danger signal appears? |
| [Timing Q344](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L2527) | Timing | Psychology | How did the man from the mountains act once his records showed a change? |
| [Timing Q352](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L2583) | Psychology | Strategy Development | Why are most traders on the wrong side when a big trend starts? |
| [Timing Q441](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L3216) | Adaptability | Timing | How did Livermore get back into wheat after his premature exit? |
| [Timing Q452](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L3293) | Strategy Development | Personal Life | How did a broken rule turn out on one of Livermore's wheat orders? |
| [Timing Q621](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L4496) | Psychology | Timing | How did Livermore use distance from the market to protect his timing? |
| [Timing Q628](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L4545) | Psychology | Strategy Development | How did Livermore's view of Keene match his own 1940 rule? |
| [Timing Q648](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L4685) | Psychology | Timing | How do Livermore's two descriptions of overnight thinking before a turn compare? |
| [Timing Q931](../../additional_knowledge/Jesse_Livermore_Timing_QA.md#L6696) | Risk Management | Personal Life | You have recovered from losses and the market is strongly favourable. How did Livermore use such a market in 1916? |

## Live checks

Each question was run through the chatbot in automatic and manually filtered modes. Counts show how many of the five retrieved passages came from the two files with the intended primary category. Automatic mode can also include other relevant categories. Answer checks compare inline references with the retrieved sources and the cited evidence sentence indices. They do not establish independent historical accuracy.

| Topic | Retrieval test | Automatic | Manual | Validated answers |
|---|---|---:|---:|---|
| Personal Life | How did Jesse Livermore repay his creditors after his comeback? | 4 | 5 | 2/2 |
| Personal Life | Why was the 1915 comeback such a critical point in Livermore's career? | 4 | 5 | 2/2 |
| Strategy Development | What role did pivotal points play in Livermore's trading system? | 3 | 5 | 2/2 |
| Strategy Development | How did the Livermore Market Key use related stocks to identify a trend? | 5 | 5 | 2/2 |
| Timing | Why did Livermore wait for Bethlehem Steel to approach 100 before buying? | 3 | 5 | 2/2 |
| Timing | When did Livermore consider it safe to add to a winning position? | 3 | 5 | 2/2 |
| Risk Management | How did Livermore limit risk by testing a position with a small purchase? | 1 | 0 | 2/2 |
| Risk Management | Why did Livermore consider averaging down a threat to trading capital? | 3 | 5 | 2/2 |
| Adaptability | How did Livermore adapt after moving from bucket shops to the New York exchange? | 3 | 4 | 2/2 |
| Adaptability | How did Livermore adjust his approach after government intervention in coffee? | 3 | 5 | 2/2 |
| Psychology | How did Livermore describe the reversal of fear and hope in speculators? | 1 | 1 | 2/2 |
| Psychology | Why did Livermore regard the impulse to trade constantly as a weakness? | 3 | 3 | 2/2 |

All 24 final checks returned cited answers. Two questions initially failed numeric citation validation. The chatbot now allows one revision of a rejected draft using its cited sentences, then applies the citation checks again. Both questions passed in both modes on retest. Model responses can vary.

The newly classified files appeared in 23 of 24 top-five results. The manual small-purchase test returned five earlier Risk Management passages. Both modes retrieved newly classified material in every category across the two questions. Two additional live Streamlit checks displayed references to the new files, using automatic routing for the Market Key and manual Risk Management selection for profit withdrawals.

The collection uses cosine similarity with `text-embedding-3-small`. No document embeddings were generated. Live questions can use the existing query embedding cache and incur API charges. The original Markdown files, trading engines and Streamlit implementation were unchanged.

## Repeating the import

Run these commands from the project root in the application environment. The live test uses OpenAI and the configured collection.

```sh
python -m rag_pipeline.ingest upsert --preserve-existing additional_knowledge/Jesse_Livermore_Adaptability_QA.md additional_knowledge/Jesse_Livermore_Timing_QA.md
python -m unittest rag_pipeline.test_passage_categories.IncrementalLabels
LIVE_LIVERMORE=1 python -m unittest rag_pipeline.test_passage_categories.LiveRetrieval
```

For an edited or new numbered passage, review its labels and update its map row and SHA-256 before importing. The hash covers the exact stripped Markdown block returned by the ingestion parser. Recheck equivalent links after edits. A missing or stale classification stops import. The preservation flag aborts an operation that would retire points.
