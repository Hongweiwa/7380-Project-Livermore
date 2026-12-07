# Personal Life dataset validation report

**120 question-answer pairs • 24 chapters • 3 aligned CSV files**

The dataset asks how personal circumstances, habits and relationships shaped the trader portrayed by Edwin Lefèvre. Every row carries the label **Personal Life** in the two model-facing files. All automated checks below passed. The AI-assisted editorial review identified **0 unresolved row-level defects**. Historical uncertainty in the book and the limitations of this review are documented below.

## Source and naming convention

Lefèvre, E. (2008). *Reminiscences of a stock operator*. Wiley Investment Classics. Hoboken, NJ, John Wiley & Sons, Inc. Originally published in 1923 by George H. Doran and Company. Paperback ISBN 978-0-471-77088-6.

The uploaded 2008 PDF is the sole factual source. Publication details come from PDF pages 3–4. The book tells its story through a fictionalized first-person trader modeled on Jesse Livermore. The project uses **Jesse Livermore** or **Livermore** for that narrator throughout. This editorial convention connects references to one subject across the dataset. A personal claim means that the book portrays Livermore that way. Independent verification of the actual person’s history would require other evidence.

Names of other participants remain attached to their own actions. The story on page 271 about a childhood visit to Wall Street with a father, for instance, belongs to an older broker quoted by the narrator. It was excluded from the account of Livermore’s upbringing. The technical-school graduate on pages 68–69 is also a different individual. ID 15 treats that story as a comparison.

### Evidence categories

| Basis of answer | Pairs | Percent |
| --- | --- | --- |
| Explicit narrative statement | 80 | 66.7% |
| Supported interpretation | 25 | 20.8% |
| Hypothetical application | 15 | 12.5% |

The first sentence of each source summary identifies its evidence category. An explicit statement can include a recollection, reported conversation or the narrator’s own explanation. An interpretation links documented details to a developmental implication. A hypothetical application takes a documented experience into an imagined setting. The 15 applications use conditional language and cite the original experience. The classifications concern textual support, independently of question type.

### Source ambiguities handled in drafting

- The move to New York is described at age 21 on page 23. The related recollection on pages 41–42 mentions being 22. The questions avoid assigning a single exact age to the first exchange session. ID 59 uses the cash figure from the arrival passage. ID 28 attributes the Harding Brothers connection to the particular recollection.
- The brief retrospective on page 24 mentions two weeks of waiting in 1915. The extended comeback story on pages 199–201 describes six weeks away from the brokerage office. ID 105 ties the six weeks specifically to that account of deliberate absence. The two intervals may describe different parts of the experience.
- IDs 78 and 80 distinguish releases from the later repayment. The gross debt, the reduced bankruptcy schedule and the eventual payments describe different circumstances. ID 93 identifies Williamson’s alleged motive as Livermore’s reconstruction.
- The book supplies little detail about childhood beyond school arithmetic, work, early trading and family reactions. The selection avoids filling gaps with outside biography, diagnoses or invented relationships.

## Preparation and source verification

The source was extracted page by page with Python. A fresh extraction of all 348 PDF pages matched the project’s existing normalized page text. The review screened all 24 chapters for first-person experiences, reported speech, family, work, learning and social relationships. Before drafting, a coverage plan allocated the questions by topic and identified candidate passages beyond the opening chapters.

Each item has one principal learning objective. A trading episode qualified when it explained a personal influence, such as why limited resources changed working habits or how a friendship affected independent judgment. A question asking only when to trade would belong elsewhere. Each answer identifies Livermore and retains enough context for independent retrieval.

Roman chapter headings were checked at all 24 openings. For each selected span, Python checked the chapter boundaries, a passage anchor and the printed page footer on every page. The 148 distinct pages within cited spans all matched one-based PDF positions counting the cover. Consequently, the QA citation gives the printed page and the same number in References locates the PDF page. Every range is inclusive. A passage match locates evidence. Interpretation required reading the surrounding account.

## CSV preparation and automated checks

Python wrote QA and References with standard CSV quoting, then reopened QA as the source for Training. An anchored pattern removed exactly one final chapter-and-page citation and its preceding space from each answer. No rewriting occurs in this transformation. A byte comparison confirmed that creating Training preserved both source files. The pre-existing Timing and Risk Management files were also checked against their initial SHA-256 hashes.

