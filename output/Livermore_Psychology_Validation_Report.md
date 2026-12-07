# Psychology dataset validation

The release contains **120 distinct pairs**, each with one traceable passage in the cited version. The training version has the same questions, order and substantive answers. References use one-based row IDs. No unresolved file errors or known unsupported items remained after review. Historical interpretation and similarity judgments remain open to independent review.

## Source and scope

Lefèvre, E. (2008). *Reminiscences of a stock operator*. Wiley Investment Classics. John Wiley & Sons, Inc., Hoboken, NJ. Originally published in 1923 by George H. Doran and Company. Paperback ISBN 978-0-471-77088-6. Edition details appear on PDF pages 3–4.

The supplied 348-page PDF was the sole source of book claims. The five earlier categories served only as comparison material. Livermore is the project's standard name for the trader portrayed by Lefèvre. Treat events as literary testimony. A claim about someone else's feelings may be the narrator's interpretation. Stories told to the narrator retain that attribution.

## Coverage plan and construction

The preliminary plan followed a reading across Chapters I–XXIV. It allocated ten blocks before drafting, using the requested counts below. Each candidate needed a mental influence, a decision or difficulty it helps explain, and a passage specific enough to check. The plan paired successes with counterexamples, such as patient observation of Bethlehem Steel and neglect of a losing cotton trade. Final page choices followed the evidence. Topic, question form, difficulty and evidence basis are separate annotations recorded here by ID to preserve the CSV schemas.

The label turns on the question being answered. For example, the Bethlehem items ask about temptation, imagined earnings and the explanation for an exception. The exact purchase signal belongs in Timing. The effects of scarce capital belong in Risk Management. No new indicators, diagnoses or general promises of profit were introduced.

## Python file checks

| File | Exact header | Data rows |
| --- | --- | ---: |
| QA | questions,answers,labels | 120 |
| References | question_id,question,chapter,pdf_page,source_summary | 120 |
| Training | questions,answers,labels | 120 |

Python wrote comma-delimited UTF-8 without a byte order mark, with conventional CSV quoting and CRLF endings. Strict reloads verified the headers, record widths, complete cells, trimmed text, absence of embedded newlines and agreement with the prepared records. Both labeled files contain only Psychology. All question strings match in order, including punctuation. IDs run from 1 through 120. Checks found zero missing cells across the three files, zero repeated questions, zero repeated answers and zero disallowed narrator name variants. Exact and case-folded word-sequence uniqueness were checked.

## Citation and page checks

The PDF transcription was compared with a fresh extraction. Roman chapter headings established boundaries. For each record Python checked a literal passage fragment inside the cited range, the chapter of every page and its printed footer against the one-based PDF position. Printed and PDF numbers agree on all cited pages. The reference field gives the page or inclusive range. All 68 single-page and 52 range citations use verified numbers, covering 152 distinct pages. No chapter-only fallback was needed.

The citation parser checked the chapter, singular or plural page marker and exact span against the reference row. Passage matching checks location. The separate reading of the passages assessed meaning, attribution and uncertainty. For an imagined situation, the page identifies the supporting idea. It does not attest that the invented situation occurred.

## Training preprocessing and equality

Python reopened QA and removed exactly one final parenthesized chapter and page citation with its preceding space from each answer. It removed 120 citations and found zero remaining chapter or page references in Training. Every remaining answer matched the corresponding original body character for character, including qualifications, names and numbers. QA and References stayed byte-identical during training export. No lowercasing, stemming, vocabulary filtering or model tokenization changed the files.

## Training text statistics

| Field | Minimum–maximum words | Mean words | Total words |
| --- | ---: | ---: | ---: |
| Questions | 9–28 | 16.18 | 1,942 |
| Answers | 37–57 | 46.23 | 5,548 |

The 120 rows contain 120 unique questions and 120 unique answers. Together they contain **7,490 words** and **1,858 distinct word forms**, including 959 that occur once. All answers fall within 30–80 words. Counts use question and answer text only. The counter folds case, normalizes curly apostrophes, retains internal apostrophes and hyphens, and counts numbers with internal decimal or grouping punctuation as single units. Labels, headers and citations are excluded. This descriptive vocabulary differs from a fitted model vocabulary.

## Topic allocation

