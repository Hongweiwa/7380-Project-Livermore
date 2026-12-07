# Timing dataset validation report

The three CSVs contain the same 120 questions in the same order. Each question concerns a decision about when to enter, add, hold, reduce, exit, reverse, or wait. All 24 chapters contribute evidence. **Unresolved row-level issues identified in this review: 0.** Source interpretation and difficulty ratings remain open to independent academic review.

## Source and sampling

Lefèvre, E. (2008). *Reminiscences of a stock operator*. Wiley Investment Classics. Hoboken, NJ, John Wiley & Sons, Inc. Originally published in 1923 by George H. Doran and Company. Paperback ISBN 978-0-471-77088-6.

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
| Source locations | 120 chapter and page matches covering 152 distinct PDF pages in the cited spans |

### Page verification

The PDF was extracted page by page. Chapter openings were identified by their Roman headings. Python checked the heading at each start, every cited page against its chapter boundaries, and the printed footer against the one-based PDF position, counting the cover as page 1. Every cited page matched. The answer uses print pagination and the reference field records PDF position. Ranges include both endpoints. Each row also had a passage keyword or phrase checked in its cited span. These location checks establish where to look. Assessing what the passage supports requires reading it.

### Similarity screening

Python compared all 7,140 pairs of questions and all 7,140 pairs of uncited answers using the Jaccard overlap of word sets, the number of shared terms divided by the number of distinct terms across both texts. The largest question overlap was 0.375 (IDs 43 and 44). The largest answer overlap was 0.310 (IDs 4 and 81). Word overlap can miss paraphrases, so the editorial review also examined decisions within recurring episodes.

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
| Questions | 9–22 | 14.31 | 1,717 |
| Answers | 33–47 | 39.66 | 4,759 |

**6,476 words** across 120 pairs, with **1,465 unique forms**. Of those forms, 736 occur only once. A model tokenizer may produce different counts.

## Question types

| Primary form | Pairs | Share |
| --- | --- | --- |
| Conceptual | 25 | 20.8% |
| Explanatory | 25 | 20.8% |
| Historical case study | 20 | 16.7% |
| Hypothetical scenario | 20 | 16.7% |
| Comparative | 15 | 12.5% |
| Mistake and lesson | 15 | 12.5% |

## Topics

| Primary topic | IDs | Pairs |
| --- | --- | --- |
| Entry timing | 1–15 | 15 |
| Exit timing | 16–30 | 15 |
| Reading market trends | 31–42 | 12 |
| Line of least resistance | 43–54 | 12 |
| Breakouts and price confirmation | 55–66 | 12 |
| Tape reading and price behavior | 67–78 | 12 |
| Timing additional positions | 79–88 | 10 |
| Patience and waiting for opportunities | 89–98 | 10 |
| Recognizing reversals and false signals | 99–108 | 10 |
| Historical trading examples and timing mistakes | 109–120 | 12 |

## Chapter coverage

The opening page and row IDs allow the chapter counts to be reproduced against References. Each row cites one contiguous span within one chapter.

| Chapter | Opening PDF page | Pairs | Question IDs |
| --- | --- | --- | --- |
| I | 9 | 4 | 2, 5, 23, 72 |
| II | 23 | 4 | 68, 75, 89, 93 |
| III | 39 | 3 | 12, 97, 114 |
| IV | 49 | 2 | 77, 98 |
| V | 67 | 7 | 11, 16, 20, 26, 31, 90, 96 |
| VI | 81 | 3 | 8, 107, 113 |
| VII | 93 | 9 | 3, 18, 64, 69, 71, 79, 86, 87, 88 |
| VIII | 101 | 5 | 1, 6, 9, 14, 92 |
| IX | 115 | 8 | 21, 24, 35, 39, 56, 57, 60, 66 |
| X | 133 | 22 | 17, 29, 38, 43, 44, 45, 46, 47, 48, 49, 51, 53, 54, 55, 58, 59, 62, 65, 67, 80, 85, 115 |
| XI | 147 | 7 | 4, 25, 27, 52, 63, 81, 109 |
| XII | 161 | 2 | 116, 117 |
| XIII | 179 | 1 | 94 |
| XIV | 193 | 8 | 30, 33, 37, 61, 84, 91, 95, 99 |
| XV | 211 | 3 | 42, 110, 112 |
| XVI | 221 | 2 | 15, 120 |
| XVII | 239 | 9 | 10, 70, 74, 76, 78, 83, 100, 101, 103 |
| XVIII | 255 | 5 | 7, 82, 102, 104, 108 |
| XIX | 265 | 2 | 36, 73 |
| XX | 279 | 2 | 28, 32 |
| XXI | 287 | 3 | 13, 19, 118 |
| XXII | 305 | 3 | 22, 111, 119 |
| XXIII | 327 | 3 | 41, 105, 106 |
| XXIV | 339 | 3 | 34, 40, 50 |

