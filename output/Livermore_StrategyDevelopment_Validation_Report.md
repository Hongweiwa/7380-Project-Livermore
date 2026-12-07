# Strategy Development | Dataset validation

The three CSVs contain the same 120 questions in the same order. Each question examines how a trading method was built, tested, explained or revised. The sole factual source is the supplied edition of Lefèvre. Earlier datasets served only as comparators.

## File integrity and preprocessing

Python wrote and reopened all three UTF-8 files with strict CSV parsing. Each has a header and 120 data records. Files use comma delimiters, standard double-quote escaping, CRLF record endings and no byte order mark. There are no embedded line breaks or blank fields.

| File | Columns in order | Reload result |
| --- | --- | --- |
| QA | questions, answers, labels | 120 cited answers |
| References | question_id, question, chapter, pdf_page, source_summary | Sequential IDs 1–120 |
| Training | questions, answers, labels | 120 answers without citations |

Python checked every field against the generated records. All 240 label cells read **Strategy Development**. All three question sequences match exactly. Every answer names Livermore. The narrator’s alternative names are absent. SHA-256 comparisons found no changes to the 17 previously recorded project files, including all earlier datasets.

## Citation verification

All 24 chapters were considered. The coverage plan divided the work into ten topics before drafting. Each selected passage was located in the uploaded PDF. The Roman numeral comes from the chapter opening. The printed footer matches the one-based PDF position on all 149 distinct cited pages. Thus the reference field pdf_page and the inline printed locator use the same numbers in this edition. The numbers include front matter in the PDF count.

Python checked chapter boundaries, each cited footer, a passage anchor within each span, and agreement between the suffix and reference record. There are 120 terminal citations, with 47 single pages, 73 contiguous ranges and zero chapter-only fallbacks. Each row uses one sufficient passage. Source summaries identify the evidence and explain its relevance. For scenarios, the locator supports the reasoning applied to the invented situation.

A matching text anchor verifies location only. The assessment of what a passage supports is an AI-assisted reading judgment. For example, ID 58 separates what was observable about wheat from the later explanation involving European buyers. ID 102 distinguishes the prior short position from subsequent political news.

## Training equivalence

Python read the saved QA file, removed exactly one terminal chapter and page citation plus its preceding space from each answer, and wrote Training separately. It then compared the complete remaining strings, including punctuation and numbers, row by row. All 120 matched. There were 120 citations removed, zero remaining chapter or page markers and zero changed substantive strings. QA and References stayed byte-identical during this step. The two versions represent the same observations and should never be counted as 240 independent examples.

## Training text statistics

Counts use only questions and answers reloaded from Training. Text is case-folded for counting, with curly apostrophes normalized. Internal apostrophes and hyphens in words stay attached. Numbers count as words, including embedded commas and decimal points. Punctuation, labels, headers and citations are excluded. These are word counts, independent of any future model tokenizer.

| Field | Minimum–maximum words | Mean words | Total words |
| --- | --- | --- | --- |
| Questions | 9–30 | 15.55 | 1,866 |
| Answers | 38–54 | 44.58 | 5,350 |

| Measure | Result |
| --- | ---: |
| Pairs | 120 |
| Unique questions | 120 |
| Unique answers | 120 |
| Duplicate questions | 0 |
| Duplicate answers | 0 |
| Missing cells across the three CSVs | 0 |
| Answers outside 30–80 words | 0 |
| Combined words | 7,216 |
| Distinct word forms across both fields | 1,716 |
| Word forms occurring once | 865 |
| Known unresolved record defects after review | 0 |

## Topic coverage

One primary topic per row preserves the planned distribution. Reference IDs provide a lookup without extra training columns.

| Primary topic | Count | Reference IDs |
| --- | --- | --- |
| Core trading philosophy | 15 | 1–15 |
| Early strategy development | 12 | 16–27 |
| Tape reading and pattern recognition | 12 | 28–39 |
| Trend identification and market direction | 12 | 40–51 |
| Line of least resistance | 12 | 52–63 |
| General market conditions and market analysis | 12 | 64–75 |
| Position building and trade development | 10 | 76–85 |
| Independent judgment and information evaluation | 10 | 86–95 |
| Historical examples of strategy development | 12 | 96–107 |
| Trading mistakes, lessons and strategy refinement | 13 | 108–120 |

## Question types