| Primary topic | Rows | IDs |
| --- | --- | --- |
| Fear, greed, hope and emotional reactions | 15 | 1–15 |
| Patience and self-control | 15 | 16–30 |
| Trading discipline and consistency | 12 | 31–42 |
| Independent judgment and external influences | 12 | 43–54 |
| Overconfidence, ego and stubbornness | 10 | 55–64 |
| Psychological responses to profits and losses | 12 | 65–76 |
| Crowd psychology and market behavior | 12 | 77–88 |
| Impulsive trading and the desire for action | 10 | 89–98 |
| Historical examples of psychological mistakes | 12 | 99–110 |
| Personal growth and psychological lessons | 10 | 111–120 |

## Question types

| Classification | Count | Reference IDs |
| --- | --- | --- |
| Conceptual | 25 | 1, 2, 3, 4, 16, 17, 18, 31, 32, 33, 43, 44, 45, 55, 56, 65, 66, 67, 77, 78, 89, 90, 111, 112, 113 |
| Explanatory | 25 | 5, 6, 7, 8, 19, 20, 21, 22, 34, 35, 36, 46, 47, 48, 57, 58, 68, 69, 79, 80, 81, 91, 92, 99, 114 |
| Historical case study | 20 | 9, 10, 23, 24, 25, 37, 38, 49, 50, 59, 70, 71, 82, 83, 93, 100, 101, 102, 103, 104 |
| Hypothetical scenario | 20 | 11, 12, 13, 26, 27, 28, 39, 40, 51, 52, 60, 61, 72, 73, 84, 85, 94, 95, 105, 115 |
| Comparative | 15 | 14, 15, 29, 30, 41, 53, 54, 62, 74, 75, 86, 87, 96, 106, 116 |
| Mistake and lesson | 15 | 42, 63, 64, 76, 88, 97, 98, 107, 108, 109, 110, 117, 118, 119, 120 |

## Difficulty

| Classification | Count | Reference IDs |
| --- | --- | --- |
| Basic | 37 | 1, 2, 5, 9, 11, 16, 19, 24, 26, 31, 34, 38, 39, 43, 46, 50, 51, 55, 57, 60, 65, 68, 70, 72, 77, 79, 83, 84, 88, 89, 91, 93, 94, 101, 104, 111, 117 |
| Intermediate | 44 | 3, 6, 8, 10, 12, 14, 17, 20, 22, 23, 27, 29, 32, 35, 37, 40, 42, 44, 47, 49, 53, 59, 62, 63, 66, 71, 74, 76, 80, 82, 86, 90, 96, 97, 100, 103, 105, 107, 109, 112, 114, 116, 118, 119 |
| Advanced | 39 | 4, 7, 13, 15, 18, 21, 25, 28, 30, 33, 36, 41, 45, 48, 52, 54, 56, 58, 61, 64, 67, 69, 73, 75, 78, 81, 85, 87, 92, 95, 98, 99, 102, 106, 108, 110, 113, 115, 120 |

Basic items ask for one accessible distinction. Intermediate items connect an influence to a choice or consequence. Advanced items often require weighing competing explanations, uncertainty or a distinction between observation and inference. These are design judgments. No learner testing has calibrated them.

## Evidence classifications

| Classification | Count | Reference IDs |
| --- | --- | --- |
| Explicit psychological principle | 16 | 1, 5, 16, 33, 36, 44, 55, 65, 77, 78, 79, 89, 111, 112, 117, 120 |
| Historical example with a directly reported feeling | 21 | 8, 9, 21, 23, 24, 38, 47, 50, 63, 68, 70, 71, 74, 91, 93, 96, 99, 100, 103, 104, 114 |
| Historical example | 7 | 10, 25, 37, 82, 83, 101, 102 |
| Supported interpretation beyond the explicit account | 56 | 2, 3, 4, 6, 7, 14, 15, 17, 18, 19, 20, 22, 29, 30, 31, 32, 34, 35, 41, 42, 43, 45, 46, 48, 49, 53, 54, 56, 57, 58, 59, 62, 64, 66, 67, 69, 75, 76, 80, 81, 86, 87, 88, 90, 92, 97, 98, 106, 107, 108, 109, 110, 113, 116, 118, 119 |
| Hypothetical application | 20 | 11, 12, 13, 26, 27, 28, 39, 40, 51, 52, 60, 61, 72, 73, 84, 85, 94, 95, 105, 115 |

These tags describe the main basis for the answer. A narrated case may contain interpretation, and an explicit principle may have an illustration. Read the full source summary for qualifications. The historical question count describes the prompt form, so it differs from the evidence counts.