## Difficulty

| Assigned difficulty | Pairs | Share |
| --- | --- | --- |
| Basic | 30 | 25.0% |
| Intermediate | 56 | 46.7% |
| Advanced | 34 | 28.3% |

Basic questions isolate one observation or action. Intermediate questions connect a signal to its consequence. Advanced questions ask the reader to weigh conflicting evidence, interpret execution or distinguish stages in a complex operation. These are editorial ratings. Student difficulty has yet to be measured.

## Suitability and remaining limitations

The corpus supports a small supervised sequence-generation experiment and a traceable retrieval collection. A Transformer initialized from scratch has only 6,476 words here from which to learn both English and trading concepts. Repeated names, compact answers and related passages make memorization likely. Sparse vocabulary limits exposure to unfamiliar phrasing. A single class supplies no evidence for distinguishing the professor’s six labels. No training, retrieval evaluation or performance measurement took place.

For future evaluation, group related episodes before splitting. For example, keep the Anaconda questions together so that closely related evidence cannot cross the training and test boundary. Reserve independently written questions for testing. Evaluate the decision, reasoning, numerical accuracy and attribution separately. For RAG, also inspect whether the retrieved passage supports the response.

For expansion, collect genuine student questions, vary the conditions that would change a decision, and add independently checked paraphrases with passage citations. Keep variants with their source group and deduplicate before evaluating. Broader language coverage would require additional material under an explicitly expanded source policy.

## Row-level coding key

Join by reference ID. Topic follows the ID intervals above. This key keeps research metadata outside the model input.