| Classification | Count | Reference IDs |
| --- | --- | --- |
| Conceptual | 25 | 1, 2, 3, 4, 5, 16, 17, 18, 28, 29, 30, 40, 41, 42, 52, 53, 54, 64, 65, 66, 76, 77, 86, 87, 96 |
| Explanatory | 25 | 6, 7, 8, 9, 19, 20, 21, 31, 32, 33, 43, 44, 45, 55, 56, 57, 67, 68, 69, 78, 79, 88, 89, 97, 98 |
| Historical case study | 20 | 15, 22, 23, 34, 35, 46, 47, 58, 59, 70, 71, 80, 90, 99, 100, 101, 102, 103, 104, 105 |
| Hypothetical scenario | 20 | 12, 13, 14, 24, 25, 36, 37, 48, 49, 60, 61, 72, 73, 81, 82, 91, 92, 106, 116, 117 |
| Comparative | 15 | 10, 11, 26, 38, 50, 62, 74, 83, 84, 93, 94, 107, 118, 119, 120 |
| Mistake and lesson | 15 | 27, 39, 51, 63, 75, 85, 95, 108, 109, 110, 111, 112, 113, 114, 115 |

## Difficulty

Basic questions recall or explain one idea. Intermediate questions connect observations to a decision. Advanced questions weigh explanations, combine evidence or examine a limitation. These are editorial estimates, without learner testing.

| Classification | Count | Reference IDs |
| --- | --- | --- |
| Basic | 28 | 1, 2, 4, 7, 12, 16, 17, 19, 22, 24, 28, 33, 36, 40, 44, 48, 52, 57, 60, 64, 69, 72, 76, 86, 91, 109, 115, 116 |
| Intermediate | 48 | 3, 6, 8, 10, 11, 13, 15, 18, 20, 23, 25, 26, 29, 31, 35, 39, 41, 43, 46, 50, 51, 53, 55, 58, 63, 65, 67, 71, 74, 78, 80, 81, 83, 85, 87, 89, 90, 93, 96, 98, 99, 102, 104, 106, 108, 113, 118, 120 |
| Advanced | 44 | 5, 9, 14, 21, 27, 30, 32, 34, 37, 38, 42, 45, 47, 49, 54, 56, 59, 61, 62, 66, 68, 70, 73, 75, 77, 79, 82, 84, 88, 92, 94, 95, 97, 100, 101, 103, 105, 107, 110, 111, 112, 114, 117, 119 |

## Evidence classification

The first sentence of each reference summary identifies the primary basis. Type describes the task posed to the learner, whereas evidence describes what supports the answer. An explanatory question can draw on a historical episode.

| Classification | Count | Reference IDs |
| --- | --- | --- |
| Explicit trading principle | 17 | 1, 2, 3, 4, 6, 8, 11, 17, 28, 29, 31, 40, 41, 43, 54, 56, 65 |
| Historical example | 24 | 15, 22, 23, 26, 34, 35, 46, 47, 55, 58, 59, 67, 70, 71, 80, 90, 99, 100, 101, 102, 103, 104, 105, 110 |
| Supported interpretation | 59 | 5, 7, 9, 10, 16, 18, 19, 20, 21, 27, 30, 32, 33, 38, 39, 42, 44, 45, 50, 51, 52, 53, 57, 62, 63, 64, 66, 68, 69, 74, 75, 76, 77, 78, 79, 83, 84, 85, 86, 87, 88, 89, 93, 94, 95, 96, 97, 98, 107, 108, 109, 111, 112, 113, 114, 115, 118, 119, 120 |
| Hypothetical application | 20 | 12, 13, 14, 24, 25, 36, 37, 48, 49, 60, 61, 72, 73, 81, 82, 91, 92, 106, 116, 117 |

## Chapter coverage

| Chapter | Rows | Reference IDs |
| --- | --- | --- |
| I | 5 | 16, 17, 19, 28, 36 |
| II | 3 | 18, 22, 25 |
| III | 6 | 2, 21, 24, 27, 48, 108 |
| IV | 2 | 23, 33 |
| V | 10 | 5, 7, 12, 13, 20, 29, 31, 76, 109, 118 |
| VI | 1 | 26 |
| VII | 3 | 32, 78, 94 |
| VIII | 14 | 6, 9, 15, 40, 42, 44, 64, 66, 67, 70, 75, 85, 86, 93 |
| IX | 4 | 1, 50, 68, 99 |
| X | 17 | 4, 8, 11, 14, 52, 53, 54, 56, 57, 58, 59, 60, 63, 65, 77, 110, 116 |
| XI | 5 | 3, 98, 100, 107, 111 |
| XII | 2 | 88, 112 |
| XIII | 1 | 95 |
| XIV | 8 | 43, 46, 71, 79, 83, 101, 102, 113 |
| XV | 5 | 45, 69, 74, 117, 119 |
| XVI | 2 | 87, 90 |
| XVII | 7 | 30, 34, 35, 38, 41, 51, 80 |
| XVIII | 3 | 47, 62, 103 |
| XIX | 3 | 10, 39, 120 |
| XX | 2 | 81, 84 |
| XXI | 8 | 37, 55, 73, 96, 104, 106, 114, 115 |
| XXII | 4 | 49, 82, 97, 105 |
| XXIII | 1 | 89 |
| XXIV | 4 | 61, 72, 91, 92 |