## Chapter coverage

| Chapter | Rows | Reference IDs |
| --- | --- | --- |
| I | 3 | 8, 34, 116 |
| II | 3 | 89, 91, 93 |
| III | 5 | 17, 41, 57, 105, 106 |
| IV | 3 | 59, 94, 117 |
| V | 11 | 16, 19, 20, 23, 27, 31, 44, 53, 107, 111, 118 |
| VI | 4 | 50, 54, 95, 96 |
| VII | 3 | 36, 42, 49 |
| VIII | 7 | 7, 13, 22, 39, 43, 63, 68 |
| IX | 7 | 10, 26, 28, 29, 30, 67, 72 |
| X | 12 | 1, 5, 9, 11, 12, 15, 32, 37, 56, 60, 65, 115 |
| XI | 3 | 75, 77, 82 |
| XII | 7 | 45, 47, 52, 92, 98, 100, 108 |
| XIII | 5 | 48, 66, 70, 99, 112 |
| XIV | 10 | 21, 24, 35, 38, 69, 71, 73, 97, 114, 119 |
| XV | 2 | 14, 76 |
| XVI | 6 | 2, 6, 46, 101, 102, 109 |
| XVII | 5 | 25, 33, 74, 103, 113 |
| XVIII | 3 | 18, 58, 90 |
| XIX | 4 | 4, 62, 78, 83 |
| XX | 1 | 40 |
| XXI | 6 | 55, 79, 80, 85, 86, 110 |
| XXII | 4 | 64, 84, 88, 104 |
| XXIII | 2 | 3, 81 |
| XXIV | 4 | 51, 61, 87, 120 |

All 24 chapters contribute. Greater weight goes to passages that explain motives or identify failures of self-control. Chapter counts refer to cited rows, with one chapter per row.

## Within-category duplication

Python compared all 7,140 different row pairs. Maximum word-set Jaccard overlap was 0.316 for questions (IDs 48 and 103) and 0.222 for answers (IDs 29 and 90). A second screen used cosine similarity for questions alone and again for question plus citation-free answer. It flagged 1 pair at or above 0.30 in either view. IDs 55 and 59 share pride vocabulary. One examines treating a move as an insult. The other evaluates a specific attribution about a manager who misjudged customers. Both were retained.

## Cross-dataset checks

All five earlier sets were available, including QA, Training and References. Checks covered schemas, UTF-8 reading, line endings, row alignment, naming conventions and citation style. SHA-256 comparisons verified that all 31 previously inventoried output files were unchanged. No comparison was skipped for missing files.

For the similarity screen, each view used a common vocabulary across the 720 records in memory. Terms were lowercased, common and project-wide words removed, short tokens discarded and a final s stripped. Log term frequency and smoothed inverse document frequency weighted the vectors. A pair counted once if either cosine reached 0.30. This threshold prioritizes review and has no statistical interpretation. It can miss paraphrases and flag shared names. The review also considered recurring passages and lower-scoring examples. No combined dataset or split was saved.

| Earlier category | Comparisons | Exact duplicate questions | Candidates | Psychology / earlier IDs |
| --- | --- | --- | --- | --- |
| PersonalLife | 14400 | 0 | 3 | 58 / 57, 88 / 117, 103 / 101 |
| Timing | 14400 | 0 | 7 | 24 / 61, 49 / 71, 50 / 107, 62 / 34, 88 / 119, 96 / 113, 100 / 116 |
| RiskManagement | 14400 | 0 | 2 | 88 / 115, 104 / 120 |
| StrategyDevelopment | 14400 | 0 | 1 | 49 / 94 |
| Adaptability | 14400 | 0 | 6 | 23 / 28, 88 / 102, 101 / 47, 102 / 46, 102 / 99, 110 / 119 |

Across 72,000 comparisons there were **19 potential overlaps**, zero exact or normalized duplicate questions or answers, and zero pairs judged interchangeable after revision. Shared material remains a meaningful leakage risk. The candidate count is a screening result. The judgment about interchangeability is editorial.