| ID | Question type | Difficulty |
| --- | --- | --- |
| 1 | Conceptual | Basic |
| 2 | Conceptual | Basic |
| 3 | Conceptual | Intermediate |
| 4 | Conceptual | Advanced |
| 5 | Explanatory | Basic |
| 6 | Explanatory | Intermediate |
| 7 | Explanatory | Advanced |
| 8 | Historical case study | Basic |
| 9 | Historical case study | Intermediate |
| 10 | Historical case study | Advanced |
| 11 | Hypothetical scenario | Basic |
| 12 | Hypothetical scenario | Intermediate |
| 13 | Hypothetical scenario | Advanced |
| 14 | Comparative | Intermediate |
| 15 | Comparative | Advanced |
| 16 | Conceptual | Basic |
| 17 | Conceptual | Basic |
| 18 | Conceptual | Intermediate |
| 19 | Conceptual | Advanced |
| 20 | Explanatory | Basic |
| 21 | Explanatory | Intermediate |
| 22 | Explanatory | Advanced |
| 23 | Historical case study | Intermediate |
| 24 | Historical case study | Advanced |
| 25 | Historical case study | Intermediate |
| 26 | Hypothetical scenario | Basic |
| 27 | Hypothetical scenario | Intermediate |
| 28 | Hypothetical scenario | Advanced |
| 29 | Comparative | Intermediate |
| 30 | Comparative | Advanced |
| 31 | Conceptual | Basic |
| 32 | Conceptual | Intermediate |
| 33 | Conceptual | Intermediate |
| 34 | Explanatory | Basic |
| 35 | Explanatory | Intermediate |
| 36 | Explanatory | Advanced |
| 37 | Historical case study | Advanced |
| 38 | Hypothetical scenario | Basic |
| 39 | Hypothetical scenario | Intermediate |
| 40 | Comparative | Intermediate |
| 41 | Comparative | Advanced |
| 42 | Mistake and lesson | Intermediate |
| 43 | Conceptual | Basic |
| 44 | Conceptual | Intermediate |
| 45 | Conceptual | Advanced |
| 46 | Explanatory | Basic |
| 47 | Explanatory | Intermediate |
| 48 | Explanatory | Advanced |
| 49 | Historical case study | Intermediate |
| 50 | Hypothetical scenario | Basic |
| 51 | Hypothetical scenario | Intermediate |
| 52 | Comparative | Intermediate |
| 53 | Comparative | Advanced |
| 54 | Mistake and lesson | Intermediate |
| 55 | Conceptual | Basic |
| 56 | Conceptual | Intermediate |
| 57 | Conceptual | Intermediate |
| 58 | Explanatory | Basic |
| 59 | Explanatory | Intermediate |
| 60 | Explanatory | Advanced |
| 61 | Historical case study | Intermediate |
| 62 | Hypothetical scenario | Basic |
| 63 | Hypothetical scenario | Intermediate |
| 64 | Comparative | Intermediate |
| 65 | Comparative | Advanced |
| 66 | Mistake and lesson | Intermediate |
| 67 | Conceptual | Basic |
| 68 | Conceptual | Intermediate |
| 69 | Explanatory | Advanced |
| 70 | Explanatory | Intermediate |
| 71 | Historical case study | Advanced |
| 72 | Historical case study | Basic |
| 73 | Hypothetical scenario | Basic |
| 74 | Hypothetical scenario | Advanced |
| 75 | Comparative | Intermediate |
| 76 | Comparative | Advanced |
| 77 | Mistake and lesson | Intermediate |
| 78 | Mistake and lesson | Advanced |
| 79 | Conceptual | Basic |
| 80 | Conceptual | Intermediate |
| 81 | Explanatory | Intermediate |
| 82 | Explanatory | Advanced |
| 83 | Historical case study | Intermediate |
| 84 | Historical case study | Advanced |
| 85 | Hypothetical scenario | Intermediate |
| 86 | Hypothetical scenario | Advanced |
| 87 | Comparative | Basic |
| 88 | Mistake and lesson | Intermediate |
| 89 | Conceptual | Basic |
| 90 | Conceptual | Intermediate |
| 91 | Explanatory | Basic |
| 92 | Explanatory | Intermediate |
| 93 | Historical case study | Intermediate |
| 94 | Historical case study | Intermediate |
| 95 | Hypothetical scenario | Basic |
| 96 | Hypothetical scenario | Intermediate |
| 97 | Comparative | Intermediate |
| 98 | Mistake and lesson | Basic |
| 99 | Conceptual | Intermediate |
| 100 | Conceptual | Advanced |
| 101 | Explanatory | Intermediate |
| 102 | Explanatory | Advanced |
| 103 | Historical case study | Intermediate |
| 104 | Historical case study | Advanced |
| 105 | Hypothetical scenario | Basic |
| 106 | Hypothetical scenario | Advanced |
| 107 | Comparative | Advanced |
| 108 | Mistake and lesson | Intermediate |
| 109 | Historical case study | Advanced |
| 110 | Historical case study | Intermediate |
| 111 | Historical case study | Intermediate |
| 112 | Explanatory | Advanced |
| 113 | Explanatory | Intermediate |
| 114 | Mistake and lesson | Intermediate |
| 115 | Mistake and lesson | Intermediate |
| 116 | Mistake and lesson | Basic |
| 117 | Mistake and lesson | Intermediate |
| 118 | Mistake and lesson | Advanced |
| 119 | Mistake and lesson | Intermediate |
| 120 | Mistake and lesson | Basic |
