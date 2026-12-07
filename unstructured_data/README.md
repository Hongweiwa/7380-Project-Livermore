# Jesse Livermore knowledge collection

Six English documents organize the trading experience and ideas portrayed in Edwin Lefèvre’s book for a graduate financial literature chatbot. A reader can follow each essay in order or use an individual passage with its category, heading and evidence. The [validation report](validation_report.md) records source limitations, comparisons with the existing datasets and recommended corrections. The [metadata manifest](metadata.json) identifies the six files intended for later retrieval.

## Reading guide

| Knowledge document | Prose words | Sections | Subsections | Cited passages |
| --- | --- | --- | --- | --- |
| [Livermore_Personal_Life_Unstructured.md](Livermore_Personal_Life_Unstructured.md) | 2,315 | 6 | 25 | 26 |
| [Livermore_Strategy_Development_Unstructured.md](Livermore_Strategy_Development_Unstructured.md) | 2,548 | 6 | 28 | 29 |
| [Livermore_Timing_Unstructured.md](Livermore_Timing_Unstructured.md) | 2,466 | 6 | 29 | 30 |
| [Livermore_Risk_Management_Unstructured.md](Livermore_Risk_Management_Unstructured.md) | 2,652 | 6 | 30 | 31 |
| [Livermore_Adaptability_Unstructured.md](Livermore_Adaptability_Unstructured.md) | 2,529 | 7 | 30 | 31 |
| [Livermore_Psychology_Unstructured.md](Livermore_Psychology_Unstructured.md) | 2,560 | 7 | 30 | 31 |
| **Total** | 15,070 | 38 | 172 | 178 |

- **Personal Life** follows work, relationships, credit, reversals and public standing. It preserves differences between recollections.
- **Strategy Development** explains how a market opinion is formed, tested, expanded and translated into dealings large enough to affect the price.
- **Timing** examines what makes action possible now, including the separate decisions to enter, add, remain inactive and finish.
- **Risk Management** asks what a mistaken or interrupted operation could cost in money, discretion and future opportunities.
- **Adaptability** follows changes in evidence, conclusions and objectives. Paired episodes distinguish sensible persistence from a failure to revise.
- **Psychology** examines how feelings, attention and social obligations affect judgment, including occasions when Livermore departs from his own principles.

## Primary literature and attribution

Edwin Lefèvre, *Reminiscences of a Stock Operator*, 2008 edition, John Wiley & Sons, Wiley Investment Classics. ISBN 978-0-471-77088-6. Originally published in 1923 by George H. Doran and Company. The title and publication details are on PDF pages 3–4. The local source is [Reminiscences of a Stock Operator 2008.pdf](../Reminiscences%20of%20a%20Stock%20Operator%202008.pdf). SHA-256 is `7c34e45d7363f0fb399f22cde80cc4310a1058a7179391f4a6a5b841af2ff0d6`.

Lefèvre’s account is fictionalized. The project consistently uses Jesse Livermore for the trader it portrays. A personal recollection, a story heard from another operator and a deduction about insiders have different evidentiary weight. Treat historical claims as claims in the narrative unless the passage specifies another speaker. The name convention provides continuity across categories. It cannot independently verify a life event.

The prose is original paraphrase and synthesis. Overviews summarize the argument. Body passages attribute judgments, qualify uncertainty and sometimes mark a separate interpretive conclusion. No passage purports to reproduce a speech verbatim. Descriptive headings are editorial. The book numbers chapters I–XXIV without descriptive titles. Examples involving historical market practices describe this source and its period.

## Structured material used for comparison

All paths below are in the existing project’s `output/` directory. Each file has 120 data rows. The cited QA files were selected by content, labels, schemas and alignment to references. Each category has one completed cited edition in this workspace. Training copies repeat the same questions. The 18 files represent 720 question records.