| Psychology ID | Earlier category | Earlier ID | Higher cosine | Earlier question |
| --- | --- | --- | --- | --- |
| 23 | Adaptability | 28 | 0.377 | Can an anticipated large swing justify leaving an existing position unchanged? |
| 24 | Timing | 61 | 0.304 | Did Livermore wait for Bethlehem Steel to print exactly 100 before buying? |
| 49 | StrategyDevelopment | 94 | 0.405 | How did Deacon White distinguish evidence of demand for Sugar from evidence about the buyer’s identity? |
| 49 | Timing | 71 | 0.430 | How did Deacon White decide when to act on bullish information about Sugar? |
| 50 | Timing | 107 | 0.300 | How did a warning from Harding and the subsequent action of Union Pacific point to opposite trades? |
| 58 | PersonalLife | 57 | 0.326 | What lapse in observation did Livermore acknowledge after the rise in Tropical Trading? |
| 62 | Timing | 34 | 0.317 | Why might current earnings be a poor guide to how long a stock can keep rising? |
| 88 | Adaptability | 102 | 0.325 | How did Livermore adapt the second Consolidated Stove assignment to the disappearance of speculative enthusiasm? |
| 88 | PersonalLife | 117 | 0.408 | Why did the public response to Consolidated Stove surprise Livermore? |
| 88 | RiskManagement | 115 | 0.302 | Which risk errors in the original Consolidated Stove promotion made its subsequent financing position fragile? |
| 88 | Timing | 119 | 0.320 | What opportunity did the Consolidated Stove organizers miss when subscriptions exceeded the offering? |
| 96 | Timing | 113 | 0.316 | Why does the Union Pacific earthquake episode offer little guidance on when to anticipate a disaster? |
| 100 | Timing | 116 | 0.371 | Which profitable position did Livermore close too early while defending a losing cotton trade? |
| 101 | Adaptability | 47 | 0.379 | How did the traders in Livermore’s Walker and Hood story react when a renewed tip failed almost immediately? |
| 102 | Adaptability | 46 | 0.320 | How did learning about the effort to encourage purchases of Borneo Tin change Livermore’s response to its rise? |
| 102 | Adaptability | 99 | 0.385 | How did Livermore respond when the promoters of Borneo Tin interrupted their own advance? |
| 103 | PersonalLife | 101 | 0.308 | How did an unfinished grain commitment interfere with Livermore’s plans after the 1907 stock success? |
| 104 | RiskManagement | 120 | 0.371 | What lesson does the dressmaker’s Consolidated Stove purchase offer about relying on a famous trader’s reputation? |
| 110 | Adaptability | 119 | 0.385 | What did Prentiss’s criticism of Livermore overlook about the need to change the Petroleum Products selling plan? |

The Sugar comparisons concern the informant’s changing confidence here and White’s evidence or order decisions elsewhere. Walker’s renewed confidence precedes the further failure examined in Adaptability. The dressmaker item asks about Livermore’s discomfort. The wheat and cotton item distinguishes nervousness about total commitments from the choice of position. The Stove questions separate the promoters’ excessive confidence in continuing demand from the financing and marketing decisions examined elsewhere. The Borneo item concerns the promoter’s mistaken assumptions about two people. Matches involving unrelated names or generic phrasing can be incidental.

## Qualitative review and revisions

The AI drafting and review process examined the question, standalone answer, source context and primary label together. Review considered grammar, financial terms, evidence strength, attribution, hypothetical language and whether the answer explains the behavior asked about. A direct statement of feeling was kept separate from a possible explanation of someone else's conduct. For example, ID 45 preserves uncertainty about Thomas’s sincerity. ID 104 leaves the dressmaker’s eventual financial outcome unknown.

Repeated exercises about waiting through a rally were replaced with a holiday example and an interruption in quotations. A generic question about trusting Harding was replaced by one about setting blame aside after the mistake. A question about accepting the Prentiss assignment now examines resistance to a price below par, including the practical concern over collateral. Revised records were regenerated in all three versions and checked again.

**Known unresolved quality issues — 0 identified.** This count records outstanding defects found in this review. It cannot establish completeness or eliminate interpretive error. No independent human review, inter-rater agreement, retrieval test or model evaluation is claimed.

## Recommendations for training and retrieval