All three exports were reopened with strict CSV parsing and UTF-8 decoding. Parsed cells were compared with the prepared records.

| Check | Result |
| --- | --- |
| Data rows excluding headers | 120 in each file |
| QA and Training headers, in order | questions, answers, labels |
| References headers, in order | question_id, question, chapter, pdf_page, source_summary |
| Field widths | 3, 3 and 5 respectively |
| Empty or whitespace-only cells | 0 across the three exports |
| Embedded line breaks or outer whitespace | 0 fields |
| Reference IDs | 1 through 120 in sequence |
| Question alignment | 120 exact three-way text and order matches |
| Label accuracy | Personal Life in every QA and Training row |
| Name consistency | Livermore in every answer, zero alternate narrator names detected |
| Terminal source citations | 120, each matched to its chapter and page field |
| Citations removed | 120 |
| Remaining training citations | 0 detected by chapter, page and bracketed-reference scans |
| Exact answer preservation | 120 of 120 bodies identical after removing the suffix |
| Training answers in the requested 30–80 word range | 120 |
| Unique questions and unique answers | 120 each |
| Duplicate questions and duplicate answers | 0 each, both exact and after token normalization |
| Failed automated assertions | 0 in the final run |

Exact body equality preserves all qualifications, names, numbers and punctuation during preprocessing. Accuracy of the original account is a separate editorial question.

## Similarity and qualitative review

Python compared every pair of questions and every pair of training answers, giving 7,140 comparisons per field. Jaccard similarity divides the number of shared distinct words by the size of their union. The highest question overlap was 0.500 for IDs 17 and 18. The highest answer overlap was 0.241 for IDs 14 and 44. This screen can miss paraphrases and can flag shared names or common wording.

The AI-assisted review considered the higher-overlap items and recurring episodes, checked question and answer agreement, and reviewed grammar, attribution, personal relevance and the support for reported amounts and relationships. Specific decisions included the following.

- IDs 17 and 18 share a workplace. One asks how prices reached the board and the other asks about social contact during busy hours.
- IDs 14 and 44 use the notebook differently. One applies record keeping to selective memory and the other asks the purpose of the original exercise.
- A second family-savings scenario was replaced by the example of personal spending goals influencing a decision (ID 84). A repeated Burlington comparison was replaced by the change in work habits after St. Louis (ID 24).
- The reference notes distinguish reported motives, such as Livermore’s explanation of another person’s intentions, from events the narrative describes directly.

These assessments are editorial judgments. Independent human annotation, inter-rater agreement and external historical corroboration remain unmeasured.

## Training text statistics

Statistics use the reloaded Training questions and answers only. The counter folds case and normalizes curly apostrophes. Internal apostrophes and hyphens stay within words. Numbers count, with internal decimal points and grouping commas retained. Currency signs, labels, headers, source notes and citations are excluded. Vocabulary is the union of distinct word forms across both fields.

| Field | Minimum–maximum words | Mean words | Total words |
| --- | --- | --- | --- |
| Questions | 7–22 | 13.01 | 1,561 |
| Answers | 34–55 | 40.60 | 4,872 |

The 120 pairs contain **6,433 words** and **1,750 distinct word forms**. Of those, 940 appear just once. A subword tokenizer will yield a different vocabulary.

## Question types

| Question type | Pairs | Percent |
| --- | --- | --- |
| Conceptual | 25 | 20.8% |
| Explanatory | 25 | 20.8% |
| Historical case study | 25 | 20.8% |
| Hypothetical scenario | 15 | 12.5% |
| Comparative | 15 | 12.5% |
| Mistake and lesson | 15 | 12.5% |

## Topic allocation

Seven questions moved from the three earliest categories into later experience, financial circumstances, relationships and professional development. This adjustment reflects the limited evidence about childhood and schooling. The ID intervals preserve the order used in all files.