| Category | Selected cited QA | Reference companion | Training companion |
| --- | --- | --- | --- |
| Personal Life | [Livermore_PersonalLife_QA.csv](../output/Livermore_PersonalLife_QA.csv) | [Livermore_PersonalLife_References.csv](../output/Livermore_PersonalLife_References.csv) | [Livermore_PersonalLife_Training.csv](../output/Livermore_PersonalLife_Training.csv) |
| Strategy Development | [Livermore_StrategyDevelopment_QA.csv](../output/Livermore_StrategyDevelopment_QA.csv) | [Livermore_StrategyDevelopment_References.csv](../output/Livermore_StrategyDevelopment_References.csv) | [Livermore_StrategyDevelopment_Training.csv](../output/Livermore_StrategyDevelopment_Training.csv) |
| Timing | [Livermore_Timing_QA.csv](../output/Livermore_Timing_QA.csv) | [Livermore_Timing_References.csv](../output/Livermore_Timing_References.csv) | [Livermore_Timing_Training.csv](../output/Livermore_Timing_Training.csv) |
| Risk Management | [Livermore_RiskManagement_QA.csv](../output/Livermore_RiskManagement_QA.csv) | [Livermore_RiskManagement_References.csv](../output/Livermore_RiskManagement_References.csv) | [Livermore_RiskManagement_Training.csv](../output/Livermore_RiskManagement_Training.csv) |
| Adaptability | [Livermore_Adaptability_QA.csv](../output/Livermore_Adaptability_QA.csv) | [Livermore_Adaptability_References.csv](../output/Livermore_Adaptability_References.csv) | [Livermore_Adaptability_Training.csv](../output/Livermore_Adaptability_Training.csv) |
| Psychology | [Livermore_Psychology_QA.csv](../output/Livermore_Psychology_QA.csv) | [Livermore_Psychology_References.csv](../output/Livermore_Psychology_References.csv) | [Livermore_Psychology_Training.csv](../output/Livermore_Psychology_Training.csv) |

## Preparation and verification

OpenAI Codex assisted with reading the source, selecting themes, writing original passages, comparing the structured records, developing Python checks and editing the results. The working material was the supplied PDF across all 24 chapters. A fresh page-by-page extraction matched the earlier local transcription after whitespace normalization. Earlier QA material informed coverage, vocabulary and checks for omissions. The knowledge documents follow the book’s episodes and arguments. They contain no QA prompts or model targets.

For each passage, the work identified relevant page spans, checked text within those spans and verified the chapter boundaries and printed numbers. Each body passage and overview ends with source locations and an ID. Some passages synthesize multiple locations. The chapter index is on PDF page 7. On every cited page the printed number equals the one-based PDF position. Using another edition may change that mapping.

No dedicated held-out file or split manifest was found. No designated evaluation material, generated evaluation prompts or backtest examples supplied passage text. The comparison uses the six full QA sets. If a team member has already reserved questions outside this project, reconcile those IDs before claiming a blind evaluation.

## Reading the manifest

The UTF-8 JSON root is an array with one object per document. Each object gives the requested bibliographic fields, category, language, counts, verification status and hashes. Its ordered `sections` contain `passages`. A passage holds a stable identifier for this release, a heading, a prose count and one or more `sources`. A null chapter title denotes an untitled chapter. Each source gives both inclusive page ranges and a display citation. The book filename resolves from the project root. Knowledge filenames resolve beside the manifest.

A section is a level-two heading, including Overview. A subsection is a level-three heading. Each overview and each subsection forms one passage. Word counts cover their prose, excluding headings, introductory provenance, interpretation markers, citations and IDs. Numbers with grouped thousands or decimals count once. Internal apostrophes and hyphens stay within words.

## Intended later use with Spring AI and Qdrant

1. In the future Spring Boot application, allow only the six manifest filenames as knowledge input. Exclude this guide, the validation report, QA files, notebook and working files from the retrieval collection.
2. Use the overview or a complete level-three subsection as the initial unit. Retain any interpretation paragraph with the preceding account. Include the category, document title and parent and passage headings in the text presented for embedding. Preserve the narrative attribution when displaying a passage by itself.
3. Carry the document ID, passage ID, book, edition, source filename, chapter, page ranges and source hash as metadata. Keep multiple references together. If a model limit requires a further split, copy the references and parent ID to each child.
4. Later, Spring AI can request embeddings and store vectors with those fields in Qdrant. Semantic retrieval can use the category as an optional filter. Retrieve across categories when a question joins motives, execution and consequences. The language model should cite the retrieved pages, identify inference and say when the available passages do not establish an answer.
5. Keep related episodes together when constructing any evaluation split. Distinguish testing retrieval of known source passages from testing generalization to unfamiliar episodes.

No ingestion, embedding, database connection, application implementation or model training took place. No retrieval quality or model performance has been measured.

## Limits

The corpus is selective and thematic. Page coverage does not imply that every detail has been represented. A single retrospective work cannot supply a complete verified biography or validate trading profitability. The notebook’s modern backtest and external literature were excluded. The source and interpretation checks are AI-assisted. Independent scholarly review remains appropriate, especially for ambiguous chronology, remembered dialogue and attributed motives.