- The set can support a small sequence-generation exercise and a cited retrieval collection. With just 7,490 words from one book, a randomly initialized Transformer could memorize names, openings and whole answers. Novel wording, unfamiliar vocabulary and multi-part questions are substantial challenges.
- Fit any tokenizer on the training partition only. Compare word coverage with a small character or subword approach on held-out language. Report rare and unseen forms. All labels are identical here, so this file alone cannot evaluate six-way classification.
- Before augmentation, assign groups by passage, episode and closely related principle across categories. Keep both versions, source rows, paraphrases and overlapping cases in one partition. Link multi-episode items to every relevant group or reserve them separately. Check group sizes and label balance before freezing the split.
- Add independently worded questions, alternative explanations grounded in the same pages and difficult comparisons between neighboring labels. Preserve provenance and qualifications, keep derivatives with their originals, and obtain instructor review. More paraphrases increase language variety without adding independent historical evidence.
- For generation, compare held-out responses against simple retrieval and memorization baselines. Assess factual support, response relevance and whether uncertainty survives. For RAG, retrieve cited QA passages with reference IDs and check page support separately from answer quality. Avoid indexing test prompts or their answer keys when measuring generalization. If testing lookup against a fixed collection, disclose exactly what the index contains.

## Suggested grouping for future splits

Start with the following episode and theme candidates. The cells give local row IDs, which restart in each category. Keyword matches over questions, answers and summaries are a starting list. A dash means the pattern found no match. Inspect passages for omitted links or false matches, especially different cotton operations, several Sugar stories and the two Union Pacific events. Broad themes warrant review before grouping. Do not automatically join every mention of patience.

| Episode | Psychology | Personal Life | Strategy | Timing | Risk | Adaptability |
| --- | --- | --- | --- | --- | --- | --- |
| Burlington and the notebook | 34, 116 | 4, 14, 22, 25, 27, 44 | — | 2, 5 | — | — |
| Fear, hope and premature relief | 1, 5, 7, 11, 70 | 76 | — | — | — | 30, 58 |
| Ability to wait | 16, 18, 21, 26, 29, 30, 118 | 85 | — | 90 | — | — |
| Harding and friendly advice | 50, 54 | 28, 62, 86 | 26, 59 | 6, 8, 107 | 53 | 105 |
| Deacon White and Sugar | 49 | — | 94 | 71 | — | — |
| Roberts and Hearne | 37 | — | — | 29 | 35, 111 | 114 |
| Worry, debt and recovery | 69, 71, 73, 114 | 38, 67, 68, 77, 78, 79, 80, 81, 82, 92 | 68 | — | 15, 27, 34, 102 | — |
| Coat and immediate need | 92, 98, 108 | 84 | — | 117 | 60 | — |
| Walker and Hood | 101 | 6, 34 | — | — | — | 47 |
| Family trusts | 119 | 83 | — | — | 22, 47, 86 | — |
| Advice and accountability | 3 | — | — | — | 19, 76 | — |
| Early Sugar and the Cosmopolitan | 8 | 32, 34, 58, 62 | — | 23 | 26, 51 | — |
| Exchange transition and May 9 | — | 43, 73, 74 | 24, 48, 108 | 12, 114 | 11, 52, 88, 106 | 32, 40, 112 |
| Partridge and holding through reactions | 19, 44 | 85 | 44 | 90 | — | 5 |
| Union Pacific, earthquake and Saratoga | 50, 54, 95, 96 | 86 | 26, 59 | 8, 24, 107, 113 | 53 | 54, 105 |
| Railways and early money strain | — | — | 15, 24, 48, 66, 67, 70 | 9, 12, 109 | 54 | 3, 10, 13, 14 |
| Anaconda and Palm Beach rally | 28, 29 | — | 50 | 21, 35, 39, 56, 57, 60, 66 | 55, 82 | 23, 31, 35 |
| Smelters and the European trip | — | 100 | 99 | — | — | 57 |
| Credit panic and recovery | 10 | 65, 119 | — | 24 | 27, 56 | 30, 37, 62, 63 |
| Stratton, corn and oats | 82 | 101 | 100 | 27 | 57, 81 | 96, 100 |
| July cotton and the newspaper | 75, 77 | 88 | 98, 111 | 4, 25, 52, 63, 81 | 39, 58, 83 | 61, 97, 104 |
| Thomas, cotton and wheat | 45, 47, 52, 100, 103 | 75, 88, 89, 90 | 88, 98, 112 | 103, 116 | 28, 29, 59, 80, 90, 109 | 19, 45, 58, 115, 118 |
| Williamson and lost opportunities | 48, 70, 99 | 91, 92, 93 | 95, 113 | 94 | 15, 61, 84, 112 | 116, 117 |
| Bethlehem and the restart | 21, 24, 38 | 105 | — | 61, 91 | 31, 62 | 89, 90 |
| 1916 leadership and peace reports | 35 | 71 | 46, 79, 83, 102 | 33, 37, 84 | 102, 118 | 1, 9, 52, 55 |
| Warfare announcement | — | — | 63, 101 | 49 | 64 | 58 |
| Coffee and wartime restrictions | 76 | 114 | 69, 74, 117 | 110, 112 | 3, 12, 21, 65, 105 | 59, 71, 77, 109 |
| Borneo Tin | 102, 109 | 94 | — | 15, 120 | 66, 113 | 21, 46, 92, 99 |
| Steel and Utah Copper | 113 | — | — | 76, 78, 83 | 46 | 65, 72 |
| Wheat and freight disruption | — | 54 | — | 10, 74 | 29 | 44 |
| Guiana Gold | — | — | 38 | 101 | 119 | 43 |
| Hot Springs cotton reversal | 103 | 107 | 35, 80 | 103 | 90, 109 | 19, 34, 118 |
| Tropical and Equatorial | 18, 58, 90 | 57 | 47, 62, 103 | 7, 82, 102, 104, 108 | 30, 45, 68, 93 | 20, 27, 75, 101 |
| Keene and Amalgamated | 62, 83 | — | 10 | 36 | 99 | 94 |
| Imperial Steel | 80, 86 | 56 | 37, 55, 96, 104, 106 | 13, 19 | 25, 47 | 33, 42, 74, 98, 103 |
| Petroleum Products | 55, 110 | 95, 118 | 73, 114 | 118 | 69, 77, 110 | 7, 95, 119 |
| Consolidated Stove, both assignments | 64, 84, 88, 104 | 96, 117 | 49, 82, 97, 105 | 22, 111, 119 | 70, 87, 115, 120 | 73, 93, 102, 106 |
| Public explanations and railway weakness | 81 | 97 | — | 42, 105, 106 | 117 | 25, 110 |
| Cotton range and attempted intervention | 9 | — | 101, 110 | 115 | 33 | 51 |
| Wheat range | — | — | 58 | 58, 65 | 32 | 91 |