| Primary topic | Suggested | Final | IDs |
| --- | --- | --- | --- |
| Childhood and early background | 10 | 7 | 1–7 |
| Education and numerical abilities | 10 | 9 | 8–16 |
| Early employment and market exposure | 15 | 12 | 17–28 |
| Bucket shop experiences | 15 | 15 | 29–43 |
| Personal learning and observation habits | 12 | 14 | 44–57 |
| Career development and life transitions | 12 | 13 | 58–70 |
| Personal financial successes and failures | 12 | 14 | 71–84 |
| Relationships and social influences | 12 | 13 | 85–97 |
| Personality, independence and personal discipline | 12 | 12 | 98–109 |
| Life lessons and influence on trading philosophy | 10 | 11 | 110–120 |

## Chapter coverage

Chapter I contributes 30 items because it contains much of the early life material. The other 90 draw on Chapters II–XXIV. Each row uses a single passage or continuous page span within one chapter. Counts therefore sum to 120.

| Chapter | Opening PDF page | Pairs | Reference IDs |
| --- | --- | --- | --- |
| I | 9 | 30 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 17, 18, 19, 20, 21, 22, 25, 26, 27, 29, 30, 31, 32, 33, 34, 44, 45, 46 |
| II | 23 | 10 | 23, 36, 37, 38, 39, 40, 41, 42, 58, 59 |
| III | 39 | 6 | 11, 16, 24, 28, 43, 73 |
| IV | 49 | 5 | 35, 60, 61, 74, 110 |
| V | 67 | 8 | 15, 47, 48, 49, 50, 72, 85, 98 |
| VI | 81 | 2 | 62, 86 |
| VII | 93 | 1 | 87 |
| VIII | 101 | 4 | 63, 64, 99, 104 |
| IX | 115 | 4 | 65, 100, 111, 119 |
| X | 133 | 2 | 51, 112 |
| XI | 147 | 1 | 101 |
| XII | 161 | 6 | 52, 75, 84, 88, 89, 90 |
| XIII | 179 | 7 | 66, 76, 91, 92, 93, 103, 113 |
| XIV | 193 | 12 | 67, 71, 77, 78, 79, 80, 81, 82, 83, 102, 105, 108 |
| XV | 211 | 2 | 114, 115 |
| XVI | 221 | 1 | 94 |
| XVII | 239 | 6 | 13, 53, 54, 106, 107, 109 |
| XVIII | 255 | 1 | 57 |
| XIX | 265 | 2 | 55, 70 |
| XX | 279 | 1 | 69 |
| XXI | 287 | 5 | 56, 68, 95, 116, 118 |
| XXII | 305 | 2 | 96, 117 |
| XXIII | 327 | 1 | 97 |
| XXIV | 339 | 1 | 120 |

## Difficulty distribution

| Difficulty | Pairs | Percent |
| --- | --- | --- |
| Basic | 31 | 25.8% |
| Intermediate | 61 | 50.8% |
| Advanced | 28 | 23.3% |

Basic items ask for a concrete experience and its immediate significance. Intermediate items link an experience with a later decision or compare circumstances. Advanced items ask readers to evaluate competing influences, distinguish interpretation from evidence or transfer an experience to a different situation. These ratings are provisional teaching judgments.

## Suitability for a Transformer and RAG

The collection is suitable for a small sequence-generation experiment and a traceable retrieval collection. Training from scratch on only 6,433 words gives a model limited exposure to syntax, unfamiliar names and alternative question forms. Repeated references to the same person and episodes can reward memorization. A fluent answer to a familiar question would provide weak evidence of generalization. A single label also cannot teach discrimination across all six course categories.

For retrieval, preserve the source ID with the cited answer. The evidence category helps a chatbot distinguish a reported episode from an interpretation or classroom application. Test whether retrieved text supports the answer, including who acted, what happened and how certain the attribution is.

### Future augmentation and evaluation

1. Reserve whole episode groups before splitting. Keep variants about Burlington, the creditor releases or the Thomas cotton episode together. Random row splits could put close relatives on both sides.
2. Collect independent student questions, including conversational wording and questions about facts the source leaves unspecified. Keep a held-out evaluation set.
3. Add carefully reviewed paraphrases and conditional cases, retaining passage links and uncertainty. Check for repetition before increasing the training count.
4. Evaluate factual accuracy, source attribution, sensitivity to changed premises and generalization to unfamiliar wording. The project has prepared the data only. Model performance remains unknown.

## Row-level coding key

