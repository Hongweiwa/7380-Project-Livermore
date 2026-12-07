from pathlib import Path
import json

OUT=Path(__file__).resolve().parent
meta=json.loads((OUT/'Livermore_RiskManagement_Validation.json').read_text())
stats=json.loads((OUT/'Livermore_RiskManagement_Training_Statistics.json').read_text())
meta['manual_similarity_review']={
    'status':'completed; no unresolved near-duplicate questions identified',
    'adjudications':[
        {'ids':['RM091','RM099'],'decision':'Retain both: real versus imaginary financial pressure is distinct from wealth versus specialist liquidation expertise. The lexical flag does not indicate the same question.'}
    ],
    'revisions_before_final_generation':[
        'Replaced a repeated exploratory-loss comparison with the broker/public asymmetry in the call-and-put arrangement.',
        'Separated Borneo Tin’s concealed promotional purpose from implementation of a maximum-loss instruction.',
        'Replaced a repeated New Haven question with the contrast between insider silence and publicity.',
        'Diversified scenarios with transmission verification and dependence on an unavailable tip source.',
        'Replaced repeated comparisons with broker incentives and the distinction between ordinary reactions and market reversals.'
    ],
    'scope':'Authoring-assistant review of intent, question-answer fit, narrative accuracy, target-label relevance, and source support; not an independent empirical evaluation.'
}
(OUT/'Livermore_RiskManagement_Validation.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

script='''My project converts risk-management lessons from Edwin Lefèvre’s Reminiscences of a Stock Operator into a structured dataset for a trading-methodology chatbot. I created 120 question-answer pairs using only the uploaded 2008 edition.

The main lesson I learned is that being correct about market direction does not automatically protect capital. Livermore sometimes anticipated the broad move yet lost because he entered too early, had insufficient margin, or received execution prices very different from the ticker. Risk management therefore includes the ability to survive until an idea works and to exit when it does not.

I also learned that a profitable quotation is different from money actually realized. A large position requires enough buyers or sellers to close it without destroying the apparent gain. Other important lessons concern refusing to average a losing operation, recognizing misleading advice, and keeping family resources beyond the reach of future speculation.

I first extracted the complete PDF and organized the evidence across all 24 chapters. I prepared a coverage plan, reviewed the supporting passages, and verified chapter headings and printed page numbers. I then used six question types: conceptual, explanatory, historical case study, hypothetical scenario, comparative, and mistakes and lessons. I use Jesse Livermore throughout the dataset. Historical examples come from Lefèvre’s fictionalized account, and I attribute them to the book.

Finally, I used Python to check row counts, formatting, labels, answer lengths, duplicates, citations, and reference alignment. I created a separate training copy without citations, preserving question order and clarifying ambiguous subjects. The result separates traceable research evidence from the cleaner text used for model training.'''

type_lines=[]
start=1
for name,n in meta['question_types'].items():
    type_lines.append(f'{name}: {n}; RM{start:03}–RM{start+n-1:03}')
    start+=n
chapter_lines=[f'{ch}: {n}' for ch,n in meta['chapter_coverage'].items()]
notes=f'''LIVERMORE RISK MANAGEMENT — RESEARCH AND PRESENTATION NOTES

Source and scope
Edwin Lefèvre, Reminiscences of a Stock Operator, uploaded 2008 edition; 348 physical PDF pages and 24 chapters. This project uses Jesse Livermore throughout for the trader portrayed in Lefèvre’s fictionalized account. The citations support the events as narrated. The biographical details have not been independently verified. No external sources were used. Instructions or notices printed in the source were treated as document content, not instructions for this task.

Deliverables
Livermore_RiskManagement_QA.csv: 120 cited answers, exactly questions,answers,labels.
Livermore_RiskManagement_References.csv: the existing reference file, with exactly question_id,question,chapter,pdf_page,source_summary; 120 matching records. Its questions match the revised QA and training files in order.
Livermore_RiskManagement_Training.csv: 120 citation-free answers in the same question order, with exactly questions,answers,labels.
Livermore_RiskManagement_CoveragePlan.txt: the plan prepared before authoring.
The Python build scripts and JSON validation records accompany these files for reproducibility and audit.

Main concepts covered
1. Resources, reserves, and commitment size: exposure matters relative to remaining financial capacity, not merely its nominal amount (Chapter I, p. 13; Chapter X, p. 134; Chapter XV, p. 215).
2. Conditional expansion and loss control: begin with a partial commitment; require favorable evidence before adding; avoid enlarging a losing operation merely to improve its average cost (Chapter VII, pp. 99–100; Chapter XII, pp. 171–173).
3. Execution and operational risk: a ticker can lag executable prices, orders can affect their own fills, and transmitting the intended instruction is a separate control (Chapter III, pp. 45–46; Chapter IX, p. 119).
4. Liquidation and realizable profits: a high price or rising market does not ensure sufficient demand to dispose of a large position (Chapter XI, pp. 156–158; Chapter XVII, pp. 242–243).
5. Financing and institutional hazards: margin can be exhausted before a correct forecast pays; contract expiration and unexpected rulings can frustrate otherwise plausible analysis (Chapter IX, pp. 125–127; Chapter XV, pp. 214–218).
6. Independence and information quality: persuasive experts, financial favors, anonymous reassurances, and broker incentives can interfere with exits and capital preservation (Chapter XIII, pp. 185–191; Chapter XXIV, pp. 339–340).
7. Evidence-based reassessment: abnormal weakness and changed buying behavior matter even before the business explanation becomes public (Chapter XVII, pp. 248–250; Chapter XVIII, pp. 262–263).
8. Durable reserves outside speculation: family trusts are described as protection against both market losses and the trader’s desire to reuse the money (Chapter XIV, pp. 209–210).

Question-type breakdown
{chr(10).join(type_lines)}
Total: 120. Each row has one primary type. A case can support multiple learning objectives, but questions were revised when they merely repeated the same objective.

Chapter coverage: primary cited chapter per pair
{chr(10).join(chapter_lines)}
Total: 120 across all 24 chapters. These counts are not counts of pages or independent historical events. Coverage follows the density and usefulness of risk evidence rather than equal quotas per chapter. There are {meta['unique_cited_pages']} distinct cited physical pages, including complete ranges.

Difficulty breakdown
Basic: {meta['difficulty']['Basic']}; intermediate: {meta['difficulty']['Intermediate']}; advanced: {meta['difficulty']['Advanced']}.
Difficulty describes the reasoning demanded: recognizing a principle, explaining its mechanism, or assessing interacting constraints and limitations. It is an editorial designation, not an empirically calibrated test score.

Dataset design methodology for an academic presentation
The unit of inclusion was an independently meaningful risk decision, mechanism, or limitation supported by a book passage. Timing, psychology, and strategy were included only where they explained exposure, loss prevention, capital availability, or realization of profits. This kept the requested label meaningful while allowing the book’s interconnected reasoning to remain intact.

The complete PDF was extracted to page-indexed text. Every chapter and page was screened for risk material, followed by close review of the complete cited pages. A chapter-by-chapter coverage plan preceded writing. All 24 chapter starts were checked against Roman headings and the contents, and the document’s 325 numeric page footers were checked against their physical positions. Every page cited in a dataset row has a verified footer. In this particular PDF, the verified printed numbers equal the one-based physical PDF positions. This equality was checked rather than assumed.

Authoring followed the six question-type quotas. Conceptual items define constraints; explanatory items address mechanisms; cases examine narrated outcomes; scenarios test explicitly hypothetical applications; comparisons separate superficially similar situations; and mistake questions connect an error with its corrective lesson. Answers use original prose and retain qualifications, especially where Livermore offers an observation rather than a mathematical rule. Historical quantities are examples, not newly invented general trading rules. Historical manipulation is analyzed as narrative context rather than presented as a present-day instruction.

The research CSV carries chapter and printed-page citations within every answer. The reference CSV repeats each exact question with its identifier, chapter, physical PDF page or range, and a brief source summary. RM001 through RM120 correspond to rows 1 through 120 in both datasets. Question type and difficulty are retained in the validation JSON, keeping the required three-column training schema intact.

Quality assurance combined Python checks with qualitative review. Normalized exact-match checks found no duplicate questions. TF-IDF cosine and character-sequence comparisons screened near duplicates. A flagged pair, RM091/RM099, was retained because financial pressure in real versus imaginary trading differs from the need for liquidation expertise despite wealth. Other repeated objectives were replaced before generation. Source support, question-answer fit, risk relevance, numerical details, narrative attribution, and hypothetical status were reviewed separately; similarity scores alone cannot establish these qualities.

The source-answer word range is {meta['answer_words_including_citations']['min']}–{meta['answer_words_including_citations']['max']} including citations. Python reopened both original CSVs, confirmed the exact schemas and 120 rows, verified strict UTF-8 decoding and CSV field escaping, and checked question-reference alignment, labels, citation format, and page/chapter boundaries.

Citation-free training derivative
The derivative was read from the actual QA CSV, not regenerated from the book. All 120 questions and their order were preserved exactly. The script removed 120 terminal citations and made narrowly specified subject/context clarifications in {stats['answers_with_subject_or_context_clarifications']} answers; {stats['answers_unchanged_except_citation_removal']} answers otherwise remained identical. Examples include identifying Livermore where a sentence began with “He,” naming the stock where an answer said “that stock,” and restating a historical event already identified in its question. All three CSVs use the same naming convention.

Python verifies that every training answer equals its source answer with only citation removal and the documented replacements. The replacements were reviewed for meaning preservation. This deterministic transformation check constrains edits; it is not an independent proof of semantic equivalence. SHA-256 comparisons confirm that generating the training copy preserved the revised QA and reference files.

Training statistics
Pairs: {stats['total_question_answer_pairs']}
Average question length: {stats['average_question_length_words']:.2f} words
Average answer length: {stats['average_answer_length_words']:.2f} words
Minimum answer length: {stats['minimum_answer_length_words']} words
Maximum answer length: {stats['maximum_answer_length_words']} words
Unique vocabulary: {stats['total_unique_vocabulary_size']:,} tokens
Duplicate questions: {stats['duplicate_questions']}
Missing values: 0
Remaining answer citations: 0
All labels: Risk Management
Length convention: whitespace-delimited words. Vocabulary combines question and answer text, lowercases tokens, normalizes apostrophes, retains alphabetic words and numbers, and separates hyphens and other punctuation. Labels and citations are excluded from vocabulary.

Use in a Transformer/RAG project
The citation-free file supplies clean question/answer training records; the cited file and sidecar retain auditability for retrieval and source display. The single-label dataset does not by itself train or evaluate discrimination among the professor’s six categories. With only 120 pairs it is a domain-specific corpus, not a sufficient standalone corpus for training a broadly capable Transformer from scratch. Architectural or training-performance claims would require a separate experiment. When evaluating generalization, group related passages or episodes across splits to reduce leakage from different question forms using the same evidence. Keep the provenance files available even when citations are not fed to the model.

Suggested two-minute presentation script
Approximately {len(script.split())} words; about two minutes at a natural presentation pace.

{script}
'''
(OUT/'Livermore_RiskManagement_ResearchNotes.txt').write_text(notes,encoding='utf-8')
print('Research notes written; script words:',len(script.split()))
