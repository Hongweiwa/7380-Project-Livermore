from pathlib import Path
import csv
import hashlib
import json
import re
import statistics

OUT = Path(__file__).resolve().parent
SOURCE = OUT / 'Livermore_RiskManagement_QA.csv'
REFERENCE_FILES = sorted(OUT.glob('Livermore_*_References.csv'))
TARGET = OUT / 'Livermore_RiskManagement_Training.csv'
FIELDS = ['questions','answers','labels']

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert REFERENCE_FILES, 'No original references file found'
PROTECTED_FILES = [SOURCE, *REFERENCE_FILES]
original_hashes = {p.name:digest(p) for p in PROTECTED_FILES}
with SOURCE.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f)
    assert reader.fieldnames == FIELDS
    source=list(reader)
assert len(source)==120

# Each edit expands a subject or historical context already present in the source
# question/answer. No principle, outcome, number, or hypothetical status is changed.
clarifications = {
  23: [('Livermore likens the exchange', 'Livermore likens exchanging one old share for multiple new shares')],
  26: [('The premium raised', 'The Cosmopolitan’s premium raised')],
  27: [('Brokers needed fresh money', 'During the 1907 money shortage, brokers needed fresh money')],
  35: [('Hearne added', 'Pat Hearne added')],
  43: [('The chapter recounts', 'Livermore recounts')],
  45: [('his short position in that stock', 'his short position in Tropical Trading')],
  46: [('The two stocks offered', 'Steel and Utah Copper offered')],
  47: [('the company’s industrial, commercial, and financial condition', 'Imperial Steel’s industrial, commercial, and financial condition')],
  52: [('Livermore anticipated a sharp decline', 'During the May 9, 1901 panic, Livermore anticipated a sharp decline')],
  54: [('Livermore correctly expected a bear market', 'In 1906, Livermore correctly expected a bear market')],
  56: [('Livermore believed additional selling', 'During the October 1907 panic, Livermore believed additional selling')],
  57: [('repurchase a large quantity in a market', 'repurchase a large quantity of corn in a market')],
  58: [('a large cotton position', 'a large July cotton position')],
  59: [('Thomas’s bullish reasoning', 'Percy Thomas’s bullish reasoning')],
  60: [('an expensive coat', 'an expensive sable coat')],
  63: [('much of the year’s market', 'much of the 1915 market')],
  64: [('The shock provided', 'The Unrestricted Warfare note provided'), ('while his new cotton purchase', 'while Livermore’s new cotton purchase')],
  65: [('His first coffee commitment', 'Livermore’s first coffee commitment')],
  66: [('Livermore interprets the tip', 'Livermore interprets Wisenstein’s Borneo Tin tip')],
  67: [('Chester declined', 'Chester Motors declined')],
  68: [('his existing short position', 'his existing Tropical Trading short position')],
  69: [('insufficient public demand and expected', 'insufficient public demand for Petroleum Products and expected')],
  70: [('holders had bought extra shares', 'Consolidated Stove holders had bought extra shares')],
  76: [('the reassurance may obstruct an exit', 'an unnamed insider’s reassurance may obstruct an exit')],
  79: [('this hypothetical commitment', 'a hypothetical trade intended to pay an immediate expense')],
  82: [('Black explains', 'Oliver Black explains')],
  86: [('the reserved money', 'the family’s reserved money')],
  87: [('this hypothetical campaign', 'this hypothetical distribution campaign')],
  90: [('Yes, if this hypothetical new decision rests', 'In this hypothetical situation, a new cotton short can fit Livermore’s risk discipline if it rests')],
  105: [('Livermore’s distinction concerns the limits of what experience has prepared a trader to anticipate.', 'Livermore’s distinction between ordinary surprises and previously unimagined hazards concerns the limits of what experience has prepared a trader to anticipate.')],
  107: [('He assumed', 'Livermore assumed')],
  108: [('He does not deny', 'Livermore does not deny')],
  111: [('In the old trader’s story', 'In the story Livermore recounts')],
  113: [('Mrs. Livermore stated a maximum loss', 'Mrs. Livermore stated a maximum loss for her Borneo Tin account')],
  114: [('Livermore calls this an explanation that can discourage', 'Livermore warns that a bear-raid explanation can discourage')],
  115: [('The promoters assumed', 'The Consolidated Stove promoters assumed')],
  118: [('Livermore treats the leaders’ failure', 'Livermore treats former bull-market leaders’ failure')],
  119: [('Buyers treated the lower price', 'Guiana Gold buyers treated the lower price')],
}