### Chapter index for checking missed connections

Compare the corresponding reference pages within each chapter. For example, keep Psychology 21, 24 and 38 together around Bethlehem Steel, and 48, 70 and 99 together around Williamson. Separate episodes may share a chapter. A stricter evaluation could reserve whole chapters while keeping related stories across chapter boundaries together.

| Chapter | Psychology | Personal Life | Strategy | Timing | Risk | Adaptability |
| --- | --- | --- | --- | --- | --- | --- |
| I | 8, 34, 116 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 17, 18, 19, 20, 21, 22, 25, 26, 27, 29, 30, 31, 32, 33, 34, 44, 45, 46 | 16, 17, 19, 28, 36 | 2, 5, 23, 72 | 1, 26, 51, 71 | 60 |
| II | 89, 91, 93 | 23, 36, 37, 38, 39, 40, 41, 42, 58, 59 | 18, 22, 25 | 68, 75, 89, 93 | 8, 18, 42, 107 | 76, 78, 84, 86 |
| III | 17, 41, 57, 105, 106 | 11, 16, 24, 28, 43, 73 | 2, 21, 24, 27, 48, 108 | 12, 97, 114 | 11, 52, 85, 88, 91 | 15, 32, 40, 108, 112 |
| IV | 59, 94, 117 | 35, 60, 61, 74, 110 | 23, 33 | 77, 98 | 100, 106 | 80, 81 |
| V | 16, 19, 20, 23, 27, 31, 44, 53, 107, 111, 118 | 15, 47, 48, 49, 50, 72, 85, 98 | 5, 7, 12, 13, 20, 29, 31, 76, 109, 118 | 11, 16, 20, 26, 31, 90, 96 | 14, 94, 96, 108 | 2, 5, 28, 36 |
| VI | 50, 54, 95, 96 | 62, 86 | 26 | 8, 107, 113 | 53 | 54, 105 |
| VII | 36, 42, 49 | 87 | 32, 78, 94 | 3, 18, 64, 69, 71, 79, 86, 87, 88 | 6, 7, 9, 40, 72, 73 | 8, 29, 64, 67 |
| VIII | 7, 13, 22, 39, 43, 63, 68 | 63, 64, 99, 104 | 6, 9, 15, 40, 42, 44, 64, 66, 67, 70, 75, 85, 86, 93 | 1, 6, 9, 14, 92 | 13, 17, 41, 54, 75 | 3, 10, 13, 14, 48, 113 |
| IX | 10, 26, 28, 29, 30, 67, 72 | 65, 100, 111, 119 | 1, 50, 68, 99 | 21, 24, 35, 39, 56, 57, 60, 66 | 27, 55, 56, 82 | 6, 23, 30, 31, 35, 37, 39, 57, 62, 63, 68, 88, 107 |
| X | 1, 5, 9, 11, 12, 15, 32, 37, 56, 60, 65, 115 | 51, 112 | 4, 8, 11, 14, 52, 53, 54, 56, 57, 58, 59, 60, 63, 65, 77, 110, 116 | 17, 29, 38, 43, 44, 45, 46, 47, 48, 49, 51, 53, 54, 55, 58, 59, 62, 65, 67, 80, 85, 115 | 2, 4, 32, 33, 34, 35, 38, 74, 111 | 17, 24, 41, 51, 56, 91, 114 |
| XI | 75, 77, 82 | 101 | 3, 98, 100, 107, 111 | 4, 25, 27, 52, 63, 81, 109 | 39, 57, 58, 81, 83, 101 | 61, 96, 97, 100, 104 |
| XII | 45, 47, 52, 92, 98, 100, 108 | 52, 75, 84, 88, 89, 90 | 88, 112 | 116, 117 | 5, 28, 29, 36, 59, 60, 79, 80 | 45, 87, 115 |
| XIII | 48, 66, 70, 99, 112 | 66, 76, 91, 92, 93, 103, 113 | 95 | 94 | 15, 61, 84 | 116, 117 |
| XIV | 21, 24, 35, 38, 69, 71, 73, 97, 114, 119 | 67, 71, 77, 78, 79, 80, 81, 82, 83, 102, 105, 108 | 43, 46, 71, 79, 83, 101, 102, 113 | 30, 33, 37, 61, 84, 91, 95, 99 | 16, 22, 31, 62, 63, 64, 78, 86, 102, 112, 118 | 1, 9, 12, 52, 55, 58, 70, 89, 90 |
| XV | 14, 76 | 114, 115 | 45, 69, 74, 117, 119 | 42, 110, 112 | 3, 10, 12, 21, 65, 97, 105, 114 | 59, 71, 77, 109 |
| XVI | 2, 6, 46, 101, 102, 109 | 94 | 87, 90 | 15, 120 | 66, 113 | 21, 46, 47, 92, 99 |
| XVII | 25, 33, 74, 103, 113 | 13, 53, 54, 106, 107, 109 | 30, 34, 35, 38, 41, 51, 80 | 10, 70, 74, 76, 78, 83, 100, 101, 103 | 24, 37, 46, 67, 90, 109, 119 | 11, 19, 26, 34, 43, 44, 53, 65, 72, 118 |
| XVIII | 18, 58, 90 | 57 | 47, 62, 103 | 7, 82, 102, 104, 108 | 30, 45, 68, 93 | 20, 27, 75, 101 |
| XIX | 4, 62, 78, 83 | 55, 70 | 10, 39, 120 | 36, 73 | 43, 44, 99 | 22, 94, 111 |
| XX | 40 | 69 | 81, 84 | 28, 32 | 98, 104 | 4, 38, 66, 69, 85 |
| XXI | 55, 79, 80, 85, 86, 110 | 56, 68, 95, 116, 118 | 37, 55, 73, 96, 104, 106, 114, 115 | 13, 19, 118 | 25, 47, 50, 69, 77, 110, 116 | 7, 33, 42, 74, 79, 83, 95, 98, 103, 119, 120 |
| XXII | 64, 84, 88, 104 | 96, 117 | 49, 82, 97, 105 | 22, 111, 119 | 70, 87, 115, 120 | 73, 93, 102, 106 |
| XXIII | 3, 81 | 97 | 89 | 41, 105, 106 | 19, 48, 76, 103, 117 | 18, 25, 50, 82, 110 |
| XXIV | 51, 61, 87, 120 | 120 | 61, 72, 91, 92 | 34, 40, 50 | 20, 23, 49, 89, 92, 95 | 16, 49 |

## Research record

OpenAI Codex assisted with PDF examination, coverage planning, original drafting, comparison, revision, Python generation, checks, statistics and presentation preparation. The judgments are AI-assisted readings of one fictionalized work. No independent biography, other trading publication or external factual source was used. The six datasets remain separate. No model was trained and no chatbot was built.