A row counts once in its cited chapter. Chapters X and VIII receive particular attention because they explain directional reasoning and the move toward market-wide analysis. Coverage is uneven by design. A chapter represented once need not contain only one relevant passage.

## Within-dataset duplication

Exact comparisons and normalized word-sequence comparisons found no repeated questions or answers. The review also ranked word-set overlap and compared all 7,140 pairs using the similarity screen below. 2 pairs met its review threshold (52 / 57, 56 / 62). Related cases were examined even below that threshold. For example, ID 35 explains what a missing cotton rebound meant. ID 80 follows how responses to successive sales informed the scale of the next commitment. No remaining pair was judged interchangeable.

## Cross-dataset consistency and possible duplicates

All nine CSVs for Personal Life, Timing and Risk Management were available and read. Headers, encoding, filenames, row alignment and Roman-numeral citation conventions were compared. The new records follow the earlier third-person style and consistently name Livermore. No requested comparison was skipped. No normalized question or answer matched an earlier record exactly.

Two lexical screens compared questions alone and questions with their citation-free answers. Each used cosine similarity on TF-IDF word counts across the 480 records, with logarithmic term frequency, common words and generic project terms removed, and simple final-s reduction. A score of at least 0.30 in either screen flagged a pair once. The threshold is a review aid with no calibrated semantic meaning. IDs below give the new row first and the earlier row second.

| Earlier set | Comparisons | Exact questions | Potential pairs | New / earlier IDs |
| --- | --- | --- | --- | --- |
| PersonalLife | 14400 | 0 | 6 | 35 / 82, 54 / 110, 97 / 56, 98 / 75, 98 / 88, 98 / 90 |
| Timing | 14400 | 0 | 18 | 2 / 15, 17 / 75, 22 / 93, 34 / 70, 36 / 77, 38 / 101, 52 / 43, 52 / 44, 52 / 45, 52 / 53, 57 / 43, 57 / 44, 57 / 53, 58 / 80, 62 / 104, 94 / 71, 100 / 74, 110 / 115 |
| RiskManagement | 14400 | 0 | 9 | 7 / 52, 7 / 113, 37 / 71, 38 / 119, 77 / 58, 88 / 28, 98 / 58, 98 / 59, 111 / 58 |

**33 potential cross-category pairs** involving 22 new rows were flagged across 43,200 comparisons. The qualitative review found **zero unresolved substantial duplicates**. A shared episode or term can be useful when it answers a different question. For instance, the Sugar case now asks what the sales could establish about demand and buyer identity. Timing asks when White acted. The cotton discussion of Percy Thomas examines how accepting someone else’s selection of facts can change a conclusion. Risk Management considers exposure. An earlier draft about expertise was replaced with the limits of historical chart comparisons. Similarity screening can miss paraphrases and flag unrelated questions.

## Qualitative review and limitations

The editorial pass considered question alignment, grammar, independent readability, difficulty, label boundaries, attribution, historical uncertainty and unsupported rules. Revisions separated the two Tropical Trading campaigns, distinguished a successful forecast from the profit captured, and replaced repeated entry questions with reasoning about evidence. The scenarios use conditional language. Case quantities describe particular operations. The book supplies no basis for universalizing them here.

Zero known unresolved defects is a review outcome, not a guarantee of error-free interpretation. OpenAI Codex assisted with drafting, passage comparison, editing, Python processing and reporting. No independent human audit, external historical corroboration, model training or performance evaluation is claimed. The name Livermore denotes the book’s fictionalized portrayal throughout. Historical market practices are presented for study.

## Suitability for a small Transformer and retrieval

With 7,216 words and only 120 targets, this is a useful controlled course experiment. Training from scratch could readily memorize wording, particularly names and repeated episodes. Many word forms appear once. Financial vocabulary outside the book is sparse, and generalization to unseen phrasing or other markets is unknown. A single constant label cannot teach discrimination among six categories.

For future evaluation, group related episodes across categories before splitting. Keep both versions of a row and every paraphrase together. Reserve unseen questions and entire episodes. Measure factual fidelity, attribution and confusion between categories separately. Add independently reviewed paraphrases, contrasting cases, short queries and questions that require acknowledging insufficient evidence. Link additions to verified passages and keep them out of held-out groups. Broader language competence would require substantially more varied licensed text.

For retrieval, index each cited pair as one passage. Join reference metadata by row ID after checking the question text. Preserve the displayed citation and evidence category. Test whether similar queries retrieve the correct episode and whether generated claims follow the source. No application was built.

## Source

Lefèvre, E. (2008). *Reminiscences of a stock operator*. Wiley Investment Classics. John Wiley & Sons, Inc., Hoboken, NJ. Originally published in 1923 by George H. Doran and Company. Paperback ISBN 978-0-471-77088-6. Edition details appear on PDF pages 3–4.