end_citation = re.compile(r'\s*\(Chapter [IVX]+, pp?\. \d+(?:–\d+)?\)\s*$')
remaining_citation = re.compile(r'\bchapters?\s+(?:[IVX]+|\d+)\b|\bpp?\.\s*\d|\b(?:PDF|printed)\s+pages?\s*\d', re.I)
training=[]
changes=[]
for i,row in enumerate(source,1):
    base,n=end_citation.subn('',row['answers'])
    assert n==1, f'Unexpected source citation at row {i}'
    answer=base
    for old,new in clarifications.get(i,[]):
        assert answer.count(old)==1, (i,old)
        answer=answer.replace(old,new,1)
    assert not remaining_citation.search(answer), i
    assert not re.search(r'\([^)]*\d[^)]*\)',answer), i
    assert len(answer.split())>=30
    if i in clarifications:
        changes.append(dict(question_id=f'RM{i:03}',edits=[dict(original=a,replacement=b) for a,b in clarifications[i]]))
    training.append(dict(questions=row['questions'],answers=answer,labels=row['labels']))

with TARGET.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=FIELDS,lineterminator='\r\n')
    w.writeheader();w.writerows(training)

raw=TARGET.read_bytes();raw.decode('utf-8',errors='strict')
with TARGET.open(encoding='utf-8',newline='') as f:
    raw_rows=list(csv.reader(f,strict=True))
assert raw_rows[0]==FIELDS and len(raw_rows)==121
assert all(len(row)==3 for row in raw_rows)
with TARGET.open(encoding='utf-8',newline='') as f:
    result=list(csv.DictReader(f))
assert len(result)==120
assert all(all(isinstance(v,str) and v.strip() for v in row.values()) for row in result)
assert [r['questions'] for r in result]==[r['questions'] for r in source]
normalized_questions=[' '.join(re.findall(r'\w+',r['questions'].casefold())) for r in result]
assert len(set(normalized_questions))==120
assert all(r['labels']=='Risk Management' for r in result)
assert result==training
assert all(not remaining_citation.search(r['answers']) for r in result)
# Verify the complete answer transformation, rather than relying on similarity.
for i,(old,new) in enumerate(zip(source,result),1):
    expected=end_citation.sub('',old['answers'])
    for before,after in clarifications.get(i,[]):expected=expected.replace(before,after,1)
    assert new['answers']==expected
    assert ('hypothetical' in old['answers'].lower())==('hypothetical' in new['answers'].lower())
assert {p.name:digest(p) for p in PROTECTED_FILES}==original_hashes

q_lengths=[len(r['questions'].split()) for r in result]
a_lengths=[len(r['answers'].split()) for r in result]
def vocab_tokens(text):
    return re.findall(r"[a-z]+(?:'[a-z]+)*|\d+(?:[.,]\d+)*",text.casefold().replace('’',"'"))
vocabulary={token for r in result for key in ['questions','answers'] for token in vocab_tokens(r[key])}
stats=dict(
    total_question_answer_pairs=len(result),columns=FIELDS,
    average_question_length_words=round(statistics.mean(q_lengths),2),
    average_answer_length_words=round(statistics.mean(a_lengths),2),
    minimum_answer_length_words=min(a_lengths),maximum_answer_length_words=max(a_lengths),
    total_unique_vocabulary_size=len(vocabulary),duplicate_questions=120-len(set(normalized_questions)),
    word_length_definition='Whitespace-delimited words; answer citations excluded.',
    vocabulary_definition='Unique lowercase tokens from questions and answers only; apostrophes normalized, alphabetic words and numbers retained, hyphens and other punctuation separated; labels excluded.',
    source_citations_removed=120,source_citations_remaining=0,missing_values=0,
    answers_with_subject_or_context_clarifications=len(clarifications),
    answers_unchanged_except_citation_removal=120-len(clarifications),
    question_text_and_order_preserved=True,all_labels_correct=True,
    meaning_preservation='Manual review of source and revised answers; Python verifies each output equals citation removal plus only the listed subject/context expansions. This structural test is not an independent semantic evaluation.',
    original_files_unchanged=True,original_file_hashes=original_hashes,
    training_file_sha256=digest(TARGET),validation='passed',clarifications=changes)
(OUT/'Livermore_RiskManagement_Training_Statistics.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in stats.items() if k not in ['clarifications','original_file_hashes']},ensure_ascii=False,indent=2))