Use the reference ID to join these annotations. The topic table supplies the remaining code by ID interval. These annotations are kept outside the requested three-column training schema.

| Reference ID | Primary question type | Difficulty | Evidence |
| --- | --- | --- | --- |
| 1 | Conceptual | Basic | Explicit narrative statement |
| 2 | Explanatory | Basic | Explicit narrative statement |
| 3 | Conceptual | Basic | Supported interpretation |
| 4 | Comparative | Basic | Explicit narrative statement |
| 5 | Historical case study | Basic | Explicit narrative statement |
| 6 | Explanatory | Intermediate | Supported interpretation |
| 7 | Conceptual | Intermediate | Explicit narrative statement |
| 8 | Historical case study | Basic | Explicit narrative statement |
| 9 | Conceptual | Intermediate | Explicit narrative statement |
| 10 | Explanatory | Basic | Supported interpretation |
| 11 | Comparative | Intermediate | Explicit narrative statement |
| 12 | Conceptual | Advanced | Supported interpretation |
| 13 | Explanatory | Intermediate | Explicit narrative statement |
| 14 | Hypothetical scenario | Intermediate | Hypothetical application |
| 15 | Comparative | Advanced | Supported interpretation |
| 16 | Mistake and lesson | Advanced | Supported interpretation |
| 17 | Historical case study | Basic | Explicit narrative statement |
| 18 | Explanatory | Basic | Explicit narrative statement |
| 19 | Conceptual | Basic | Supported interpretation |
| 20 | Explanatory | Intermediate | Explicit narrative statement |
| 21 | Historical case study | Basic | Explicit narrative statement |
| 22 | Historical case study | Basic | Explicit narrative statement |
| 23 | Explanatory | Basic | Supported interpretation |
| 24 | Comparative | Intermediate | Explicit narrative statement |
| 25 | Historical case study | Basic | Explicit narrative statement |
| 26 | Conceptual | Intermediate | Explicit narrative statement |
| 27 | Hypothetical scenario | Intermediate | Hypothetical application |
| 28 | Historical case study | Intermediate | Explicit narrative statement |
| 29 | Conceptual | Basic | Explicit narrative statement |
| 30 | Explanatory | Intermediate | Explicit narrative statement |
| 31 | Historical case study | Intermediate | Supported interpretation |
| 32 | Comparative | Intermediate | Explicit narrative statement |
| 33 | Explanatory | Intermediate | Explicit narrative statement |
| 34 | Historical case study | Intermediate | Explicit narrative statement |
| 35 | Mistake and lesson | Advanced | Supported interpretation |
| 36 | Historical case study | Intermediate | Explicit narrative statement |
| 37 | Explanatory | Basic | Explicit narrative statement |
| 38 | Historical case study | Basic | Explicit narrative statement |
| 39 | Conceptual | Advanced | Supported interpretation |
| 40 | Hypothetical scenario | Intermediate | Hypothetical application |
| 41 | Historical case study | Intermediate | Explicit narrative statement |
| 42 | Comparative | Intermediate | Explicit narrative statement |
| 43 | Mistake and lesson | Intermediate | Explicit narrative statement |
| 44 | Conceptual | Basic | Explicit narrative statement |
| 45 | Explanatory | Intermediate | Supported interpretation |
| 46 | Comparative | Intermediate | Explicit narrative statement |
| 47 | Explanatory | Intermediate | Explicit narrative statement |
| 48 | Conceptual | Intermediate | Explicit narrative statement |
| 49 | Mistake and lesson | Advanced | Supported interpretation |
| 50 | Conceptual | Basic | Supported interpretation |
| 51 | Hypothetical scenario | Intermediate | Hypothetical application |
| 52 | Historical case study | Intermediate | Explicit narrative statement |
| 53 | Conceptual | Advanced | Supported interpretation |
| 54 | Historical case study | Intermediate | Explicit narrative statement |
| 55 | Comparative | Advanced | Supported interpretation |
| 56 | Hypothetical scenario | Advanced | Hypothetical application |
| 57 | Mistake and lesson | Intermediate | Explicit narrative statement |
| 58 | Explanatory | Basic | Explicit narrative statement |
| 59 | Historical case study | Basic | Explicit narrative statement |
| 60 | Explanatory | Intermediate | Explicit narrative statement |
| 61 | Historical case study | Intermediate | Explicit narrative statement |
| 62 | Comparative | Advanced | Supported interpretation |
| 63 | Conceptual | Intermediate | Explicit narrative statement |
| 64 | Mistake and lesson | Intermediate | Explicit narrative statement |
| 65 | Historical case study | Intermediate | Supported interpretation |
| 66 | Explanatory | Intermediate | Explicit narrative statement |
| 67 | Hypothetical scenario | Advanced | Hypothetical application |
| 68 | Historical case study | Intermediate | Explicit narrative statement |
| 69 | Conceptual | Advanced | Supported interpretation |
| 70 | Mistake and lesson | Advanced | Supported interpretation |
| 71 | Conceptual | Basic | Explicit narrative statement |
| 72 | Explanatory | Intermediate | Explicit narrative statement |
| 73 | Mistake and lesson | Intermediate | Explicit narrative statement |
| 74 | Comparative | Advanced | Explicit narrative statement |
| 75 | Historical case study | Intermediate | Explicit narrative statement |
| 76 | Mistake and lesson | Advanced | Supported interpretation |
| 77 | Explanatory | Basic | Explicit narrative statement |
| 78 | Historical case study | Intermediate | Explicit narrative statement |
| 79 | Hypothetical scenario | Intermediate | Hypothetical application |
| 80 | Conceptual | Advanced | Explicit narrative statement |
| 81 | Explanatory | Intermediate | Explicit narrative statement |
| 82 | Conceptual | Basic | Explicit narrative statement |
| 83 | Comparative | Intermediate | Explicit narrative statement |
| 84 | Hypothetical scenario | Advanced | Hypothetical application |
| 85 | Historical case study | Basic | Explicit narrative statement |
| 86 | Explanatory | Intermediate | Explicit narrative statement |
| 87 | Conceptual | Basic | Explicit narrative statement |
| 88 | Explanatory | Intermediate | Explicit narrative statement |
| 89 | Comparative | Advanced | Explicit narrative statement |
| 90 | Mistake and lesson | Intermediate | Explicit narrative statement |
| 91 | Historical case study | Advanced | Supported interpretation |
| 92 | Mistake and lesson | Intermediate | Explicit narrative statement |
| 93 | Conceptual | Advanced | Supported interpretation |
| 94 | Historical case study | Intermediate | Explicit narrative statement |
| 95 | Explanatory | Intermediate | Explicit narrative statement |
| 96 | Hypothetical scenario | Intermediate | Hypothetical application |
| 97 | Hypothetical scenario | Advanced | Hypothetical application |
| 98 | Explanatory | Basic | Explicit narrative statement |
| 99 | Explanatory | Basic | Explicit narrative statement |
| 100 | Historical case study | Intermediate | Explicit narrative statement |
| 101 | Historical case study | Basic | Explicit narrative statement |
| 102 | Explanatory | Intermediate | Explicit narrative statement |
| 103 | Conceptual | Intermediate | Explicit narrative statement |
| 104 | Comparative | Intermediate | Explicit narrative statement |
| 105 | Hypothetical scenario | Intermediate | Hypothetical application |
| 106 | Conceptual | Advanced | Explicit narrative statement |
| 107 | Mistake and lesson | Advanced | Supported interpretation |
| 108 | Hypothetical scenario | Advanced | Hypothetical application |
| 109 | Conceptual | Intermediate | Explicit narrative statement |
| 110 | Mistake and lesson | Intermediate | Explicit narrative statement |
| 111 | Comparative | Intermediate | Explicit narrative statement |
| 112 | Conceptual | Basic | Explicit narrative statement |
| 113 | Hypothetical scenario | Advanced | Hypothetical application |
| 114 | Mistake and lesson | Advanced | Explicit narrative statement |
| 115 | Comparative | Intermediate | Explicit narrative statement |
| 116 | Hypothetical scenario | Intermediate | Hypothetical application |
| 117 | Explanatory | Intermediate | Explicit narrative statement |
| 118 | Mistake and lesson | Advanced | Supported interpretation |
| 119 | Hypothetical scenario | Advanced | Hypothetical application |
| 120 | Conceptual | Basic | Explicit narrative statement |
