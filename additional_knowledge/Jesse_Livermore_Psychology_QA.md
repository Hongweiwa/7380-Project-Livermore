# Jesse Livermore — Psychology Q&A Dataset

**1,192 individually cited question–answer pairs for a RAG knowledge base**
Prepared for: GenAI course project — Jesse Livermore trading chatbot (Psychology label)
Compiled: December 2026

## 1. Scope

Psychology only: how Livermore thought and felt about markets, risk, money, people, success and failure, luck, fate and the unexpected, ambition, loyalty, stress and life itself — plus documented episodes from his personal life and final years that bear on his state of mind. Trading mechanics appear only where they reveal a psychological principle (patience, fear, discipline, self-knowledge).

## 2. How to read an entry

Every entry has a **Q**, an **A**, a *Source* line (author, title, date, chapter or section, link) and a *Theme* tag. Entries are self-contained, so each one can be chunked and embedded on its own.\n\n**Chunking for RAG.** Each Q&A is its own `###` block — split on `###` headings (e.g., a Markdown header splitter) so one entry becomes one chunk. Avoid fixed-size splitting, which can cut an entry in half and separate an answer from its source. A JSONL version with the same entries and metadata (id, theme, part, source, URLs) accompanies this file.

**Naming convention.** In entries citing *Reminiscences of a Stock Operator*, "Livermore" means the book's narrator, Larry Livingston — Edwin Lefèvre's thinly veiled portrait of Livermore (the book is dedicated "To Jesse Lauriston Livermore"). Read these as Livermore's views as reported through Lefèvre. Other people in the book also carry pseudonyms (e.g., "Percy Thomas," "Dan Williamson," "Ed Harding").

## 3. Sources

| Short name | Full source | What it is | Access |
|---|---|---|---|
| *Reminiscences* | Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923) | Roman à clef based on Livermore's life up to the early 1920s | Public domain in the US — Project Gutenberg eBook #60979: https://www.gutenberg.org/ebooks/60979 |
| *How to Trade in Stocks* | Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), with a preface by Edward Jerome Dies | Livermore's only book, written in his own voice | Library record: https://openlibrary.org/works/OL5750694W |
| Wikipedia | "Jesse Livermore," English Wikipedia (accessed Dec. 2026) | Encyclopedia article; each entry also names the source Wikipedia cites (NYT archives, Business Insider, Forbes, Smitten, Rubython, Omaha World-Herald, GuruFocus, K. Fisher) | https://en.wikipedia.org/wiki/Jesse_Livermore |
| TIME 1940 | "Business: Boy Plunger," *TIME*, Dec. 9, 1940 | Contemporary profile published days after his death | https://time.com/archive/6764404/business-boy-plunger/ |
| Wyckoff | Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* — articles based on Wyckoff's interviews with Livermore, first published in *The Magazine of Wall Street* in the 1920s | Period profile of Livermore's habits and rules (paraphrased) | Read via an e-book reprint; Goodreads record: https://www.goodreads.com/book/show/15895233 |
| TIME 1925 | "Business: Nevermore?," *TIME*, June 1, 1925 | Contemporary news item | https://content.time.com/time/magazine/article/0,9171,751361,00.html |

## 4. Verification notes — read before presenting

- **Checked word for word:** *Reminiscences* Chapters I–IV, the first part of Chapter V and the Williamson section of Chapter XIII; all of *How to Trade in Stocks* (preface plus Chapters I–IX, from a scan of the 1940 first edition); the Wikipedia article; both TIME articles. Many passages from later *Reminiscences* chapters were also checked word for word against verbatim e-book highlights and the chapter text.
- **Chapter pinpoints for the other *Reminiscences* chapters** were assigned from chapter-indexed quotations and published chapter summaries (Wiley Online Library). Entries in "Additional passages (chapter not pinpointed)" quote or paraphrase text that can be found by searching the Gutenberg edition, but no chapter was assigned.
- **Quotations:** short quotations come only from the public-domain *Reminiscences*. Everything from *How to Trade in Stocks*, Wikipedia and TIME is paraphrased.
- **Conflicting accounts are flagged, not resolved** (see Part 4): what triggered the 1906 Union Pacific short (a hunch vs. Thomas W. Lawson's direction); whether 1934 was his third or fourth bankruptcy; the Great Neck sale price ($222,000 vs. $169,000); how long he waited before buying Bethlehem Steel in 1915 (two, three or six weeks); the 1929 outcome (about $100 million in profit vs. TIME's claim the crash "smashed him"); and his boyhood school feat (three years of arithmetic in one vs. four years of mathematics in one).
- **Sensitive content:** his depression and his death by suicide in 1940 are covered factually and without method details. If the chatbot is deployed, give it safe-messaging behaviour — for example, offering support resources when a user expresses personal distress.

## 5. Contents

| Part | Entries |
|---|---|
| Part 1 · *Reminiscences of a Stock Operator* (24 chapters) | 692 |
| Part 2 · *How to Trade in Stocks* (Preface + 9 chapters) | 235 |
| Part 3 · Life, habits, relationships, money & final years | 118 |
| Part 4 · Cross-source synthesis | 147 |

### Theme index

| Theme | Entries |
|---|---|
| Hope, fear, greed & emotional control | 115 |
| Patience, timing & sitting tight | 59 |
| Independence, tips & self-reliance | 86 |
| Ego, vanity, pride & humility | 59 |
| Mistakes, losses & learning from them | 66 |
| Discipline, rules & self-control | 167 |
| Crowd psychology & human nature | 123 |
| Intuition, hunches & the subconscious | 40 |
| Money, spending & wealth | 35 |
| Relationships, loyalty & personal life | 49 |
| Resilience, bankruptcy & comebacks | 38 |
| Stress, mental health & final years | 18 |
| Luck, fate, chance & the unexpected | 31 |
| Ethics, fairness & views on manipulation | 37 |
| Character, temperament & habits of mind | 105 |
| Study, self-knowledge & mental models | 164 |


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter I

### Q1. How did Livermore first relate to stock quotations as a boy?

**A:** As a quotation-board boy he saw quotations not as dollar prices of companies but simply as numbers that were always changing. The changes themselves absorbed him; why they changed did not interest him at first.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q2. Which mental gifts did Livermore credit for his early feel for markets?

**A:** He was quick at figures, had done three years of arithmetic in one at school, excelled at mental arithmetic, and had a strong memory for figures, letting him recall how prices behaved just before they rose or fell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q3. How did Livermore teach himself to anticipate price movements at fourteen?

**A:** After taking hundreds of mental observations, he noticed that prices showed recurring "habits," treated past performances as precedents, and tested today's behaviour against earlier days until he could anticipate moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q4. What early lesson about human nature in markets did Livermore say he never forgot?

**A:** That there is nothing new in Wall Street: speculation is "as old as the hills," and whatever happens in the market today has happened before and will happen again.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q5. What does Livermore mean by "capitalizing experience"?

**A:** He said he remembered when and how past market events happened, and that remembering in this way was his method of turning experience into usable knowledge.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q6. What was the purpose of the little notebook Livermore kept as a teenager?

**A:** It was a record of his hits and misses. Next to predicting moves, what interested him most was verifying whether he had observed accurately — in other words, whether he was right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q7. Why did Livermore refuse to keep a record of imaginary trades?

**A:** He contrasted his notebook with the imaginary-transaction records people keep to make or lose paper millions without consequence; his aim was to test the accuracy of his observations, not to fantasize.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q8. How did Livermore view the reasons behind price moves?

**A:** He believed the tape does not explain itself. The reason for a move might surface days, weeks or months later, but a trader's business with the tape is now — the reason can wait, while action cannot.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q9. What does the "Hollow Tube" example in Chapter I teach about Livermore's thinking?

**A:** The stock fell three points while the market rallied, and days later the directors passed the dividend. He used it to show that price behaviour often reveals what insiders know before the explanation becomes public.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q10. Did young Livermore like chatting at work?

**A:** He made friends with other employees but said an active market kept him too busy for much talking between ten and three, adding that he did not care for talking during business hours anyway.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q11. How long did Livermore keep his first memorandum book, and how did he use it?

**A:** About six months. Instead of going home after work he jotted figures and studied price changes, looking for repetitions and parallels — learning to read the tape without realizing it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q12. How reliable did Livermore consider the tape as a youth?

**A:** He called the tape a telescope on the battle between buyers and sellers and said it could be depended upon in about seven out of ten cases.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q13. Why did Livermore join a fellow office boy's tip for his first trade?

**A:** He was not interested in doubling his money; he was interested in the claim that Burlington would rise. His notebook showed the stock acting as it usually did before advancing, so the trade became a test of his own method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q14. What principle about theory and practice drove Livermore's first trade?

**A:** He reasoned that if his figuring did not work in practice, there was nothing in the theory worth anyone's interest — real results had to validate his ideas.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q15. Had Livermore gambled before his first trade?

**A:** No. He said he had never bought or sold anything before and had never gambled with the other boys; the Burlington trade was simply a test of his hobby's accuracy.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q16. How much did Livermore make on his first trade, and what did it mean to him?

**A:** He made a profit of $3.12 on a jointly funded Burlington purchase. It confirmed his observations worked and led him to start speculating on his own.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q17. How did Livermore describe his trading approach in the bucket shops?

**A:** He was playing a system, not a favourite stock or personal opinions; buying or selling made no difference to him, and all he knew was the arithmetic of it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q18. How did Livermore's family react when he gave up his job to trade?

**A:** His folks objected, but they could not say much once they saw how much more he was making than an office boy's wage.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q19. How did Livermore's mother react when he showed her his first $1,000?

**A:** When he laid the cash in front of her at fifteen, she was greatly upset, wanted it put in a savings bank away from temptation, could hardly believe it was real money, and worried and fretted about it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q20. What did Livermore say was "all the fun there is" in speculation?

**A:** Being right by using your head. At fifteen he thought of nothing except proving that his figuring was correct.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q21. How did Livermore think about trading bigger size when he was right?

**A:** To him, more margin simply meant being right more emphatically: if he was right with ten shares, he would be ten times more right with a hundred. He denied it required more courage.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q22. Why did Livermore say risking ten dollars can be braver than risking a million?

**A:** He argued courage depends on what is at stake relative to what is left: risking your only ten dollars takes more bravery than risking a million when another million is safely put away.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q23. Why did Livermore call his trading a "one-man business"?

**A:** Prices went his way or against him without help from friends or partners, and nobody could stop them out of kindness, so he saw no reason to discuss his business — it was his head doing the work.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q24. When did Livermore begin "playing a lone hand"?

**A:** In his bucket-shop days. He had no following, kept his business to himself, and said his business had always been a one-man affair — which is why he always played a lone hand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q25. How did Livermore get the nickname "Boy Plunger" in Reminiscences?

**A:** The bucket shops, sore at being beaten by him, began refusing his margin money and calling him the Boy Plunger.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q26. What tactics did Livermore use when bucket shops tried to shut him out?

**A:** He kept changing shops, gave fictitious names, began with small trades, and when suspected he sometimes lost on purpose at first before taking a bigger profit from them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q27. How did Livermore show humour when a bucket shop tried to identify him?

**A:** When the head office asked what the trader looked like, he told the manager to say he was a short fat man with dark hair and a bushy beard. The manager described him truthfully and was ordered to send him away.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q28. How did being frozen out by the bucket-shop branches affect Livermore?

**A:** He found that some clerks made remarks at him even when he only came in to look at quotations, and his attempt to spread visits across branches failed until only one big firm would take his business.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q29. How did Livermore regard the Cosmopolitan's special margin and premium rules for him?

**A:** He felt the premium hit "below the belt": a stock could rise more than a point after he bought and he would still lose, and the three-point margin cut his trading capacity by two-thirds — yet he accepted the terms because it was his only outlet.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q30. How did Livermore cope with the handicaps imposed by the Cosmopolitan?

**A:** He kept trading as much as they allowed, sometimes carrying 5,000 shares, and remained a winner on balance despite terms he said should have beaten anybody.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q31. What did Livermore feel during the Sugar short at the Cosmopolitan?

**A:** Short 3,500 shares, he grew uncomfortable with the way Sugar was "hesitating." Even as it hit the day's low he felt more uncertain rather than more confident, sensing something was wrong without being able to spot it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q32. How did Livermore describe his need to know why he acted?

**A:** He said he did not like to do things blindly and, even as a child, had to know why he should do something. In the Sugar episode he had no definite reason, yet was so uncomfortable he could not stand staying in.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q33. What did Livermore do when he sensed a trap during the Sugar trade?

**A:** He gave his seat at the ticker to a friend, stood at the counter with his tickets hidden, and when the clerk turned to listen to the telegraph he slapped the tickets down and shouted to close Sugar at the last price, 103.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q34. How did the Sugar hunch turn out?

**A:** Just after he closed at 103, Sugar printed 108 — a manipulated run-up that wiped out the other shorts. Livermore laughed and told the clerk the trick had not worked that time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q35. What did Livermore observe about how suspicion spreads among bucket-shop customers?

**A:** When he shouted at the clerk, everyone looked over, because a run on a bucket shop could start like a run on a bank: if one customer got suspicious, the others followed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q36. What did Livermore conclude about the Cosmopolitan after the Sugar episode?

**A:** He concluded it was a put-up job: with enough customer margin at stake, the shop could have its brokers push the price far enough to wipe out the shorts — what newspapers then called a bucket-shop drive.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q37. How did Livermore and his mother differ over his $10,000 at age twenty?

**A:** She thought it was a fortune and urged him to be satisfied and go into a regular business; he struggled to convince her he was making money by figuring rather than gambling, and all he could see was more margin.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q38. What does Livermore's remark about the operator who "died poor and obscure" reveal?

**A:** He noted that a man who would once have received a front-page column got two lines on the fifth page when he died — an observation on how fleeting Wall Street fame and fortune can be.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q39. What did Livermore imagine about playing tips before his first trade?

**A:** He thought only wealthy old customers could play tips, imagining it cost hundreds or thousands of dollars — like owning a private carriage with a coachman in a silk hat.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q40. What does Livermore's habit of predicting, recording and checking reveal about his psychology?

**A:** It shows an early commitment to feedback: he wrote down what a stock ought to do, then checked it against the tape, valuing accuracy and self-correction over excitement.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q41. How did Livermore treat price changes he could not explain as a boy?

**A:** He did not need an explanation. He said he did not know or care why prices changed; it was enough to see that they did and to study how they changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q42. How did Livermore respond after the bucket shop's Sugar trick failed?

**A:** He laughed and called over to the clerk that it had not worked that time — a moment of self-satisfaction at having outwitted a crooked house.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q43. Did Livermore consider bucket shops honest businesses?

**A:** He described them as tremendously profitable even when run "straight," because thin margins let small fluctuations wipe out customers, and he recounted how they sometimes manipulated prices to wipe customers out deliberately.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q44. What did Livermore think of customers who traded on three-quarter-point margins?

**A:** He noted that it takes very little reaction to wipe out such a thin margin, which is why the bucket-shop business was so profitable for the house.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q45. Why did young Livermore have no following of other traders?

**A:** He kept his business to himself; he saw no need to tell anyone, since his results depended on his own head alone.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q46. How did Livermore explain escaping the Cosmopolitan's double-cross?

**A:** He said he escaped because of one of his hunches — an unexplained discomfort that made him close his position just before the shop's rigged run-up.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q47. What does the alias "Edward Robinson, of Cambridge" episode show about Livermore's temperament?

**A:** It shows his persistence and playfulness: banned from branches, he kept trying new locations under false names, joking with managers even as he was being thrown out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q48. What did Livermore mean by saying he "carried the dope sheets" in his mind?

**A:** Like a racing handicapper, he memorized how stocks had "run" before and expected them to run on form, using remembered past performances as his only guide.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q49. What did Livermore note about bucket shops in boiling bull markets?

**A:** In the smaller shops, when all customers were bulls and right, the shops could be hard hit — so they deducted extra commissions to shrink customers' room to win.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q50. How did the bucket shops view a customer who kept winning?

**A:** They found him too expensive and told him to take his business elsewhere and stop interfering with the owners' dividends.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q51. Did playing a "lone hand" mean Livermore had no friends?

**A:** No. He said he had friends, of course, but that his business had always been a one-man affair — friendship and trading decisions were kept separate.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q52. What did Livermore joke about the suspicion in small bucket shops?

**A:** In the smaller shops, he said, a man trading twenty shares at a time was suspected of being John W. Gates in disguise or J. P. Morgan travelling incognito.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q53. How did Livermore see his own standing at the Cosmopolitan bucket shop?

**A:** He believed he was its heaviest steady customer and said he really thought he was the only man they were afraid of.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter II

### Q54. Why did Livermore leave the bucket shops for New York at twenty-one?

**A:** After the Cosmopolitan tried to beat him by foul means and hinted it did not want his business, he decided to trade with a New York Stock Exchange member, close to the original source of prices, bringing $2,500.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q55. What did Livermore say actually beat him in his early losses?

**A:** Not his system, which won more often than it lost, but "not having brains enough to stick to my own game" — playing only when he was satisfied that precedents favoured his play.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q56. What did Livermore mean by "there is a time for all things, but I didn't know it"?

**A:** He meant his early losses came from trading when conditions did not justify it; he had not yet learned that some periods call for action and others for waiting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q57. What is the "Wall Street fool" according to Livermore?

**A:** Besides the plain fool who is wrong everywhere, there is the Wall Street fool, who thinks he must trade all the time — even though no one can always have adequate reasons or knowledge to trade intelligently every day.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q58. How did the craving for excitement affect young Livermore?

**A:** He admitted that with the big board staring at him, the ticker running, and people's tickets turning to cash or waste paper, he let the craving for excitement get the better of his judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q59. Why do even professionals lose by trading constantly, according to Livermore?

**A:** He said the desire for constant action regardless of conditions causes many losses even among professionals who feel they must take home money every day, as though they were earning regular wages.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q60. What lesson did Livermore later apply in 1915 that he lacked as a youth?

**A:** In 1915, broke and trying to recover, he waited two long weeks and watched a stock he was very bullish on rise thirty points before he felt it was safe to buy. He had to be right, so he waited.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q61. What did Livermore mean by "expensive enemies within himself"?

**A:** He said a stock operator has to fight a lot of costly inner enemies — his own impulses and weaknesses — and admitted he let the bucket shops take back most of his winnings "with my eyes wide open."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q62. How did looking young affect Livermore's early career?

**A:** He said his youthful looks were a handicap because many tried to take advantage of him, but it also compelled him to fight for his own.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q63. How did others explain Livermore's early winning streak?

**A:** Bucket-shop men, seeing what a kid he was, assumed he was "a fool for luck" and that luck was the only reason he beat them so often.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q64. What did Livermore say was the real cause of his going broke at Fullerton's?

**A:** His remarkable success in the bucket shops. His tape-reading system worked only where he bet on printed fluctuations with instant fills; in a real brokerage, delays and his own order size made the same method fail.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q65. Did Livermore blame playing "legitimately" for his New York losses?

**A:** No. He said he lost not because he was now trading legitimately, but because he was playing ignorantly — the game was altogether different and he did not yet know it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q66. How did Livermore assess his own knowledge after losing in New York?

**A:** He admitted he did not know the game of stock speculation; he knew an important part of it, but if he lost with all his skill, he wondered what chance a green outsider had.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q67. How did Livermore feel when his system suddenly stopped working?

**A:** He realized something was wrong but could not spot the trouble; his system worked beautifully at times and then produced "one swat after another." He noted that at twenty-two nobody knows much of anything.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q68. Was Livermore too proud to look for his own faults at twenty-two?

**A:** He said it was not that he was so stuck on himself that he did not want to know where he was at fault, but that at that age nobody knows much.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q69. How did Livermore view himself after going flat broke in New York?

**A:** Though a kid away from home and in debt, he believed there was nothing wrong with him — only with his play.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q70. What was Livermore's attitude toward losing his temper over the market?

**A:** He said he never lost his temper over the stock market and never argued with the tape, because getting sore at the market does not get you anywhere.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q71. How quickly did Livermore try to resume trading after going broke at Fullerton's?

**A:** He was so anxious to resume that he did not lose a minute; he went straight to A. R. Fullerton and asked to borrow $500.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q72. Why did Livermore refuse a credit from Fullerton and ask for cash instead?

**A:** He already owed the firm money and did not want more credit there; he wanted $500 so he could go make a stake in the bucket shops, a game he knew he could beat.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q73. Why did Livermore return to bucket shops after losing in New York?

**A:** He was not sure he could yet beat the game in a regular brokerage, but he was sure he could take money from the bucket shops; he also had a notion where he had gone wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q74. How did Livermore plan to trade in the St. Louis bucket shops?

**A:** He intended to "play dead safe — carefully and conservatively," his main fear being that someone would recognize the Boy Trader and give him away.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q75. How did Livermore act to avoid detection at Dolan's in St. Louis?

**A:** He posed as a boastful boy, asked naive questions, gave the name Horace Kent, and chose a large crowded room where he hoped to go unnoticed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q76. How did Livermore react when Dolan unmasked him?

**A:** He knew the game was up and his last hope vanished; he listened as Dolan explained that his three hundred "suckers" fed him, and left with his $2,800 profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q77. What did Dolan's speech reveal about bucket-shop economics?

**A:** Dolan pointed to three hundred customers he called suckers who fed him and his family, and said that Livermore made more in two days than he took from all of them in two weeks — so he could not allow him to trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q78. How did Livermore respond when Teller's St. Louis shop refused him outright?

**A:** He saw no sense in getting mad or arguing, so he paid his hotel bill and took the first train back to New York — though he called it tough.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q79. How did Livermore describe his drive to understand why he was losing?

**A:** He compared himself to a crossword-puzzle fan who is not satisfied until he gets the solution; he certainly wanted to solve his puzzle.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q80. How did Livermore plan to get even with Teller?

**A:** He told McDevitt the only way to hit such "short sports" was through their pocketbook, and he later took money from Teller's Hoboken shop.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q81. How did Livermore time his Saturday trade at Teller's Hoboken shop?

**A:** He expected traders to hammer the most popular stocks after a weak bank statement, sold short shortly before noon, and covered just before the usual last-minute rally — a planned exploitation of predictable behaviour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q82. How did Livermore behave when Teller's man tried to bar him again?

**A:** He insisted on his money first, then calmly reminded the man that this was not St. Louis; when the man changed his tune and begged, Livermore promised to go easy.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q83. Why didn't Livermore try to close down Teller's Hoboken shop?

**A:** He felt he had already got some money out of them for how they treated him in St. Louis, and saw no sense in getting hot or trying to close them up.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q84. How did Livermore use McDevitt at the Hoboken shop?

**A:** He had McDevitt trade in small lots to become a regular, then signalled him to plunge when Livermore saw a break coming — earning $2,800 on one day.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q85. How did Livermore later view the bucket shops' refusal to take his business?

**A:** He said that if they had not refused him he would never have stopped trading with them — and then he would never have learned there was much more to speculation than playing for a few points.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q86. What advantage did Livermore see in the old bucket shops' automatic margin wipeouts?

**A:** He said the automatic closing of a trade when margin ran out acted as the best kind of stop-loss: you could not lose more than you put up, and there was no danger of bad order execution.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q87. What does Livermore's admission "I didn't have much to unlearn" mean?

**A:** After St. Louis he concluded he did not need to abandon everything, only to grasp the one fact that stock speculation involved far more than he had realized before Fullerton's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q88. How did bucket shops limit customers in obviously one-sided situations?

**A:** He recalled that before the 1900 election, when McKinley's win seemed certain and stocks were sure to rise, no bucket shop in the land let customers buy stocks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q89. How did Livermore regard the fairness of bucket-shop profit limits?

**A:** He explained that New York shops limited profits on volatile stocks to two points because otherwise the customer stood to lose one dollar and make ten — showing how the house rigged the odds.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q90. Why did Livermore want to trade in New York rather than a Boston branch office?

**A:** Boston quotations had to be telegraphed; he wanted to be close to the original source of prices.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q91. Why did Livermore leave his first New York brokerage so quickly?

**A:** He said he was not there long because he did not like one of the partners, and moved to A. R. Fullerton & Co.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q92. What was Livermore's first priority when choosing a New York broker?

**A:** Finding a place where he would not have to worry about getting a square deal — and where the only limit on his trading would be the size of his stake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q93. How did Livermore feel about his small stake on arriving in New York?

**A:** He admitted it was not much, but said he did not expect it to stay little forever.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q94. What irony did Livermore note about the kindness of Fullerton's partners?

**A:** He said they were so kind to him that after six months of active trading he had lost everything and owed them money — noting dryly that his commissions "amounted to something."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q95. How did Livermore weigh whether to start small or plunge at Teller's St. Louis shop?

**A:** Expecting to be recognized quickly, he debated beginning moderately versus making one big play on the first day, and decided to scatter small trades first — before Teller barred him anyway.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q96. How did Livermore respond to hearsay that Teller had opened a shop in Hoboken?

**A:** He called it "only hearsay" and asked McDevitt to find out positively whether it was running and how heavily it would let a man trade before acting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q97. How did Livermore disarm the manager of Teller's Hoboken shop?

**A:** He pretended to prefer betting on horses — saying the track offered better odds — and let the manager talk him into stocks, placing his real orders only at the moment he had planned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q98. How did Livermore reason about the risk of not being paid at Hoboken?

**A:** He judged Teller would not welsh while the office was doing good business — and if he did, the best move was to take all the cash on hand at once, which he did.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q99. What did Livermore conclude when Teller's St. Louis man showed up in Hoboken?

**A:** That the manager had reported his winnings to headquarters, observing simply that "crooks don't trust anybody."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter III

### Q100. What did Livermore say about how long it takes to learn from mistakes?

**A:** He said it takes a man a long time to learn all the lessons of all his mistakes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q101. What did Livermore mean by "the right side" of the market?

**A:** He said there are not two sides to the stock market, bull and bear, but only one — the right side — and that fixing this principle in his mind took longer than mastering the technical side of speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q102. What did Livermore think of people who trade with imaginary money?

**A:** He was dismissive of "ghost gamblers" who prove with imaginary dollars how right they are; it is easy to be a plunger that way because nothing real is at stake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q103. What does Livermore's duelling story illustrate?

**A:** A duellist boasts he can snap a wineglass stem at twenty paces; his second asks whether he can do it while the glass points a loaded pistol at his heart. Livermore used it to show that performing under real risk is entirely different from performing without it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q104. Why did Livermore insist on backing his opinions with money?

**A:** He said he must back his opinions with his money; only real stakes reveal whether a view is truly sound.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q105. What did Livermore's losses teach him about committing to a position?

**A:** That he must not begin to advance until he was sure he would not have to retreat, and that if he could not advance, he should not move at all.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q106. Did Livermore think limiting losses meant being indecisive?

**A:** No. He said a man should limit his losses when wrong, but that this should not breed indecision.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q107. How did Livermore view the money he lost over the years?

**A:** He said that in losing money he gained experience and accumulated a lot of valuable "don'ts," and that although he had been flat broke several times, his loss was never a total loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q108. Why did Livermore believe he would recover after being broke?

**A:** He said he always knew he would get another chance and would not make the same mistake a second time — he believed in himself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q109. Why did Livermore say a trader must believe in himself?

**A:** He held that a man must believe in himself and his judgment if he expects to make a living at the game — which is why he did not believe in tips.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q110. What was Livermore's "Smith's tip" argument against tips?

**A:** If you buy on Smith's tip, you must also sell on Smith's tip, so you depend on him — and if Smith is away when it is time to sell, you are stranded. Nobody makes big money on what someone else tells him to do.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q111. What did Livermore say no one could give him?

**A:** He said experience taught him that nobody could give him a tip or series of tips that would make him more money than his own judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q112. How long did Livermore say it took him to learn to make big money when right?

**A:** He said it took him five years to learn to play the game intelligently enough to make big money when he was right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q113. How did Livermore describe the demands of speculation as an occupation?

**A:** He called it a hard and trying business in which a speculator must be on the job all the time or he will soon have no job to be on.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q114. How did Livermore say he lost money in his learning years?

**A:** He said he lost money the way everybody who loses money in Wall Street does, and that going broke several times was never pleasant.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q115. What did Livermore realize about "beating" the bucket shops?

**A:** That he had only been beating the shop, not the game; he thought he was beating speculation when he was merely exploiting the bucket-shop format.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q116. What did Livermore credit for his early success, if not his brains?

**A:** Tape-reading ability and a trained memory, both of which came easily; he said his mind was untrained and his ignorance "colossal" at the time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q117. What is the meaning of "The game taught me the game"?

**A:** Livermore meant that the market itself was his teacher — and a harsh one, adding that it "didn't spare the rod while teaching."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q118. What was the only thing that could convince Livermore he was wrong?

**A:** Losing money. He said that even if someone had told him his method would not work, he would have tried it anyway, because only losses convinced him; and he was only right when he made money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q119. How did Livermore feel walking into his first New York brokerage?

**A:** He felt immediately at home: the same quotation board, the same kind of customers, the same atmosphere he had known since fifteen. At twenty-two he assumed he knew the game from A to Z.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q120. What happened on Livermore's first day trading at Harding Brothers?

**A:** In two hours he traded 1,100 shares, jumping in and out, and lost exactly $1,100 — nearly half his stake — even though some trades showed profits.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q121. Why didn't Livermore worry after losing $1,100 on his first New York day?

**A:** He could not see anything wrong with himself; his moves seemed right and would have worked in a bucket shop. He reasoned the machine was faulty but the machinist was fine.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q122. What did Livermore mean by "Ignorance at twenty-two isn't a structural defect"?

**A:** He meant his youthful ignorance was a correctable stage of learning, not a permanent flaw in his makeup.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q123. What mistake did Livermore make after realizing the ticker did not help in New York?

**A:** He noticed the problem but let it go without getting down to bedrock, kept trading, and was cleaned out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q124. How did Livermore live once his trading improved in New York?

**A:** As soon as he was in easy circumstances he began living well, made friends and had a good time — alone in New York at not quite twenty-three, with money in his pocket and belief in his heart.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q125. How did Livermore describe the public mood in the 1901 boom?

**A:** He said the public went "stock mad," newly rich steel millionaires treated money like drunken sailors, and old stagers claimed everyone except themselves had gone crazy.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q126. What happened when Livermore turned bearish too early in 1901?

**A:** He knew the buying of "Any Old Thing" had to end, but every time he sold short he lost; only by running quickly did he avoid bigger losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q127. How did Livermore handle his Northern Pacific position in 1901?

**A:** He held a thousand shares against the advice of everybody in the office, took a thirty-point profit near 110, and built a balance of nearly $50,000 — the most he had accumulated until then.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q128. What happened to Livermore on May 9, 1901, even though he was right?

**A:** He correctly foresaw the panic, but the ticker lagged far behind the market, so his orders filled at terrible prices. He said he was "dead right" and still lost every cent.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q129. How did Livermore philosophize about unusual events after May 9, 1901?

**A:** He said that if the unusual never happened there would be no difference between people and no fun in life; the game would become mere addition and subtraction, making people a race of plodding bookkeepers.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q130. What did Livermore say develops a person's brain power?

**A:** Guessing. He argued that the need to guess right — and everything one must consider to do so — is what develops brain power.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q131. Why did Livermore refuse to trade with price limits?

**A:** He said he was trying to beat the market, not a particular price: when he thought he should sell, he sold; when he thought stocks would rise, he bought. Limit orders would only have adapted his old bucket-shop habit badly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q132. What did Livermore eventually realize his game should be, instead of guessing the next few ticks?

**A:** He learned that instead of placing small bets on the next quotations, his real game was to anticipate what was going to happen in a big way.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q133. Why did making some money slow Livermore's learning?

**A:** He said that if he had not made money some of the time, he might have acquired market wisdom faster; partial success let him keep a defective method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q134. Did Livermore say stubbornness kept him using a flawed method?

**A:** No. He said it was not stubbornness: he simply could not state his own problem to himself, and an unstated problem is hopeless to solve.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q135. What analogy did Livermore use for his inadequate early methods?

**A:** He said his "old shotgun and BB shot" could not do the work of a high-powered repeating rifle against big game.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q136. How did Livermore feel in the fall of 1901 after being cleaned out again?

**A:** He was so sick of the game he could no longer beat that he decided to leave New York and try something else elsewhere.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q137. What bothered Livermore more than needing money after going broke?

**A:** Although he had acquired habits and a lifestyle that required money, he said that part bothered him less than being wrong so consistently.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q138. What did Livermore believe about trying a method out for himself?

**A:** He said that if anyone had told him his method would not work, he would still have tested it to make sure for himself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q139. How did Livermore describe the feeling of an active market?

**A:** He said lively, active markets always cheer a fellow up.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q140. What did Livermore mean by speculation being "very simple" to look at from another angle?

**A:** After his early reverses he felt his task should simply have been to look at speculation from a different angle — he had not realized how much more there was than bucket shops could teach.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q141. What did Livermore conclude about the 1901 crowd's sense of reckoning?

**A:** He described a boom with "no day of reckoning in sight," where everybody was making money — the kind of atmosphere that precedes a reckoning.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q142. How did Livermore describe his trading during the 1901 boom despite his bearishness?

**A:** He played safe, making money when he bought and chipping it away when he sold short, so he did not profit from the boom as much as his heavy trading would suggest.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q143. How did Livermore use tape reading during the 1901 Northern Pacific rise?

**A:** While he thought most stocks had been bought to a standstill, Northern Pacific behaved as though it would go higher, so he held it — later learning it was being absorbed by the Kuhn-Loeb-Harriman group.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q144. What did Livermore call the May 9 disaster in relation to his earlier failures?

**A:** He called it the culmination of his previous lack of success — the same divergence between printed and actual prices that had beaten him before.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q145. How did Livermore view the drama of his own learning years?

**A:** He said the process of learning to speculate did not seem very dramatic at that distance — he had not had as many interesting experiences as people imagined.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q146. Did anyone guide Livermore when he started trading in a New York brokerage?

**A:** No. He said nobody offered to point out the essential differences or set him right, so he had to discover his errors on his own.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q147. How did Livermore feel about building $50,000 after earlier losses?

**A:** He took quiet pride in it, saying it was not bad for a chap who had lost every cent in that same office a few months before.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q148. How confident was Livermore before the May 9, 1901 panic?

**A:** Very. He thought it "didn't take Sherlock Holmes" to see an awful break followed by bargains, and expected to catch the market coming and going for sure money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q149. How did Livermore react when he saw the opening prices on May 9, 1901?

**A:** He said he "had a fit" — the breaks were so violent that his orders were being filled far below the prices he had expected.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q150. What impulsive decision did Livermore make in the May 9 panic?

**A:** Seeing his shorts filled at bargain levels, he instantly decided to cover and go long; delayed fills made him pay far more than he had figured.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q151. How did Livermore describe the loss he took on May 9, 1901?

**A:** He said a loss of thirty-five points in one day was more than anybody could stand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q152. How did Livermore describe his relationship with the ticker tape before May 9, 1901?

**A:** He regarded the tape as the best little friend he had — and said that this time the tape double-crossed him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q153. How did Livermore live in the summer of 1901?

**A:** He liked friends and a good time and spent the summer on the Jersey Coast like many prosperous Wall Street men, though his winnings did not cover both his losses and his living expenses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q154. How volatile were Livermore's fortunes in his early twenties?

**A:** He had made and lost a $10,000 stake more than once; in New York he got up to $50,000 and two days later it was gone.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q155. How completely did trading define Livermore's identity by 1901?

**A:** He said he had no other business and knew no other game — he had been trading since fourteen.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter IV

### Q156. What did Livermore feel his "one mission in life" was after returning home broke?

**A:** To get a stake and go back to Wall Street, the only place in the country where he could trade heavily once his game was right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q157. What did Livermore believe a man who is right deserves?

**A:** He said that when a man is right, he wants to get all that is coming to him for being right — which required a market big enough to trade heavily.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q158. How honest was Livermore with the bucket shops when he returned home broke?

**A:** He told them the truth: he had lost in New York what he made at home and did not know as much as he used to think — though they still would not let him trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q159. What did Livermore say about gaining perspective by stepping away?

**A:** He said he had time to think calmly about his foolish plays, adding that one can see the whole better from a little distance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q160. How did Livermore keep trading when bucket shops refused him at home?

**A:** He rigged up a code with a friend who traded on his signals, until a customer saw them talking and the shop refused the friend's orders.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q161. How did Livermore react to the tout Roberts and his "wire house"?

**A:** He saw quickly that Roberts was touting for phony brokers, led him on to learn more, then said he was sore on all brokers and left so Roberts would stop talking.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q162. What did the bucketing firm's senior partner reveal about how he viewed customers?

**A:** He said customers were bound to lose anyway, so when they lost their money he lost the customers — and might as well get as much of their money as possible before looking for a new crop.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q163. Was Livermore concerned with the business ethics of the bucketing firms he used?

**A:** He admitted frankly he was not; he had no intention of letting them trade for him, following their tips or believing their lies — his only concern was building a stake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q164. What were Livermore's rules for dealing with the bucketing brokers?

**A:** He would not let them do any trading for him, would not follow their tips, and would not believe their lies; he used them only to execute his own decisions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q165. How did the bucketing firm's manager size up Livermore?

**A:** Once he learned Livermore had lost everything in New York, he pegged him as a permanent sucker — the ticker-hound type who always plays and always loses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q166. How did Livermore trade at first with the five wire houses?

**A:** He traded in a small way so they would not get frightened off, made money on balance, and won week in and week out without expecting to win every time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q167. How did Livermore balance living well with saving a stake?

**A:** He lived well but always saved something. He said that if his position was right he could not spend as much as he made, and if wrong he made nothing and therefore could not spend.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q168. How did Livermore describe errors in his brokers' accounts?

**A:** He noted their records did not always agree with his and the differences always happened to be against him — "Curious coincidence — not!" — but he fought for his own and usually won.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q169. What did Livermore observe about crooks who are caught cheating?

**A:** He said the beauty of dealing with a crook is that he always forgives you for catching him, as long as you keep doing business with him — "Magnanimous souls!"

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q170. Why did Livermore decide to "teach a lesson" to the bucketing brokers?

**A:** They kept trying old tricks to double-cross him, and he could not afford to let crooks impair the growth of his stake, so he devised a counter-trick using an inactive stock.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q171. Did Livermore punish the bucketing brokers as severely as he could?

**A:** No. He said he did not dare punish them as severely as they deserved, usually taking only a point or two on a hundred shares, and was satisfied with six or eight hundred dollars per play.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q172. What did Livermore tell the manager who accused him of rigging a trade with friends?

**A:** That everybody in town knew he played a lone hand and had done so ever since he started trading — then he demanded payment and got it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q173. What did Livermore say was the worst crime for a broker?

**A:** He said customers losing money at a broker's is common, but for a customer to make money and then not get it is "the worst crime on the speculators' statute books."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q174. Why did the New Haven bucket-shop manager react so strongly to Livermore?

**A:** He had taken Livermore and his friend for wealthy Yale students; Livermore believed the money mattered less to him than the injury to his pride at being fooled.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q175. How did Livermore view professional gamblers' attitude toward losses?

**A:** He said a professional gambler does not mind the money much because it is all in the game and luck is bound to turn — what hurts is being fooled.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q176. Why did Livermore say he lost his first $10,000?

**A:** Because he traded out of season all the time: when he could not play according to his system, he went in and gambled, hoping to win instead of knowing he ought to win on form.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q177. What is the difference between hoping to win and knowing you should win, in Livermore's analysis?

**A:** He traced early losses to gambling — hoping to win — rather than trading only when his system and experience told him he should win "on form."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q178. What did Livermore say losing everything teaches you?

**A:** That there is nothing like losing all you have for teaching you what not to do — and once you know what not to do, you begin to learn what to do in order to win.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q179. How did Livermore prepare for his third attempt on Wall Street?

**A:** He studied to locate the exact trouble with his method, separated losses he understood (out-of-season gambling, the laggard tape of May 9) from those he did not, and sought actual practice to test remedies.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q180. What does Livermore's automobile trip to New York reveal about him at that time?

**A:** Having saved a fair stake from the wire houses, he lived comfortably, bought a car and drove to New York — yet could not resist stopping to trade in a New Haven bucket shop on the way.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q181. What did Livermore note about customers who gathered around a dispute in a bucket shop?

**A:** Customers crowded around any loud argument because they wanted to judge the merits — and through that, the solvency of the shop.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q182. What did Livermore think of brokers' promises of perfect execution?

**A:** He argued that nobody living can guarantee how the market will be or how close ticker prices are to actual floor prices, so such promises were empty.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q183. How did Livermore regard firms that sent out opposite tips to different customers?

**A:** He described the old racing-tipster trick — telegrams telling some customers to buy and others to sell the same stock — as a way of fleecing the public, with women, teachers and old men their best targets.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q184. How hopeful was Livermore when he tried the bucket shops again after going broke?

**A:** He said he did not have much hope, but tried anyway because he needed a stake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q185. How did Livermore feel about his next attempt after thinking over his foolish plays?

**A:** He felt he would do better the next time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q186. What did Livermore blame for losses during his time away from New York?

**A:** He argued in a hotel lobby that nobody could beat the game because of the poor execution brokers gave — a view he later recognized as missing the deeper problem with his method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q187. How did Livermore dismiss the tout's "wire house" pitch with humour?

**A:** He said he might better go back to New York and lose his money there "in respectable company."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q188. How did Livermore judge whether a bucketing firm would pay him?

**A:** He reasoned that while things were going their way they probably would not welsh, so the risk of trading with them was acceptable for a time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q189. How did Livermore keep his composure when the bucketing manager pressed him to open an account?

**A:** Not wanting to seem too anxious, he shook his head and said he would let him know — even though he intended to trade there.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q190. What did the bucketing brokers assume about active customers?

**A:** That the more a customer traded, the more he would lose, and the sooner he was wiped out the more they would make — the average customer, Livermore noted, was "never long-lived, financially speaking."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q191. How did the bucketing brokers regard Livermore's winnings?

**A:** He thought they regarded his winnings as temporary loans they expected to get back.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q192. How did Livermore react when the wire houses tried to cheat him with old tricks?

**A:** He accused them of being "short sports or worse"; they denied it, and he went back to trading as usual — pragmatically tolerating them while he built his stake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q193. How did Livermore manage his trade size at the New Haven bucket shop?

**A:** He began very conservatively and increased his line only as he won.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q194. How did Livermore describe the New Haven manager paying him?

**A:** The man counted the fifty-dollar notes three times very slowly, as if they stuck to his fingers, then refused any further trades — a portrait of a loser's reluctance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter V

### Q195. Why did Livermore think "tape-worms" go wrong?

**A:** He suspected the average ticker hound fails from over-specialization — a "highly expensive inelasticity" — because speculation is not all mathematics or set rules.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q196. What did Livermore mean by the "behavior" of a stock?

**A:** He said even tape reading involves more than arithmetic: a stock's actions let you judge whether it will proceed according to precedent. If it does not act right, don't touch it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q197. What is Livermore's rule "No diagnosis, no prognosis. No prognosis, no profit"?

**A:** If a stock does not act right and you cannot tell precisely what is wrong, you cannot tell which way it will go — and without that judgment there is no basis for profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q198. What did Livermore think of chart readers?

**A:** He said charts help those who can assimilate what they read, but the average chart reader becomes obsessed with the idea that dips and peaks are all there is to speculation and, pushing that confidence to its limit, goes broke.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q199. What did Livermore say all a man needs to know to make money?

**A:** To appraise conditions — he argued that even a world war cannot stop a bull market when conditions are bullish, or a bear market when conditions are bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q200. What did Livermore say was his main trouble on his third attempt in New York?

**A:** His failure to grasp the vital difference between stock gambling and stock speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q201. How did Livermore describe his spending habits as his income grew?

**A:** The more he made, the more he spent — which he called the usual experience of every human being who is not a slave of the hoarding instinct.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q202. What did Livermore say about people like Russell Sage?

**A:** He said some men have both the money-making and the money-hoarding instincts equally developed, "and of course they die disgustingly rich."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q203. How did Livermore separate work and leisure?

**A:** He said beating the market interested him exclusively from ten to three every day, and after three came "the game of living my life."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q204. Did Livermore let pleasure interfere with his trading?

**A:** He said he never allowed pleasure to interfere with business: when he lost it was because he was wrong, not because of dissipation or excess, and there were never shattered nerves or "rum-shaken limbs" spoiling his game.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q205. What were Livermore's sleep habits and why?

**A:** He was usually in bed by ten and never kept late hours as a young man, because he could not do business properly on insufficient sleep.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q206. What kind of confidence did Livermore say came from his attitude to trading?

**A:** The confidence that comes from a "professionally dispassionate attitude" toward one's own method of earning a living.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q207. What did Livermore call the change of supreme importance in his development?

**A:** The change in his own attitude toward the game — learning the difference between betting on fluctuations and anticipating inevitable advances and declines, between gambling and speculating.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q208. How did Livermore widen his studies after the bucket shops?

**A:** He began studying trade reports, railroad earnings and financial and commercial statistics, going far further back than an hour of tape action.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q209. How did Livermore approach solving a market problem?

**A:** He said that before he can solve a problem he must state it to himself, and when he thinks he has the solution he must prove he is right — and the only way to prove it is with his own money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q210. Did Livermore find study tedious?

**A:** He said he loved to trade heavily but also liked to study the moves, and never thought anything irksome if it helped him trade more intelligently.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q211. What did Livermore say about the value of losing for learning?

**A:** He said he was not sure of the exact value of losing: more losses might have spurred study, but he would have lacked the money to test improvements in his methods.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q212. What did Livermore learn from "partial victory"?

**A:** He found there was as much to learn from partial victory as from defeat — for example, being right on the market yet not making as much as his rightness deserved.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q213. What mistake did Livermore make by listening to the "elder statesmen" in a bull market?

**A:** He curbed his impetuousness, took profits and waited to buy back on reactions that never came, watching his stock climb ten points further while holding a four-point profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q214. What is the meaning of "you never grow poor taking profits... but neither do you grow rich"?

**A:** Livermore said taking small profits in a bull market keeps you from growing poor but also from growing rich: where he should have made $20,000, his conservatism earned him $2,000.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q215. How did Livermore classify "suckers" by experience?

**A:** The tyro knows nothing and everybody knows it; the second grade, the semi-sucker, thinks he knows a lot because he has studied remarks about the market rather than the market itself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q216. Why did Livermore call the semi-sucker the real support of brokerage houses?

**A:** Because he lasts about three and a half years on average, compared with a first offender's single season of three to thirty weeks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q217. What principal "don't" does the semi-sucker forget, according to Livermore?

**A:** He knows all the don'ts of the old stagers except the principal one: don't be a sucker.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q218. Why did Livermore criticize traders who love buying on declines?

**A:** He described the semi-sucker who thinks he has cut his wisdom teeth because he waits for declines and measures bargains by how far a stock has fallen from the top.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q219. How does the plain sucker behave in big bull markets, according to Livermore?

**A:** He buys blindly because he hopes blindly; he makes most of the money until a healthy reaction takes it away at one fell swoop.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q220. What did Livermore observe about customers who seek advice?

**A:** He said most customers wanted to be shoved into doing things so they could lay the blame for failure on others.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q221. What made old Mr. Partridge different from other customers?

**A:** He never volunteered advice or bragged of winnings, listened attentively, did not chase tips, thanked tipsters politely, and never whined when a tip went wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q222. What was old Partridge's standard answer to anyone asking what to do?

**A:** With a fatherly smile he would say, "You know, it's a bull market!" — as if handing over a priceless talisman, though young Livermore did not at first understand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q223. What did Livermore observe about amateur tip-givers?

**A:** He said the gratuitous tipster always thinks he owns the receiver of his tip body and soul, even before he knows how the tip will turn out — and that most tip givers are also tip takers.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q224. Why did Partridge refuse to sell his Climax Motors for a reaction?

**A:** Because it was a bull market: selling would mean losing his position, and with it the certainty of a big killing — he had learned that the big swing makes the big money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q225. What did Livermore eventually conclude about Partridge's wisdom?

**A:** The more he studied, the more he realized how wise the old man was: Partridge had evidently suffered from the same defect when young and knew his own human weaknesses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q226. What is Livermore's most famous statement about sitting tight?

**A:** After making and losing millions, he said it was never his thinking that made the big money for him — it was always his sitting. "My sitting tight!"

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q227. Why did Livermore say being right is "no trick at all"?

**A:** Because early bulls and early bears are common; he found their experience matched his — they made no real money from being right, because they could not sit tight.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q228. What did Livermore say about men who can both be right and sit tight?

**A:** That they are uncommon; he found it one of the hardest things to learn, but only after grasping it can a stock operator make big money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q229. Why did Livermore say "millions come easier" once a trader knows how to trade?

**A:** He said it is literally true that millions come easier to a trader who knows how to trade than hundreds did in the days of his ignorance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q230. Why do intelligent men lose even when they read the market correctly, according to Livermore?

**A:** A man may see clearly yet become impatient or doubtful when the market takes its time. The market does not beat them — they beat themselves, because though they have brains they cannot sit tight.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q231. What did Livermore say about trying to catch every fluctuation?

**A:** Disregarding the big swing and trying to jump in and out was fatal to him; nobody can catch all the fluctuations.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q232. Where did Livermore say the big money lies?

**A:** Not in individual fluctuations but in the main movements — not in reading the tape but in sizing up the entire market and its trend.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q233. What did Livermore call "the most expensive eighths in the world"?

**A:** The last eighth and the first eighth of a move; he said one of the most helpful things anyone can learn is to give up trying to catch them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q234. What did Livermore say about faith in one's own judgment?

**A:** That without faith in his own judgment no man can go very far in this game.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q235. What did Livermore learn from his experiences at Fullerton's about profits relative to being right?

**A:** Studying his winning plays, he saw that although he was often 100 per cent right on conditions and trend, he was not making as much money as his "rightness" entitled him to.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q236. How did Livermore describe the market as a source of the "good things of life"?

**A:** Doing better than breaking even, he saw no reason to deprive himself, since the market was always there to supply them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q237. What did Livermore notice about customers of brokerage houses as a group?

**A:** He said very few could truthfully claim that Wall Street does not owe them money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q238. What did James R. Keene reportedly say about the Frenchman's chart system?

**A:** According to what Livermore heard, Keene admitted the chart was 100 per cent right but said the method was too slow for practical use in an active market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q239. How did customers use the price chart kept in one brokerage office?

**A:** As a kind of "complementary tipster": they checked whether a stock on which they had an unscientific tip was entitled to a rise.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q240. What happened to the mathematician who traded with correlation charts?

**A:** Livermore heard that he won regularly for years until World War I knocked all precedents "into a cocked hat," and that he and his followers lost millions before stopping.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q241. Why did Livermore dwell on the mistakes of his early years?

**A:** Because they were the very mistakes the average speculator makes year in and year out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q242. How did Livermore assess his own aptitude after seven years of tape reading?

**A:** He credited his experience and "a certain natural aptitude for the game" with making his stake earn a very high rate of return, though not yet a fortune.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q243. Why did Livermore avoid anything that harmed his health?

**A:** He said he could not afford anything that kept him from feeling physically and mentally fit, because his trading depended on it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q244. How much commission did old Partridge generate for his brokerage?

**A:** Little that anyone could see — although the office legend held that he was rich and could swing quite a line, he did not trade often.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q245. How did Partridge treat people who bored him with their stories?

**A:** He listened sympathetically to John Fanning's tale of a missed profit, smiling as if hearing it for the first time though it was at least the fourth telling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q246. What did Elmer Harwood's behaviour show about tip-givers?

**A:** Harwood expected gratitude and obedience from the man he had tipped, and when Partridge refused to sell, he began to doubt himself — illustrating the tip-giver's sense of ownership and insecurity.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q247. What was Livermore's "game" in a bull market?

**A:** To buy and hold until he believed the bull market was near its end — which required studying general conditions, not tips or special factors affecting individual stocks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q248. How did Livermore say a trader should decide when a bull market is ending?

**A:** Wait until you see — or think you see — the turn of the market and the beginning of a reversal in general conditions, using your brains and your vision.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q249. How did Livermore describe his emotional state once he had learned to sit tight?

**A:** He said he could wait without a twinge of impatience and see a setback without being shaken, knowing it was only temporary.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q250. What did Livermore call "a very efficient educational agency"?

**A:** Being broke — he noted, without pride, that he had gone broke three times in less than two years.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q251. What did old Partridge understand about temptation?

**A:** That he had suffered the same weakness when young; he refused to expose himself to a temptation that experience had taught him was hard to resist and always expensive — a lesson Livermore said applied to himself too.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q252. How much did Livermore say chasing the first and last eighths has cost traders?

**A:** He joked that, in the aggregate, those two eighths had cost traders enough millions to build a concrete highway across the continent.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter VI

### Q253. What happened to Livermore's mood during his 1906 vacation in Atlantic City?

**A:** He was out of the market and enjoying the holiday, yet developed a strong urge to sell Union Pacific short in the middle of a bull market, even though he could not give himself a clear reason.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q254. How did Livermore describe his relationship with sudden urges to sell?

**A:** He said he had often had that curious feeling and, as a rule, he yielded to it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q255. What did some of Livermore's friends say his "hunches" really were?

**A:** Some told him it was not a hunch at all but the subconscious mind — "the creative mind" — at work.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q256. What did Livermore conclude after ignoring his urges to sell?

**A:** He recalled many times he resisted a blind impulse to sell, felt clever when the market held up the next day, and then saw a bad drop the day after; he concluded the cause was psychological, not physiological.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q257. How did Livermore respond when his friend challenged his Union Pacific short?

**A:** His friend, who was bullish, questioned the sale; Livermore could not justify it logically but trusted his feeling and kept selling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q258. How did Livermore act after the San Francisco earthquake when the market did not fall at first?

**A:** Rather than doubt himself, he increased his short position, believing the market had not yet appreciated the disaster's consequences.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q259. How did Livermore defend himself against the charge that he was a reckless bear in 1906?

**A:** He insisted he was not betting blindly, was not a crazy bear, and was not drunk with success or imagining the whole country headed for the scrap heap after the earthquake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q260. What did Livermore observe about how the public responds to news?

**A:** He remarked that the public is never independently responsive to news — its reaction depends on the prevailing state of the market and of other people's minds.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q261. What mistake did Livermore make at Saratoga in the summer of 1906?

**A:** After reading Union Pacific as a buy, he let his broker Ed Harding talk him out of the position and into the short side; the company then declared a large dividend and the stock jumped.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q262. How did Livermore describe the Saratoga Union Pacific loss?

**A:** He called it a cheap lesson and said he was not worried, because the tape still said higher prices.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q263. What did Livermore say he really gained from the 1906 Union Pacific episodes?

**A:** Not merely the lesson to avoid tips and follow his own inclination, but confidence in himself — enough finally to shake off his old method of trading.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q264. What made Livermore keep following an unexplained hunch even when it seemed illogical?

**A:** Experience: he had seen that resisting such impulses often led to regret, while obeying them often saved him money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q265. How did Livermore regard tips from brokers after Saratoga?

**A:** The episode reinforced his conviction that well-meant advice — even from a friendly broker — was no substitute for his own reading of the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q266. What broader shift in thinking began after the 1906 episodes?

**A:** He moved from focusing on individual stocks and quick moves toward studying broad market conditions as the basis for his trading.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q267. What happened when Livermore talked himself out of acting on an impulse?

**A:** He said that whenever he argued himself into disregarding his impulse and stood pat, he always had cause to regret it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q268. How did Livermore judge himself after the Union Pacific dividend surprise?

**A:** He said he got what he deserved for ignoring the voice of experience and listening to a tipster — setting aside his own convictions for the suspicions of a friend who was disinterested and usually right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q269. What step did Livermore say "promoted" him in the school of speculation?

**A:** Beginning to think about basic conditions instead of individual stocks — a long and difficult step he described as promoting himself to a higher grade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter VII

### Q270. What was Livermore's policy about giving market advice?

**A:** He never hesitated to tell someone whether he was bullish or bearish, but he did not tell people to buy or sell any particular stock.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q271. What does the average man really want from a market expert, according to Livermore?

**A:** Not to be told whether it is a bull or a bear market, but to be told specifically which stock to buy or sell — something for nothing, without having to work or think.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q272. How did Livermore build positions in a rising market?

**A:** He bought on a rising scale — never buying long stock on a scale down — adding only as the price confirmed his judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q273. What did Livermore say about the importance of beginning at exactly the right time?

**A:** He said it took him years to realize how much depends on beginning at exactly the right time, and that learning it cost him some hundreds of thousands of dollars.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q274. How did Livermore test whether a trade was right before committing fully?

**A:** He started with part of his intended line and watched the market's reaction; if the first purchase did not show a profit, he did not add, taking it as a sign the time was not ripe.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q275. What was Livermore's view on pyramiding?

**A:** He said a man can pyramid and make big money he could not otherwise make, but warned that pyramiding without judgment and confirmation is dangerous.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q276. What does the Deacon S. V. White story illustrate in Livermore's book?

**A:** Told that H. O. Havemeyer was buying Sugar, the veteran did not simply act on the tip; he relied on his own reading of how the stock behaved — illustrating independent judgment over insider talk.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q277. What did Livermore say about selling large positions?

**A:** That nobody can sell unless somebody wants the stock; a big operator must always keep in mind whether there is a market able to absorb his selling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q278. Did Livermore try to buy at the bottom or sell at the top?

**A:** No. He stressed timing and confirmation over trying to catch the lowest price or the highest sale.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q279. How did Livermore use test orders when unsure of a stock's direction?

**A:** He placed an initial order and watched: if the market absorbed it easily or the price moved against him, he considered himself wrong for now and got out; if the price responded, he added.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q280. What was Livermore's advice to someone who is merely gambling in stocks?

**A:** He said a speculator should never buy his whole line at once — and that if a man is merely gambling, the only advice he had to give him was: don't!

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q281. What did Livermore call the most comfortable way to buy stocks?

**A:** Buying on a rising market — paying more as the price confirms you, rather than trying to buy as cheaply as possible.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q282. How did the way Livermore's orders were filled tell him whether he was right?

**A:** If he could build his line only by paying up as the stock rose and held through reactions, the manner of getting the shares itself confirmed he was right; he never wanted to buy stocks too cheaply or too easily.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q283. What did Livermore say about the timing of selling a large position?

**A:** A big operator cannot sell at will: he must sell when he can, not when he wants to, and learn the time by watching and testing the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q284. What did Livermore advise after the first purchase in a new position?

**A:** Don't make a second purchase unless the first shows a profit — wait and watch, using tape reading to judge the proper time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter VIII

### Q285. What did Livermore gain from the Saratoga Union Pacific experience, according to Chapter VIII?

**A:** Greater independence: he stopped being influenced by others' opinions and rumours, having seen that his own tape reading was more accurate than theirs.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q286. How did Livermore justify his confidence in his tape reading?

**A:** He said events, not vanity, proved to him that he could read the tape more accurately than most people around him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q287. What did Livermore call his one steadfast prejudice?

**A:** A prejudice against being wrong. Unlike people who are bullish because they own stocks, he tried to hold no speculative bias other than wanting to be right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q288. What happened when Livermore stopped being satisfied with merely studying the tape?

**A:** He stopped concentrating on daily fluctuations of specific stocks and began studying general conditions to judge whether he was in a bull or bear market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q289. What lesson did Livermore learn about selling too early in a bear market?

**A:** Even when properly bearish at the start of a bear market, it is wise not to sell in bulk until there is no danger of "the engine back-firing" — early selling cost him money on rallies.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q290. What is Livermore's saying about mistakes and owning the world?

**A:** If a man did not make mistakes he would own the world in a month; but if he did not profit by his mistakes he would not own a blessed thing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q291. How did Livermore summarize what success required in Chapter VIII?

**A:** The thing was to be right, to know it, and to act accordingly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q292. How did Livermore personify market conditions during his bear campaign?

**A:** He called general conditions his "true allies"; when Reading kept rising despite conditions saying "Down!" he treated it as an insult to them both — and concluded the answer was to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q293. What signal did Livermore read in railroad companies' advertising for new securities?

**A:** He took heavy advertising of new railroad securities as a sign of money scarcity and financial strain — a harbinger of decline that strengthened his bearish conviction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q294. How did Livermore's standing with brokers change after his bear campaign succeeded?

**A:** Once he was seen trading on a clear analysis of conditions rather than as a lucky plunger, he regained credibility with his brokers and turned earlier losses into profits.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q295. How did Livermore treat his losses from selling too early?

**A:** He studied them; reflecting on mistakes became central to his growth, teaching him that a correct opinion still needs correct timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q296. What happened when Livermore sold short too early in the 1906–1907 bear market?

**A:** He was too early several times; the last attempt cleaned him out completely, but because he had generated so much commission business, his brokers advanced him more money, and he finally profited when the decline came.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q297. Did Livermore prefer the bull side or the bear side?

**A:** Neither. He said the bear side did not appeal to him any more than the bull side; his one steadfast prejudice was against being wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q298. What did Livermore say about people who are bullish because they own stocks?

**A:** Many supposedly intelligent people are bullish simply because they hold stocks; he said he did not allow his possessions — or his prepossessions — to do any thinking for him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q299. What analogy did Livermore use for being angry at the market?

**A:** Being angry at the market because it unexpectedly or illogically goes against you is like getting mad at your lungs because you have pneumonia.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q300. What did Livermore conclude sustains a big market swing?

**A:** Basic conditions, not manipulation by pools or financiers; whoever opposes it, the swing runs as far, as fast and as long as the impelling forces determine.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q301. What did Livermore say a big swing requires to produce big money?

**A:** A big line — and to swing a big line, a big balance at the broker's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q302. How did Livermore's brokers' view of him change as he started winning consistently?

**A:** They stopped seeing him as a sporadically lucky Boy Plunger and began to see a star customer; he noted that a customer who makes money is an asset to any broker's office.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q303. Why did Livermore say he always played a lone hand?

**A:** Because it is the way his mind works: he had to do his own seeing and his own thinking.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q304. What made Livermore feel for the first time that he had allies?

**A:** When the market began going his way in his bear campaign, he felt underlying conditions were the strongest and truest allies in the world — dependable, provided he did not get too impatient.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q305. Did Livermore think his bear campaign depended on hunches or luck?

**A:** No. He said he was not pitting his tape-reading knack or his hunches against chance; the inexorable logic of events was making money for him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q306. What simple conclusion did Livermore draw once he began studying general conditions?

**A:** That the obvious thing to do was to be bullish in a bull market and bearish in a bear market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter IX

### Q307. What did Livermore feel while on a fishing trip when he heard of a big market rally?

**A:** Though he had been enjoying his time away, he felt compelled to check the market — he said his pressing need was the sight of the quotation board.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q308. How did Livermore react to a brokerage office full of bullish talk?

**A:** He found most traders he knew talking bullish, but his own reading said the bear market was not over, so he decided to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q309. How did Livermore describe the act of selling the general list during that rally?

**A:** He called it a proper, prudent, profitable and even patriotic action — showing how strongly he identified his trading with his reading of real conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q310. What did Livermore admit about fast-moving stocks?

**A:** He admitted that whatever moves fast always appeals to him — which drew him to Anaconda as it neared a key price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q311. How did Livermore handle his Anaconda purchase when it failed to perform?

**A:** He had decided in advance that if it fell back to a certain level the rally was false; when it did, he sold everything at a loss despite others' skepticism.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q312. What is Livermore's line about "sucker pay"?

**A:** He said that for a sucker play a man gets sucker pay, because the paymaster is always on the job and never loses the pay envelope coming to you.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q313. What did Livermore observe about how people feel after a decline?

**A:** He noted that after being down, a man enjoys being up, even if he does not quite make the top.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q314. What did Livermore say a speculator must be besides a student?

**A:** A speculator must be both a student and a speculator — study alone is not enough without acting on it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q315. What did Livermore say is the way to make big money?

**A:** To be right at exactly the right time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q316. How did Livermore describe the bear operation that finally paid off for him?

**A:** He said he had been right, had looked ahead, and had followed a clear-cut plan.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q317. What did Livermore call the day he felt he had finally learned how to trade?

**A:** "A day of days" — he felt he had learned what a man must do to make big money, was permanently out of the gambler class, and had at last learned to trade intelligently in a big way.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q318. What did Livermore conclude about effort and money after his campaign?

**A:** That he had to work for his money — success came from study, planning and execution, not luck.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q319. What did Livermore say is the only thing to do when you are wrong?

**A:** To be right by ceasing to be wrong — that is, to get out of the wrong position immediately.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q320. Why did Livermore's Anaconda sale convince him never to trade at limits?

**A:** Had he limited his selling price, he said, he would never have got out; his rule was simple: when you want to get out, get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q321. What did Livermore call his "greatest discovery" about trading?

**A:** That beyond tape reading, timing and sticking to a position, a man must study general conditions and size them up so as to anticipate probabilities.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q322. How did Livermore feel about J. P. Morgan after the 1907 panic?

**A:** He admired him deeply, saying Morgan "was a man" and that they "don't come much bigger."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q323. What was Livermore's state of mind while cruising off Florida out of the market?

**A:** The fishing was good, he was out of stocks and his mind was easy; he had not looked at a newspaper for days and felt no desire to.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q324. How did Livermore insist on proving he was right?

**A:** In his "old and only way" — by saying it with money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q325. Why do timid people avoid buying stocks at new highs, according to Livermore?

**A:** They don't like to buy at a new record price, whereas he had the history of such movements to guide him: stocks crossing 100, 200 or 300 for the first time tended to keep going.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q326. Did learning patience change Livermore's natural temperament?

**A:** Not entirely: he said he had learned patience and how to sit tight, but his personal preference was still for fast movements.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q327. What two things did Livermore say a man must think about in speculation?

**A:** Both theory and practice — which is why a speculator must be both a student and a speculator.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q328. How did Livermore describe the day his winnings first exceeded a million dollars?

**A:** As the day he remembered most vividly of all: it ended his first deliberately planned campaign, what he had foreseen came to pass, and "a wild dream" was realized — he had been "king for a day."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q329. What did the 1907 campaign mean to Livermore beyond the money?

**A:** It marked the successful end of his first deliberately planned trading campaign — proof that foresight and planning, not luck, could produce a fortune.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q330. What did Livermore call his "biggest winnings" from the 1907 campaign?

**A:** Not the dollars but the intangibles: he had been right, had looked ahead and followed a clear-cut plan, and had learned what a man must do to make big money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter X

### Q331. What did Livermore say about knowingly making a mistake in speculation?

**A:** He said a stock speculator sometimes makes mistakes and knows he is making them — and afterwards must work out coldly, once the pain has passed, how he came to make them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q332. What did Livermore observe about how speculators react to their own errors?

**A:** That many call themselves names after a known mistake without digging into why they made it, and so fail to learn the real lesson.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q333. What did Livermore say does "damage to the pocketbook and to the soul"?

**A:** Not losing money — a loss never bothered him after he took it — but being wrong and not taking the loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q334. Did becoming a millionaire after the 1907 break change Livermore's trading psychology?

**A:** He said wealth mainly gave him larger reserves; the discomfort of being wrong stayed with him, even though the money lost could be forgotten.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q335. How did Livermore compare getting used to wealth with recovering from loss?

**A:** He observed that people adjust to newfound wealth quickly, while recovering from financial loss takes much longer.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q336. Why did Livermore regard commodity trading as more straightforward than stocks?

**A:** Because commodity prices rest on supply and demand and are less subject to inside cliques, so a trader can analyse conditions more directly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q337. What is Livermore's "line of least resistance" idea?

**A:** That prices, like everything else, move along the line of least resistance — they do whatever comes easiest — and a speculator's job is to identify that direction from the tape.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q338. What did Livermore advise about anticipating moves in a narrow market?

**A:** Not to anticipate. A trader should wait until the market shows by its action which way the line of least resistance runs before committing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q339. How did Livermore limit the cost of being wrong at the start of a trade?

**A:** By beginning with a small position and increasing it only when the market confirmed his judgment, so that early errors cost little.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q340. What did Livermore mean by "the speculator's chief enemies are always boring from within"?

**A:** That the greatest dangers are inside the trader himself: hope and fear are inseparable from human nature and work against him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q341. How does hope hurt a speculator, according to Livermore?

**A:** When the market goes against him, he hopes each day will be the last bad day — and by listening to hope he loses more than he should.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q342. How does fear hurt a speculator, according to Livermore?

**A:** When the market goes his way, he fears the next day will take away his profit and gets out too soon; fear keeps him from making as much as he ought to.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q343. What did Livermore say a successful trader must do with his natural instincts?

**A:** Reverse them: instead of hoping he must fear, and instead of fearing he must hope — fear that a loss may grow larger, and hope that a profit may become a big profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q344. What did Livermore say about people who are careful in business but careless in speculation?

**A:** He noted that the one game that truly requires study before playing is the one many men enter without their usual careful preliminary doubts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q345. What did Livermore say about stock-market post-mortems?

**A:** That they don't pay dividends — dwelling on what might have been brings no profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q346. What did Livermore conclude about beating the stock market as a whole?

**A:** A man may beat a stock or a group at a certain time, but no man living can beat the stock market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q347. What was the advice "sell down to the sleeping point"?

**A:** In a story he told, a man so heavily loaded with cotton that he could not sleep asked a friend what to do; the friend told him to sell down to the sleeping point — reduce the position until worry no longer disturbs rest.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q348. How did Livermore distinguish a speculator from an investor?

**A:** He said plainly that the speculator is not an investor: his object is to profit from price movements, not to secure a steady return on capital.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q349. What did Livermore think of gambling in stocks the way the average man does?

**A:** He considered it fundamentally wrong: the average man bets on hopes and tips instead of waiting for the market to confirm a well-founded judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q350. What did Livermore observe about how people adapt to wealth and poverty?

**A:** That a young, normal man very quickly loses the habit of being poor, but takes a little longer to forget that he used to be rich.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q351. Why did commodity trading appeal to Livermore?

**A:** Because a commodity trader's business is simply to get the facts of present and prospective supply and demand, rather than guessing about a dozen things as in stocks — it always appealed to him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q352. What does an experienced trader need to know above all, according to Chapter X?

**A:** Whether it is a bull or a bear market — and if he knows that, he knows whether to buy or to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q353. How do traders who act on appearances help confirm a breakout?

**A:** Livermore said there is always a crowd short because a stock "looked weak" or long because it "looked strong"; when the market goes against them they must change their minds or close out, which further defines the line of least resistance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q354. What role did price level play in Livermore's decision to buy or sell?

**A:** None in itself: he said stocks are never too high to buy or too low to sell, and that price per se has nothing to do with establishing the line of least resistance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q355. How does the public treat news in a bull market, according to Livermore?

**A:** In bull markets bearish items are ignored and bullish news exaggerated — the prevailing mood filters what people notice.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q356. What did Livermore notice about news released between market sessions?

**A:** That if you trade along the line of least resistance, important news coming out overnight is usually in harmony with that line.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q357. Why did Livermore tell a friend to wait until wheat crossed $1.20 before buying?

**A:** Asked why not buy at $1.14, he replied that he did not yet know it was going up at all — confirmation first, commitment second.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q358. What did Livermore say about adding to a position that shows no profit?

**A:** Buy one-fifth of the full line; if that shows no profit, do not add, because you have begun wrong — and there is no profit in being wrong at any time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q359. What stop-loss discipline did Livermore describe one speculator using?

**A:** The trader placed a stop one point below the price of his last purchase and simply moved it up as the price kept rising.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q360. Did becoming a millionaire make trading more comfortable for Livermore?

**A:** No. He said money gives a trader no more comfort, because rich or poor he can make mistakes, and being wrong is never comfortable; when a millionaire is right, his money is merely one of his servants.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q361. How quickly did Livermore get over a loss once taken?

**A:** He said a loss never bothered him after he took it — he forgot it overnight.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q362. What has cost speculators "millions upon millions," according to Livermore?

**A:** Buying stocks because they looked cheap or selling them because they looked dear, instead of waiting for the tape to say the time is ripe.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q363. How did Livermore interpret a stock that pauses after an initial rise?

**A:** He said the tape that said UP did not necessarily lie merely because it is now saying NOT YET — a pause is not a contradiction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q364. How did Livermore build a cotton position when he was trading successfully?

**A:** He bought an initial lot, added more only if the market rose a set amount, and built his full line in stages — but if the first purchase showed a loss, out he went, because "it doesn't pay to start wrong in anything."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q365. How faithfully did Livermore follow his cotton-trading method in his successful years?

**A:** He said he had his theory and "absolutely lived up to it" — the consistency was as important as the method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q366. How did Livermore describe hope's double nature?

**A:** He called hope a potent "success-bringer" to empire builders and pioneers, yet in speculation the same ally makes a trader hold losers and lose more than he should.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q367. What racing analogy did Livermore use in Reminiscences?

**A:** A man may beat a horse race but cannot beat horse racing — just as a man may make money in individual deals in stocks, cotton or grain but cannot beat those markets as a whole.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q368. What two forces did Livermore say always work for the man who is right?

**A:** Basic conditions and the men who are wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q369. What did Livermore say a trader must guard against most of all?

**A:** Himself — that is, human nature; trading along the line of least resistance sounds easy, but in practice the trader's own impulses are the main danger.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q370. What did Livermore's wheat-crop example show about bullish crowds?

**A:** Bulls exaggerate reports of local crop damage; when the full harvest arrives and the damage proves small, they discover they have merely helped the bears.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q371. How did Livermore begin his discussion of mistakes in Chapter X?

**A:** By saying that recognizing our own mistakes should not benefit us any more than studying our successes — both deserve equal analysis.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q372. How completely did Livermore identify himself with speculation by the time of Reminiscences?

**A:** He said he had been in the speculative game since he was fourteen, that it was all he had ever done, and that after nearly thirty years he thought he knew what he was talking about.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XI

### Q373. What distinguishes the professional from the amateur, according to Livermore?

**A:** Their habitual attitude: a man who spends years at one thing acquires a way of looking at it quite unlike the beginner's, focusing on positioning and the future rather than immediate profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q374. What analogy did Livermore use for how a professional trader thinks ahead?

**A:** He compared the trader to a professional billiard player, who looks far ahead instead of considering only the particular shot in front of him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q375. How did Livermore use crowd psychology to escape his corn short during the Stratton corner?

**A:** Using rumours that powerful Armour interests opposed Stratton, he bought corn while selling oats, expecting traders to react to falling oats by selling corn to him — and the tactic let him cover his whole short.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q376. Why was Livermore eager to clear his corn position before his fishing trip?

**A:** He wanted to leave without an open danger hanging over him, so he devised a way to cover his short before departing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q377. What was Addison Cammack's famous warning, as Livermore recalled it?

**A:** "Don't sell stocks when the sap is running up the trees" — a caution against fighting the public's springtime optimism.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q378. What did Livermore say failing to seize the chance to get out can cost?

**A:** He warned that failure to grasp the opportunity to get out may cost you millions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q379. What did Livermore observe about a market's capacity to absorb selling?

**A:** That a market may rise sharply or gradually and still lack the power to absorb more than a certain amount of selling — a key consideration for a big operator.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q380. What is "one trouble about trading on a large scale," according to Livermore?

**A:** You cannot sneak out quietly as you can when trading small; a big position must be sold into real demand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q381. How did Livermore explain his profitable exit from July cotton in 1908?

**A:** A New York World article claimed he had cornered cotton, which set off a buying rush that let him unload at the top. He characterized it as a fortunate accident rather than a premeditated plan.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q382. How did Livermore regard the "Cotton King" reputation that followed the July cotton deal?

**A:** He treated the notoriety as the product of a newspaper story and chance, reflecting on how unpredictable events — not just skill — shape a trader's fortunes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q383. How does Wall Street judge lucky and unlucky "accidents," according to Livermore?

**A:** An accident that makes a man big money is regarded with suspicion, but an unprofitable one is never called an accident — it is blamed on his "hoggishness" or swelled head.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XII

### Q384. Why did Livermore decline Percy Thomas's partnership proposal?

**A:** Thomas offered to supply information for Livermore to trade on; Livermore preferred to trade independently and turned him down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q385. Why did Livermore say he played a lone hand?

**A:** By choice, and because it is the wisest and cheapest way to trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q386. What did Livermore say about independent minds and persuasive personalities?

**A:** That a man may have an original mind and a lifelong habit of independent thinking and still be vulnerable to a persuasive personality.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q387. What did Livermore's experience with a salesman in Harding's office teach him?

**A:** It showed how easily a man may be talked into doing something against his judgment and even against his wishes — a warning he later failed to heed with Percy Thomas.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q388. How did Percy Thomas influence Livermore's cotton trading?

**A:** Livermore was impressed by Thomas's knowledge and magnetic personality; Thomas's bullish arguments overrode his own bearish view, and he went heavily long cotton.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q389. What did Livermore do wrong with his wheat and cotton positions?

**A:** He sold the wheat that showed a profit and kept the cotton that showed a loss — precisely the opposite of sound practice — and even bought more cotton to hold up the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q390. What rule did Livermore break in the Percy Thomas episode?

**A:** Always sell what shows you a loss and keep what shows you a profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q391. Why did Livermore find his Percy Thomas mistake so inexcusable?

**A:** Because with twelve or fourteen years of experience in stocks and commodities, and knowing the game as well as he did, he still did precisely the wrong thing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q392. What did Livermore say about fate and the cost of lessons?

**A:** That fate does not always let you fix the tuition fee: she delivers the educational blow and presents her own bill, which you must pay whatever the amount.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q393. What did Livermore conclude about immunity to persuasion?

**A:** That you can never bank on there being only one remarkable salesman in the world, or on complete immunity from the influence of personality.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q394. What did Livermore call one of the busiest and most persistent "hoodoos" in Wall Street?

**A:** The resolve to make the stock market act as a fairy godmother — expecting it to deliver money on demand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q395. What did Livermore mean by being persuaded "into holding up the market"?

**A:** Rather than taking his loss in cotton, he bought more to keep the price from falling — supporting a losing position instead of cutting it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q396. What does the Percy Thomas story reveal about Livermore's self-image?

**A:** That he believed he was independent, yet discovered that admiration for a charismatic expert could make him abandon his own judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q397. What lasting lesson did Livermore draw from the Percy Thomas losses?

**A:** The danger of being influenced by charismatic figures and the absolute need for self-reliance in speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q398. How did accepting Percy Thomas's facts lead Livermore astray?

**A:** He said once he accepted Thomas's facts, it was a cinch that his own conclusions — derived from those facts — would agree with Thomas's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q399. What did Livermore call one of the greatest speculative blunders?

**A:** Trying to average a losing game — adding to a position that is going against you.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q400. What "dangerous enemy" did Livermore say cost him millions to discover?

**A:** His susceptibility to the urgings of a magnetic personality, plausibly expressed by a brilliant mind.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q401. Why is trading to pay a specific bill dangerous, according to Livermore?

**A:** He called the hope of making the stock market pay your bills one of the most prolific sources of loss in Wall Street.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q402. How did Livermore feel about influencing other people to trade?

**A:** He did not want anything to do with it, even when Percy Thomas proposed that they work together.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q403. What did Livermore say was the advantage of fooling only himself?

**A:** If he fooled himself, he alone suffered and paid the bill at once — no drawn-out payments or unexpected annoyances from having led others astray.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q404. Where did Livermore say his pleasure in trading came from?

**A:** From matching his brains against the brains of other traders — men he had never seen, never advised and never expected to meet.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q405. Did Livermore sell his market opinions?

**A:** No. He said that when he made money he made it backing his own opinions; he did not sell them or capitalize on them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q406. How did Livermore excuse his "utterly foolish" wheat-and-cotton play?

**A:** He said all he could offer in extenuation was that it was not really his deal but Percy Thomas's — while admitting the play was foolish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q407. What "valuable lesson" did Livermore draw from his folly with Percy Thomas?

**A:** That a man can make foolish plays for no reason whatever.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q408. What does a man do when he tries to make the market pay for a sudden need, according to Livermore?

**A:** He merely hopes and gambles: he needs an immediate profit, cannot afford to wait, and so runs far greater risks than if he were speculating on conclusions reached through dispassionate study.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q409. What fallacy did Livermore say the needy trader falls into?

**A:** By stopping his loss at two points when hoping to make two points, he flatters himself that he is taking only an even-money, fifty-fifty chance — which Livermore called a fallacy.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q410. How did Livermore joke about the price of his Percy Thomas lesson?

**A:** He said it cost him millions, though he thought he might have learned the lesson just as well if it had cost only one million — but fate does not let you set the tuition fee.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q411. What did Livermore suspect was the source of Percy Thomas's persuasive power?

**A:** That Thomas first convinced himself so thoroughly that he acquired a greatly increased power to convince others.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q412. How did Livermore describe Percy Thomas as a person?

**A:** As a widely read man with an amazing grasp of many subjects, a gift for interesting generalization and unequalled plausibility.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XIII

### Q413. How did Livermore describe his state of mind after losing his fortune following Percy Thomas?

**A:** He said he was broke and "dead wrong" in his trading — worse — and was sick, nervous, upset and unable to reason calmly, the frame of mind in which no speculator should trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Stress, mental health & final years

### Q414. Why did Livermore fear he could not recover his sense of proportion after going broke in 1908?

**A:** Used to swinging lines of more than a hundred thousand shares, he feared he would not show good judgment trading small; being right with a hundred shares hardly seemed worthwhile.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Stress, mental health & final years

### Q415. How did Livermore describe feeling "weaponless"?

**A:** Broke, in debt and wrong after years of success, he felt incapable of taking the offensive and said he could not describe how weaponless he felt.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Stress, mental health & final years

### Q416. What gap in his knowledge did Livermore recognize after the 1908 disaster?

**A:** He had learned a great deal about stock speculation but not nearly as much about the play of human weaknesses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q417. What did Livermore say about the reliability of the human mind?

**A:** That no mind is so machine-like it can be depended on to function with equal efficiency at all times; he learned he could not trust himself to stay unaffected by men and misfortunes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q418. Did money losses worry Livermore?

**A:** He said money losses never worried him in the slightest — but other troubles could and did.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q419. How did Livermore analyse his 1908 disaster?

**A:** He studied it in detail and had no difficulty seeing where he had been silly; he could spot the exact time and place of his error.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q420. Why did Livermore say a trader must know himself thoroughly?

**A:** Because making a good job of speculation requires knowing what you are capable of; learning what he was capable of "in the line of folly" was a long educational step.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q421. What did Livermore say about the "swelled head"?

**A:** He called it an expensive disease everywhere, but especially for a Wall Street speculator, and said a great many smashes by brilliant men can be traced directly to it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q422. How much did Livermore think it was worth paying to avoid the swelled head?

**A:** He sometimes thought no price was too high for a speculator to pay to learn what will keep him from getting a swelled head.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q423. Why did Livermore leave New York after the 1908 losses?

**A:** He was unhappy, did not want to trade because he was not in good trading trim, and hoped a change of scene would help him find himself again.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q424. What happened when Livermore went to Chicago after going broke in 1908?

**A:** A firm that had faith in his ability let him trade in a small way, and he began very conservatively, accepting that it would take longer to win back his fortune.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q425. How did Livermore react to Lucius Tucker's mysterious telegram?

**A:** He disliked the mystery and, having no money to waste on a pointless trip, telephoned to find out more; he went only because he trusted Tucker's friendliness.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q426. Why did Livermore always let the other person finish speaking before responding?

**A:** He wanted all the facts first. Hearing a full proposition let him decide yes or no at once, saving time and avoiding pointless debate.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q427. What did Livermore admire about banker James Stillman's listening technique?

**A:** Stillman listened in silence with an impassive face and kept looking at the speaker after he finished, which often led the person to offer better terms. Livermore said he kept silent mainly to learn all the facts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q428. How did Livermore initially size up Dan Williamson?

**A:** As a thorough gentleman with polished manners and a kindly smile — healthy, wealthy, socially trained, and therefore easily friendly and helpful.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q429. What did Livermore immediately understand about Williamson's offer?

**A:** That Williamson wanted to use Livermore's reputation as a short-selling plunger as a smoke screen for the selling of his rich clients — chiefly his brother-in-law, Alvin Marquand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q430. What did Livermore say about rumour-mongers blaming him for market declines?

**A:** After his big bear killing, gossips got into the habit of blaming him for every decline; he said that even years later, when the market was weak, people claimed he was raiding it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q431. How quickly did Livermore recover his skill at Williamson & Brown?

**A:** Fearing he had lost the knack, he found he had not: in three weeks he turned the $25,000 Williamson advanced into a profit of $112,000.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q432. What did Livermore call the mistake he regretted more than any other?

**A:** Letting Williamson refuse repayment of the $25,000. He should have insisted, freeing himself of obligation; instead the debt of gratitude led to years of suffering.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q433. How did Livermore describe his attitude to owing favours?

**A:** He said he was so constituted that he did not like to owe money or favours; money can be repaid with money, but favours must be repaid in kind — and such moral obligations can be very expensive, with no statute of limitations.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q434. What made Livermore happy while trading at Williamson's before things went wrong?

**A:** Not the money but losing "the habit of being wrong, of not being myself," which had played havoc with him for months.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q435. How did Williamson override Livermore's Chesapeake & Atlantic short?

**A:** He covered Livermore's short without asking and went long, saying he knew something Livermore could not know. Out of gratitude, Livermore gave in.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q436. What did Livermore say was "the undoing" of him at Williamson & Brown?

**A:** To subordinate his judgment to Williamson's desires — his feelings won over his judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q437. What did Livermore conclude about gratitude in trading?

**A:** That gratitude is something a decent man cannot help feeling, but he must keep it from completely tying him up.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q438. Why did Livermore stop trading on his own at Williamson's request?

**A:** Williamson asked him to lay off so he could get him out of debt; Livermore, liking him and fearing to seem unappreciative, could not refuse.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q439. How did Livermore feel about Williamson as a creditor?

**A:** He said you never saw a nicer or less importunate creditor — never a whimper, only encouragement and urging not to worry.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q440. What did Livermore say you must answer when someone bets for you with his money?

**A:** Only "Thank you" — whatever your market views — quoting Pat Hearne that "You can't tell till you bet!"

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q441. How did Livermore feel when he finally realized Williamson had used him?

**A:** It made him angry, and angrier still that he had not seen it sooner; he admitted he was sore at himself as much as at the firm.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q442. How did Livermore leave Williamson & Brown?

**A:** He simply told Williamson he was through and quit, without words with him or his partners — reasoning that arguing would do him no good.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q443. How did Livermore regard money lost in the market as a "tuition fee"?

**A:** He said whenever he lost money he considered he had learned something; the money went for tuition, because a man has to have experience and has to pay for it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q444. What hurt Livermore more than the money in the Williamson episode?

**A:** The loss of a great opportunity. The money lost can be made up, he said, but opportunities like the one he had then do not come every day.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q445. Why did Livermore call the Williamson arrangement worse than business with a relative?

**A:** Because his gratitude tied his hands: he had to do what Williamson in his kindness wished, which he called "Bad business!"

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q446. What were Livermore's "long lean years"?

**A:** 1911 to 1914, when the market flattened out, there was no money to be made, and he fell more heavily into debt than ever.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q447. What made Livermore's losses after Williamson so psychologically painful?

**A:** He said losing is not uncomfortable when it is not accompanied by a poignant vision of what might have been — and that was exactly what he could not stop dwelling on, which unsettled him further.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Stress, mental health & final years

### Q448. What did Livermore conclude about the number of a speculator's weaknesses?

**A:** That the weaknesses to which a speculator is prone are almost numberless.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q449. How did Livermore separate acting well as a man from acting well as a speculator?

**A:** He said it was proper for him as a man to act as he did out of decency, but improper and unwise for him as a speculator to let any consideration make him act against his own judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q450. What is the meaning of Livermore's "Noblesse oblige — but not in the stock market"?

**A:** Obligations of honour and gratitude have no place in trading decisions, because the tape is not chivalrous and does not reward loyalty.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q451. Did Livermore believe he could have behaved differently with Williamson?

**A:** He doubted it, saying he could not make himself over just because he wished to trade in the stock market — yet business is business, and his business was always to back his own judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q452. What did Livermore eventually believe Williamson's real motive was?

**A:** To keep him from trading as an active bear while Williamson quietly liquidated the speculative holdings of his ill brother-in-law Alvin Marquand and later his estate.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q453. How did Livermore rank the Williamson experience among his career episodes?

**A:** He called it the most interesting and most unfortunate of all his experiences as a stock operator, a lesson bought at a disproportionately high price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q454. How long did Livermore say the Williamson episode delayed his recovery?

**A:** Several years; he said five years is a long time for a man to be poor, whether young or old.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q455. What did Livermore say he could more easily do without than a market to come back on?

**A:** The yachts — he said he could do without them far more easily than without a market in which to recover.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q456. How did Livermore describe Dan Williamson's psychological skill?

**A:** As shrewd, farsighted and daring: a man who could detect the vulnerable spot in anyone and plan cold-bloodedly to hit it, rendering Livermore harmless in the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q457. Did Livermore believe Williamson cheated him of money?

**A:** No. He said Williamson did not actually do him out of any money and was to all appearances very nice about it; he loved his sister, Mrs. Marquand, and did his duty toward her as he saw it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q458. What does Livermore's comment "I do not speak boastfully" reveal in the Williamson story?

**A:** Even while explaining that his bear trading could have cost the Marquand estate millions, he took care to present it as fact rather than boasting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q459. Why did Livermore doubt he would know when to take profits on small trades?

**A:** After years of taking big profits on big lines, he was not sure he would recognize the right time to take profit on a small one.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q460. How did Livermore describe the role of his earlier mistakes?

**A:** As mistakes that "really served to pave the way for greater successes" — until the 1908 disaster left him worse off than when he began.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q461. How deep in debt was Livermore when he left New York in 1908?

**A:** He was "worse than broke," owing over $100,000 spread among various brokers.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q462. How did Livermore feel on the train back to New York to meet the mysterious banker?

**A:** Anxious and doubtful: more than once he feared nothing would happen and he would be out his fare and his time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q463. Why didn't Livermore challenge Lucius Tucker about the expected job offer?

**A:** He suspected he would be offered a branch-office job he would refuse, but decided to wait until the offer was made before turning it down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q464. With what attitude did Livermore enter Dan Williamson's office?

**A:** He said he prepared to listen and then to say no.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q465. Why did Livermore accept Williamson's offer so quickly?

**A:** He said he did not have to reflect: he saw at a glance a chance to come back, and come back quickly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q466. Was Livermore suspicious of Williamson's generosity at first?

**A:** Yes. He knew the firm was too rich to need anyone's business, let alone to supply margin money, and concluded "there must be a reason."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q467. How strongly bearish was Livermore when he shorted railroad stocks at Williamson's?

**A:** Bearish on the whole market, he said, but "not violently or insanely bearish" — enough to feel comfortable with a moderate short line.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q468. Why did Livermore not dismiss Williamson's Chesapeake & Atlantic advice as an ordinary tip?

**A:** Because it came from the brother-in-law of the railroad's chairman — a source whose authority, together with his kindness, made it hard to refuse.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q469. How much control did Livermore have over the trades Williamson made for him?

**A:** Almost none: the accounts were numbered and Williamson gave no details, so Livermore learned of the trades only when told his debts had been wiped out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q470. How did Livermore finally realize he had been used?

**A:** After his debts were mysteriously erased several times, he began to look at his case from a different angle and "finally tumbled" to Williamson's purpose.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q471. How did Livermore cope with the years of lost opportunity after Williamson & Brown?

**A:** He said he was young enough to wait with patience for the "strayed millions" to come back, though five years of poverty was hard to relish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XIV

### Q472. How did Livermore describe the flat markets of his lean years?

**A:** As a market in which "not even a skunk could make a scent" — no opportunity for profit no matter how carefully he traded.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q473. Where did Livermore place the blame during his years of struggle?

**A:** He convinced himself that whatever was wrong was wrong with him and not with the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q474. What did Livermore identify as the main obstacle to trading during his debt years?

**A:** Worry over his debts: he recognized that the strain of owing money kept him from thinking and trading clearly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Stress, mental health & final years

### Q475. Why did Livermore decide to go through bankruptcy?

**A:** To free his mind from the burden of debt so he could trade properly again, despite the personal shame he associated with bankruptcy.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q476. How did Livermore handle his creditors before bankruptcy?

**A:** He spoke openly with them about his situation; most agreed to release him, though a couple did not.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q477. How did Livermore restart after bankruptcy with Bethlehem Steel?

**A:** He waited patiently for the right moment, bought only when the stock was ripe, and the trade succeeded — giving him a fresh start.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q478. What did Livermore say about the importance of starting right?

**A:** That there is a great deal in starting right in any enterprise; after his Bethlehem deal he did so well you would not have believed it was the same man trading.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q479. What is Livermore's saying about "marrying" one side of the market?

**A:** A man does not have to marry one side of the market till death do them part — he should switch from bull to bear when conditions change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q480. What did Livermore learn about covering very large short positions?

**A:** That even in a bear market a man cannot always cover a huge line — such as 120,000 shares — without putting the price up on himself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q481. How did Livermore feel about repaying his debts after recovering?

**A:** He repaid everyone, finding great satisfaction in fully honouring obligations that bankruptcy had legally released.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q482. Why did Livermore buy annuities and set up trusts after recovering?

**A:** Because he knew himself: he said a man will spend anything he can lay his hands on, so he locked money away where market losses could not reach it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q483. What resolve did Livermore make after his recovery in 1915–1916?

**A:** Never again to be financially vulnerable — protecting his family's security through annuities and trusts independent of his speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q484. How did Livermore adjust as the 1915–1916 bull market weakened?

**A:** He shorted stocks that had stopped advancing while keeping longs in stronger ones, and moved entirely bearish once the market turned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q485. What did Livermore say about history repeating in Wall Street, in Chapter XIV?

**A:** That nowhere does history indulge in repetitions so often or so uniformly as in Wall Street.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q486. What must a trader know besides conditions, precedents, the public and his brokers?

**A:** Himself: Livermore said a trader must also know himself and provide against his own weaknesses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q487. What did Livermore advise about selling at the top?

**A:** Never try to sell at the top — it isn't wise; sell after a reaction if there is no rally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q488. When did Livermore say it is wise to cover shorts in a bear market?

**A:** Whenever complete demoralization suddenly develops.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q489. How did Livermore say bull markets end?

**A:** Not in one grand blaze of glory nor with a sudden reversal: a market often ceases to be a bull market long before prices generally begin to break.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q490. What warning sign told Livermore the 1916 bull market was over?

**A:** One after another, the market's leaders reacted several points from their tops and, for the first time in many months, did not come back.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q491. What did Livermore say the tape owes a trader when a stock goes against the trend?

**A:** Nothing more than a signal: the experienced trader must not expect the tape to become a lecturer, but should listen for it to say "Get out!" rather than wait for it to submit a legal brief.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q492. How did Livermore respond when unexpected news broke the market in his favour?

**A:** He covered his shorts at once, saying that when something you did not count on happens, you should use the opportunity "a kindly fate" offers — a big break gives a big market in which to turn paper profits into real money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q493. How did Livermore cope emotionally with falling from millions and yachts to debt?

**A:** He said he did not go about bewailing the descent and did not fill up with self-pity, though he did not enjoy the situation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q494. Did Livermore wait for "time and Providence" to end his troubles?

**A:** No. He said he did not propose to wait patiently for time and Providence to end his discomforts; instead he studied his problem.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q495. What reasoning gave Livermore hope during his debt years?

**A:** The only way out was to make money by trading successfully; he had run a shoestring into hundreds of thousands before, and sooner or later the market would offer him an opportunity.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q496. What did Livermore realize his problem called for in 1914?

**A:** Not reading the tape but reading himself — he concluded coldly that he could accomplish nothing useful while he was worried.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q497. Why did Livermore say adequate capital matters psychologically?

**A:** Without enough margin he could not take the cold-blooded, dispassionate attitude that comes from being able to afford a few small losses while testing the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q498. How did Livermore describe the stakes of his 1915 comeback?

**A:** As the most critical period of his career: if he failed, there was no telling where or when he might get another stake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q499. Why did Livermore stay away from his broker's office for six weeks in 1915?

**A:** He feared that, knowing he could buy five hundred shares, he might be tempted to trade at the wrong time or in the wrong stock — so he removed the temptation and simply read the tape.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q500. Why did Livermore wait for Bethlehem Steel to cross 100 before buying in 1915?

**A:** Though "morally certain" it would rise, he had to win on his very first play, so he waited for the confirmation of its crossing par.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q501. How did Livermore watch for the end of the 1915–1916 bull market?

**A:** With his eyes open but without fixating: he was not interested in guessing which quarter the warning would come from, so he did not stare at one spot.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q502. Did past profits from one side of the market earn Livermore's loyalty?

**A:** No. He said that a bull or bear market having been generous to him was no reason to stick to that side once he received the warning to get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q503. How did Livermore trade the transition from bull to bear in 1916?

**A:** He shorted the former leaders that had stopped advancing and bought the new leaders; when those also stalled, he sold them and shorted them too.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q504. Why didn't Livermore turn fully bearish as soon as he saw the bull market ending?

**A:** He saw no sense in being "more royalist than the king," especially too soon; the tape showed only patrols of the bear army, so it was time to get ready, not to plunge.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q505. How did Livermore view lucky accidents in the market?

**A:** He said that in thirty years he had found such accidents usually run along the line of least resistance on which he had based his position.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q506. Why did Livermore lose on cotton when the German peace note surprised the market?

**A:** In stocks and wheat he was positioned with the line of least resistance, so the surprise helped; in cotton he had bet on an outside event — President Wilson's peace efforts — and that bet failed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q507. How did Livermore plan to repay his creditors after his comeback?

**A:** Not in driblets or to one man at a time, but in full to all at once — so he kept trading as big as possible while the market was favourable, untroubled by making them wait a few months more.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q508. How did Livermore size his short line while the 1916 market was turning?

**A:** He built it gradually over about a month to sixty thousand shares — not a heavy line, he said, because the market was not yet definitely bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XV

### Q509. What did Livermore rank high among the hazards of speculation?

**A:** The happening of the unexpected — "I might even say of the unexpectable."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q510. How did Livermore view risk in life generally?

**A:** He said life itself, from the cradle to the grave, is a gamble — and that there are certain chances even the most prudent man is justified in taking.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q511. How did Livermore feel about losses caused by genuinely unforeseeable events?

**A:** He accepted them pragmatically, much like damage from an uncontrollable storm — part of the gamble of life rather than a reason for bitterness.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q512. How did Livermore distinguish unforeseeable losses from losses caused by others' dishonesty?

**A:** He accepted the first as part of the game, but resented being deprived of a fair result by deceit or unfair play from opponents.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q513. What value did Livermore place on fair play in trading?

**A:** He insisted "fair play is fair play," said he tried to stay above dishonest methods, and regarded a good reputation for fair dealing as paramount, even when it cost him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q514. What did Livermore believe about certainty in speculation?

**A:** That you cannot be dead sure of anything in a speculative operation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q515. How did Livermore describe the size of his commitments relative to his resources?

**A:** He said he traded in accordance with his means and always left himself an ample margin of safety.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q516. How did Livermore regard his long coffee position during World War I?

**A:** After carrying it for months without result, he came to consider it more of an investment than a speculation, convinced that shrinking supplies would eventually lift prices.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q517. What new hazard did the coffee episode reveal to Livermore?

**A:** Just as his coffee profits appeared, government price-fixing — driven by accusations of profiteering — wiped them out, showing that public opinion and official intervention can defeat a correct analysis.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q518. How did Livermore react to losing his coffee profit to government action?

**A:** He remained convinced his analysis had been right; what galled him was being deprived of the reward for being right by an intervention based on perception rather than market fundamentals.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q519. What did Livermore say about the public's belief in bear raids?

**A:** He repeated that no manipulation can put stocks down and keep them down; prices fall and stay down because of real conditions, not because of a bear's selling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q520. Why did Livermore say he loses money?

**A:** Because sometimes he does not see all the facts clearly or early enough, or does not reason logically — and whenever that happens he is wrong, and being wrong always costs him money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q521. How did Livermore describe the basic justice of speculation?

**A:** The punishment for being wrong is to lose money; the reward for being right is to make money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q522. How did Livermore describe so-called "battles of business"?

**A:** He said what playwrights call battles of business are not fights between human beings but merely tests of business vision.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q523. How did Livermore bear losses caused by events nobody could foresee?

**A:** He said he thought no more vindictively of them than of an inconveniently timed storm; what happened because he lacked the gift of second sight he could bear undisturbed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q524. Why did Livermore refuse to recount the times his trust was betrayed?

**A:** He said he could cite a dozen instances where he was the victim of his belief in the sacredness of the pledged word or a gentlemen's agreement, but would not, because no useful purpose would be served.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q525. Did Livermore see his business as a fight against other people?

**A:** No. He called the "battlefield" image of Wall Street dramatic but misleading: he never fought individuals or cliques; he merely differed in opinion — in his reading of basic conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q526. Whose "recipe for success" did Livermore say he followed in sticking to facts?

**A:** Bernard M. Baruch's: try to stick to facts and facts only, and govern your actions accordingly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q527. What did Livermore object to, if not paying for his mistakes?

**A:** He said no reasonable man objects to paying for his mistakes — there are no preferred creditors in mistake-making — but he objected to losing money when he was right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q528. When did Livermore say a profit can be counted safe?

**A:** Only when it is deposited in your bank to your credit — speculation's hazards repeatedly remind a man not to count it sooner.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q529. How did Livermore respond after nine months of losses on coffee?

**A:** Sure his views were sound and that he had only been wrong on timing, he sold out at a big loss and soon bought three times as much in longer-dated contracts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q530. How confident was Livermore in his coffee deal before government intervention?

**A:** Extremely: he said the rise seemed so sure and logical that he figured he simply could not help making several millions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XVI

### Q531. What did Livermore say about people's appetite for tips?

**A:** "TIPS! How people want tips!" He observed that people crave not only to get tips but also to give them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q532. What human motives did Livermore see behind tip-giving and tip-taking?

**A:** A mixture of greed and vanity — the hope of easy profit on one side and the pleasure of seeming knowledgeable on the other.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q533. How did Livermore describe his own attitude to trading on tips?

**A:** He called trading on tips the height of foolishness and said he supposed he simply was not built the way a tip-taker is.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q534. What did Livermore say really drives tip-takers?

**A:** Not so much greed blinded by eagerness as "hope bandaged by the unwillingness to do any thinking."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q535. What did Livermore say about the belief in miracles?

**A:** That the belief in miracles all men cherish is born of an immoderate indulgence in hope.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q536. What are Livermore's "hope cocktails"?

**A:** His image for tips: people take tips not because they are fools but because they enjoy the intoxicating hope that tips provide.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q537. What did Livermore mean by "the farther away the source the purer the tip"?

**A:** It was irony: people tend to trust a tip more the more remote and mysterious its origin, though distance makes it less verifiable, not more.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q538. What was "Old Baron Rothschild's recipe" that Livermore endorsed?

**A:** Rothschild reportedly said making money was easy because he never bought at the bottom and always sold too soon — a rule Livermore said applied with even greater force to speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q539. What does the Borneo Tin story show about tips and promoters?

**A:** Livermore described promoters running up a new stock and a promoter giving a tip on it to Mrs. Livingston, illustrating how tips circulate from interested parties whose aims differ from the recipient's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q540. What happened when Mrs. Livingston acted on a promoter's tip?

**A:** Encouraged by the promoter's assurance, she put money into Borneo Tin, while Livermore himself, being bearish, was selling the stock — an ironic illustration of the dangers of tips even inside his own household.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q541. Why do tips from company insiders often fail, according to the anecdotes in Chapter XVI?

**A:** Livermore recounts traders misled by directors' assurances: insiders may encourage buying while their own interests lie elsewhere, so their tips cannot be relied on.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q542. What alternative to tips did Livermore advocate in Chapter XVI?

**A:** Personal investigation and independent judgment, with skepticism toward anything that substitutes someone else's word for one's own analysis.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q543. How did the Borneo Tin promoters' greed affect the stock's debut?

**A:** Eager to cash in, they raised the offering price repeatedly as it opened, then struggled to sell their holdings as public demand dwindled.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q544. What happened to the broker who followed his father-in-law's tip on G. O. H.?

**A:** Livermore recounts that the tip, though it came from family, cost the broker money — another example of tips failing regardless of their source.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XVII

### Q545. How did Livermore regard his friend's stories about his "hunches"?

**A:** A friend liked to tell embellished tales — including one involving a black cat — attributing his success to mysterious hunches; Livermore attributed such decisions to observation and experience instead.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q546. What did Livermore say gives "the best tips of all"?

**A:** Observation. He said experience is apt to be a steady dividend payer and that observation gives you the best tips of all.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q547. What did Livermore say mathematical ability alone cannot do?

**A:** A man may have great mathematical ability and unusually accurate observation yet fail in speculation unless he also has experience and memory.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q548. How did Livermore compare a trader's training to a physician's?

**A:** He likened the trader's long accumulation of observations and experience to a physician's rigorous education — skill built from study and practice, not luck.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q549. Why did Livermore buy 20,000 shares of U.S. Steel on the first day of a bull move?

**A:** Because the stock "did act right"; its behaviour confirmed his judgment, whereas Utah Copper, which acted poorly, made him cautious.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q550. What is the difference between a hunch and an informed feeling in Livermore's account?

**A:** He admitted feeling uneasy until he acted, but explained his decisions as responses to observed market behaviour rather than fleeting intuition.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q551. How did Livermore use group behaviour among stocks?

**A:** He observed that stocks in a group tend to move together; when Chester Motors lagged its group in a bull market, he took the delay as a warning and sold it short.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q552. What does "When the man who ought to want a stock doesn't want it, why should I want it?" mean?

**A:** If those best placed to know a stock's value — its natural buyers or insiders — are not buying, an outsider has no business buying it either.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q553. What tape behaviour convinced Livermore a stock was strong?

**A:** When heavy selling produced only a brief reaction, followed almost instantly by a rally to a new high for the move, he read it as genuine underlying demand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q554. What did Livermore say can and cannot be passed on to others?

**A:** You can transmit knowledge — your collection of facts — but not your experience; and a man may know what to do and still lose money if he does not do it quickly enough.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q555. On what four things did Livermore say a successful trader must depend?

**A:** Observation, experience, memory and mathematics — observing accurately and remembering at all times what he has observed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q556. Why did Livermore say a trader must bet on probabilities rather than the unexpected?

**A:** However convinced he may be of human unreasonableness or that the unexpected happens often, he cannot bet on it; he must try to anticipate probabilities.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q557. What lets a trader act instantly when the unexpected happens?

**A:** Years of practice, constant study and always remembering — which prepare him to act on the instant whether the unexpected or the expected comes to pass.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q558. How did Livermore describe the habit of keeping informed?

**A:** Like a physician keeping up with science, the wise trader never stops studying general conditions; after years at the game, keeping posted becomes a habit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q559. What medical analogy did Livermore use for reading market behaviour?

**A:** He said the way a market behaves is like a patient's temperature and pulse, or the colour of the eyeballs and coating of the tongue — signs an experienced eye can read.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q560. What rule about group leaders did experience teach Livermore?

**A:** To beware of buying a stock that refuses to follow its group leader.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q561. How did Livermore describe his habit of watching for the end of a bull market?

**A:** He did not look for the end on any fixed date — that was beyond his power — but was always on the watch for the tip-off, which had become a business habit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q562. How did Livermore explain his decision to sell out at the top in Chapter XVII?

**A:** He suspected the high prices made him think of his large paper profit the day before, and his subconscious mind worked on it overnight; next morning he saw a huge market able to absorb his selling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q563. When did Livermore say the opportunity to make profits real usually comes?

**A:** Usually at the end of the move — and he insisted that recognizing it was neither tape reading nor a hunch, but experience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q564. Did Livermore think selling a small position takes less courage than selling a large one?

**A:** No. He said it is no wiser or braver to sell fifty shares than fifty thousand — the difference is that fifty shares can be sold in any market without breaking the price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q565. How painful did Livermore say it is to give back paper profits?

**A:** He said a paper profit that looks so nice hurts as much to lose as if you actually had it safe in the bank.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q566. Why do experienced traders seem to act on instinct, according to Livermore?

**A:** Like a seasoned physician, they diagnose from years of observation and act instantly, so people think it instinctive — but he said it isn't automatism; it is experience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q567. What did Livermore say about "hunches and the mysterious ticker-sense"?

**A:** That they have little to do with success: an experienced trader may act too fast to state his reasons, but the reasons are real, built from facts collected over years.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q568. What did Livermore say the professional attitude enables a trader to do?

**A:** To beat the game — "at times!" — a deliberate reminder that even professionals win only sometimes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q569. Why did Livermore value memory and mathematics?

**A:** He said they helped him greatly, because Wall Street makes its money on a mathematical basis — by dealing with facts and figures.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q570. What railroad image did Livermore use for getting out of danger?

**A:** If he saw a train coming at sixty miles an hour he would not keep walking on the ties — he would sidestep, without even patting himself on the back for being so wise and prudent.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XVIII

### Q571. What did Livermore say about history in Wall Street, in Chapter XVIII?

**A:** That history repeats itself all the time in Wall Street.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q572. What did Livermore say a speculator must have to stand firm against manipulators?

**A:** Faith in himself and in his judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q573. What did Livermore mean by "Knowledge is power and power need not fear lies"?

**A:** That a trader who truly understands his position need not be frightened by rumours — not even when manipulated prices on the tape seem to contradict him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q574. How did Livermore behave when insiders tried to squeeze his Tropical Trading short?

**A:** He stood pat throughout because he knew his position was sound, rather than panicking at insiders' attempts to run the price up.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q575. How did Livermore counter the Tropical Trading insiders' rally?

**A:** He sold short a related company's stock, expecting the pressure to weigh on Tropical Trading — and the stock declined after the insiders' rally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q576. To what did Livermore credit his Tropical Trading profit?

**A:** To "a dividend declared by my faith in my judgment and not by my cleverness or by my vanity."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q577. Was Livermore permanently bearish on Tropical Trading after his short profit?

**A:** No. When he later saw a shift in buying behaviour, he went long and profited as the stock rose — reflecting his willingness to change sides with the evidence.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q578. What did Livermore say was his strongest ally against shrewd insiders?

**A:** Conditions: the Tropical Trading insiders were able men and shrewd traders, but "facts are facts and the strongest of all allies are conditions."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q579. How did Livermore, quoting Dickson G. Watts, define a speculator's courage?

**A:** Courage is merely confidence to act on the decision of one's mind.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q580. Why did Livermore say he could not fear being wrong?

**A:** Because he never thought he was wrong until he was proven wrong — and he felt uncomfortable unless he was capitalizing on his experience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q581. What told Livermore whether his market position was correct?

**A:** Not the market's course at any moment, but the character of the advance or decline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q582. How did Livermore explain both his rise and his falls?

**A:** He said he could only rise by knowledge, and if he fell it must be by his own blunders.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q583. What did Livermore remind himself his business was when he caught himself judging others?

**A:** To trade — to stick to the facts before him, not to what he thought other people ought to do.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XIX

### Q584. What did Livermore say remains valuable despite changes in market methods?

**A:** The study of the psychology of speculators: weapons change, but strategy remains strategy, on the Stock Exchange as on the battlefield.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q585. What assumption did Livermore call the clearest summing-up of successful speculation?

**A:** A line he quoted from Thomas F. Woodlock: the principles of successful speculation rest on the supposition that people will continue to make the mistakes they have made in the past.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q586. What did Livermore identify as the appeal of every boom?

**A:** The gambling instinct, aroused by cupidity and spurred by widespread prosperity — the sucker's age-old wish to get something for nothing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q587. What did Livermore say about people who look for easy money?

**A:** That they invariably pay for the privilege of proving conclusively that easy money cannot be found on this sordid earth.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q588. What drove many old-time operators to reckless ventures, according to Livermore?

**A:** Vanity and the desire for recognition, which pushed even experienced men into risky schemes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q589. Did Livermore think the tactics of Daniel Drew and Jay Gould still applied?

**A:** He considered their methods largely obsolete under modern conditions, though the human motives behind them — greed and fear — remained the same.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q590. What did Livermore observe about old manipulative devices such as wash sales and matched orders?

**A:** That despite being outlawed, they had been used and sometimes backfired spectacularly on those who employed them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q591. What did historic corners by Vanderbilt and Gould illustrate for Livermore?

**A:** The risks and rarity of success in cornering stocks — even legendary operators' corners showed how dangerous such campaigns could be.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q592. What couplet did Commodore Vanderbilt throw back at Daniel Drew?

**A:** When Drew, squeezed in Erie, begged for mercy, Vanderbilt quoted Drew's own rhyme: he that sells what isn't his must buy it back or go to prison — a lesson in hubris that Livermore retold.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q593. How did Livermore describe the cycle linking vision, money and power?

**A:** Vision without money means heartaches; with money it means achievement, which means power, which means money, which means achievement — "over and over and over."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q594. What "human factors" did Livermore say are profitable to study?

**A:** The ease with which people believe what it pleases them to believe, and how they let themselves — even urge themselves — be swayed by greed or by the costs of their own carelessness.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XX

### Q595. How did Livermore regard James R. Keene?

**A:** As the best manipulator of his time, admired for the boldness and skill of his market operations, notably in U.S. Steel and Sugar.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q596. How did Livermore define manipulation in Chapter XX?

**A:** As skilled market activity aimed at selling stock effectively — creating activity and public interest so a large block can be distributed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q597. What did Livermore say about how manipulated stocks are sold to the public?

**A:** That stocks are manipulated to the highest point possible and then sold to the public on the way down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q598. What is the difference between "selling" and "distributing" stock, according to Livermore?

**A:** He said it is not merely a question of selling but of distributing — placing stock widely with buyers without collapsing the price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q599. What did Livermore call the greatest publicity agent in the world?

**A:** The ticker — and the best advertising medium, the tape. He described manipulation as the art of advertising through the medium of the tape.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q600. What proverb did Livermore apply to failed manipulations?

**A:** When inexperienced manipulators fail to unload at the top, old-timers say you can lead a horse to water but cannot make him drink.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q601. Did Livermore consider manipulation inherently crooked?

**A:** He said there was nothing very mysterious or crooked about the process when its object was selling stock in bulk — provided it was not accompanied by misrepresentation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q602. What distinction between strategy and tactics did Livermore draw in describing Keene?

**A:** Strategy is the long-range plan for a campaign; tactics are the day-to-day decisions made in response to the market's behaviour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q603. When does a manipulation end, according to Livermore?

**A:** When the stock stops responding as intended — the market's response is the final judge, even for a manipulator.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q604. How did Keene support stocks during his manipulations, according to Livermore?

**A:** He bought on downturns to steady prices and prevent panic selling, balancing buying and selling to keep a favourable market climate.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q605. How did Livermore once regard stock manipulation, before he understood it?

**A:** As a well-dressed form of thimble-rigging — a higher-class version of the tricks bucket shops had tried on him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q606. What did Livermore think of most talk about manipulation?

**A:** That it consisted largely of surmises and suspicions — guesses rather than intelligent analysis.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q607. What did Livermore say happened to many great traders of the past?

**A:** They were "kings in their day — for a day": the ticker raised them into financial fame, but the little paper ribbon was not strong enough to keep them there long enough to be remembered.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q608. What did Livermore say was Keene's real reward for marketing U.S. Steel?

**A:** He was assured Keene's fee consisted of the pleasure he got from the work — though Keene also made millions trading in the market he helped create.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q609. How did Keene respond when Rogers sent him a small check after the Amalgamated campaign?

**A:** Keene returned the $200,000 check with a polite note saying he was not a stock broker and was glad to have been of service — an act of pride Livermore clearly admired.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q610. What did Livermore say about manipulators being misunderstood?

**A:** That a manipulator is easily misunderstood by his associates, who do not see his needs as he does — something he said he knew from his own experience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q611. How did Keene's mood vary with winning and losing, according to his secretary?

**A:** When the market went his way, Keene was irascible and sardonic; when he was losing, he was in the best of humour — agreeable, polished and witty.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q612. Which qualities of a great speculator did Livermore see in Keene?

**A:** He did not argue with the tape, was utterly fearless but never reckless, and could turn around in a twinkling if he found he was wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q613. What did Livermore say about people whose "gait" is quicker than the crowd's?

**A:** There are men whose gait is far quicker than the mob's, and they are bound to lead no matter how much the mob changes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q614. What did Livermore say a modern manipulator must do besides make a stock look strong?

**A:** Make it actually be strong: the truer the story told by the tape, the more convincing the advertising — so manipulation must rest on sound trading principles.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q615. How do losing speculators treat manipulators, according to Livermore?

**A:** The speculator is "a devil of a clever fellow" when he wins, but when he loses he says the other fellow was a crook — Livermore had little sympathy for such blame-shifting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q616. What do floor traders want, according to Livermore?

**A:** Activity: they will buy or sell any stock at any level if there is a free market in it, wanting not a big profit but a quick one.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q617. What is the trading public always looking for during a decline?

**A:** A rally — which, together with short covering, is why a skilled operator can sell large amounts on the way down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q618. Why did Livermore prefer a stock to be widely held?

**A:** It is better in every way — and better for the market in it — for a stock to be held by a thousand people than by one man.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q619. Did Livermore follow a rigid system as a manipulator?

**A:** No. He said he neither had nor adhered to an inflexible system, modifying his terms and methods according to circumstances.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q620. How did Livermore structure his pay as a manipulator?

**A:** His fee was contingent on success, and he did not ask clients to finance his operations — he would not undertake work unless he saw his way clear to a profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q621. Did Livermore admit failures in his manipulation work?

**A:** Yes. He said that in one or two deals that year he had not been fortunate and made no profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q622. What did Livermore never forget while manipulating a stock?

**A:** To be a stock trader: his problems as a manipulator were the same as those he faced as an operator, and he followed the line of least resistance either way.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q623. What surprised Livermore about selling stock on a decline?

**A:** He said it was perfectly astonishing how much stock a man can get rid of on a decline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q624. What was Livermore's rule when a manipulated stock stops acting as it should?

**A:** Quit. Don't argue with the tape and don't try to lure the profit back — "quit while the quitting is good — and cheap."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q625. How did Livermore feel while a manipulated stock kept rising on his buying?

**A:** Confident: as long as it went up on his buying he knew all was well and would buy with his own money "without fear," exactly as with any stock acting that way.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q626. How did Livermore describe the 1901 market Keene worked in?

**A:** Not merely a big bull market but a boom — and "a state of mind not likely to be seen again."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q627. What did the Amalgamated Copper episode show Livermore about expertise?

**A:** That some tasks require a specialist: even Rogers and Rockefeller, with vast resources and experience, had to turn to Keene to sell their stock.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q628. What did Livermore say about the rewards of manipulation in his day compared with Keene's?

**A:** They were smaller, because it was no longer pioneer work — "and therefore it is not pioneer's pay."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q629. What does the Jay Gould–Western Union story show about traders' overconfidence?

**A:** When Gould's agent openly bid for the stock, traders laughed at what they took for a crude trick and cheerfully sold him all he wanted — outsmarting themselves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q630. How did Livermore describe his professional knowledge of stocks offered to him?

**A:** He said it was his business to know about a stock and what it represented — "That is how I make my living."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q631. How did Livermore view fairness to the clients who hired him?

**A:** If his skill was what they were paying for, they ought to get value — when he profited from a successful operation, his clients profited too.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q632. Why did Livermore show buying support for a stock on the way down?

**A:** To make plain there was demand on declines, which checks reckless short selling by professionals and panic liquidation by frightened holders.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q633. Which kind of speculator did Livermore say an orderly advance encourages?

**A:** The conservative speculators, who are more numerous than the reckless room traders.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q634. What did Livermore note about suspicion among pool members?

**A:** That there was often talk of treachery on both sides — manipulators and their associates easily misjudge each other's needs.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXI

### Q635. How did Livermore prefer to explain abstract principles?

**A:** Through concrete examples; he remarked that generalities seldom work and turned to the Imperial Steel case to illustrate manipulation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q636. Why did Livermore feel he could "conscientiously" manipulate Imperial Steel?

**A:** After investigating, he satisfied himself the stock had real value and that a higher price would be justified, so he saw no reason not to undertake the bull operation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q637. What misconception about manipulators did Livermore correct?

**A:** People think a manipulator can do anything; he said flatly that he can't.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q638. What did Livermore treat as a sufficient signal to sell during a manipulation?

**A:** When a stock fails to respond adequately to buying — he said you need no better tip to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q639. Why did Livermore prefer a stock to fall on the pool's selling rather than later?

**A:** He said it is better for it to go down now on the pool's own selling than to break next month on someone else's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q640. What did Livermore say about doing things "wrong end to"?

**A:** That there is never much money in it — not in the stock market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q641. What did Livermore say about the public's profits in booms?

**A:** The big money in booms is always made first by the public — on paper. And it remains on paper.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q642. What arrangement led Livermore to manipulate Imperial Steel?

**A:** A member of the Imperial Steel syndicate approached him to make a market for the stock, offering a substantial interest in exchange for his services.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q643. How did Livermore build market interest in Imperial Steel without wild price swings?

**A:** He bought at prevailing prices and absorbed offerings, buying on dips and selling on rises, letting rising activity and natural demand draw the public in.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q644. How did Livermore say successful promoters often react when the market defies them?

**A:** Surprisingly often they behave peevishly, take the market's behaviour as a personal slight, and lose money by first losing their temper.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q645. Why do promoters and the public miss the end of booms, according to Livermore?

**A:** Being human, they are unwilling to see the end of a boom; "the top is never in sight when the vision is vitiated by hope."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q646. How does the average man's idea of a stock's "top" keep shifting, according to Livermore?

**A:** He thinks 30 must be the top, then 50, then 75; thinking of prices rather than values and governed by fears rather than conditions, he finally stops believing there must be a limit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q647. How do outsiders who avoid buying at the top still lose, according to Livermore?

**A:** They make up for their caution by not taking profits — so their boom gains stay on paper.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXII

### Q648. Why did Livermore agree to help Jim Barnes market Consolidated Stove?

**A:** Barnes was a close friend and his principal broker who asked a significant favour; despite hesitations and other obligations, Livermore consented.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q649. What mistake did the Consolidated Stove promoters make?

**A:** They misjudged market conditions and overestimated the public's appetite for new stock, assuming early oversubscription meant the market would easily absorb their shares.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q650. How did Livermore stabilize Consolidated Stove before selling?

**A:** He negotiated with other large holders to act together in a syndicate, reducing the danger of sudden selling and rebuilding confidence.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q651. Why did Livermore call Consolidated Stove his most successful manipulation?

**A:** If the best manipulation achieves its end at the least cost to the manipulator, this one qualified: he sold the needed shares without extensive prior buying.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q652. How did the original Consolidated Stove holders react after Livermore sold their stock?

**A:** Some were dissatisfied that he had not pushed the price higher — an illustration of how people's expectations grow once they are relieved of danger.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q653. What did Livermore say about anger, in Chapter XXII?

**A:** That getting angry doesn't get a man anywhere.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q654. What did Livermore say the absence of inside support usually signals?

**A:** It is generally taken as a pretty good bear tip.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q655. What does the Josh Wolff "Balzac" anecdote show?

**A:** When asked at dinner what he thought of Balzac, the trader replied he never traded "them Curb stocks" — Livermore told it with amusement at a speculator whose world began and ended with the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q656. What did Livermore observe about the wartime stock boom in Chapter XXII?

**A:** Younger bankers and aggressive promoters flourished, with banks financing many ventures — including some run by inexperienced people — on the strength of favourable conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q657. What pressure hung over the Consolidated Stove promoters?

**A:** A bank loan of about four million dollars secured by the stock, which forced them to sell a large block in a weakening market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q658. Why did Livermore sell a large holding on the way down rather than first pushing the price up?

**A:** Because on the way down he could reach buyers who always argue a stock is cheap when it sells fifteen or twenty points below a recent top — people anchored to the old high.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q659. What did Livermore realize about the Consolidated Stove stock he agreed to sell for Jim Barnes?

**A:** It was a waterlogged stock to be sold in a bull market about to breathe its last — something he, Barnes and the bank all knew, though the newspapers said nothing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q660. What image did Livermore use for the large holders' overhanging stock?

**A:** He called their two hundred thousand shares "the sword of Damocles" hanging over the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q661. What did Livermore observe about friendship when bankers tightened credit at the end of the war boom?

**A:** Intimate friends were suddenly asked to pay off loans "as though they had never played golf with the president" — friendship gave way to the bank's interests.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q662. How did Livermore feel about the lasting anger of the Consolidated Stove holders?

**A:** He said they were still angry and he was not, because getting angry doesn't get a man anywhere.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXIII

### Q663. Did Livermore believe speculation could be stopped by warnings?

**A:** No. He said speculation in stocks will never disappear, that it is not desirable that it should, and that it cannot be checked by warnings about its dangers.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q664. What did Livermore say about guessing wrong despite experience?

**A:** You cannot prevent people from guessing wrong however able or experienced; carefully laid plans miscarry because the unexpected and even the unexpectable will happen.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q665. What did Livermore name as the speculator's deadly enemies?

**A:** Ignorance, greed, fear and hope — enemies that no statute books or exchange rules can eliminate from the human animal.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q666. What did Livermore believe would greatly reduce the public's losses?

**A:** Banning anonymous bullish statements — he was convinced most bullish articles quoting unnamed directors or insiders conveyed unreliable, misleading impressions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q667. How do insiders typically behave around good and bad news, according to Livermore?

**A:** They buy quietly before favourable developments become public, but say nothing when business deteriorates — leaving the public exposed in declines.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q668. Why did Livermore call the belief in bear raids a costly misconception?

**A:** Because stocks fall mainly due to insider selling and poor company conditions; blaming "raids" leads investors to hold losing stocks instead of heeding the decline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q669. How common did Livermore say manipulation was in individual stock advances?

**A:** He said manipulation of some sort enters into practically all advances in individual stocks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q670. How had Wall Street changed in Livermore's view by the early 1920s?

**A:** Practices had improved — bucket shops were gone and exchange regulation was stronger — but trading had become more complex, requiring knowledge of many industries.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q671. Had Livermore ever seen a bear raid cause a big, lasting decline?

**A:** He said he did not recall a single instance in which a bear raid caused a stock to decline extensively.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q672. What did Livermore conclude about a stock that keeps falling?

**A:** You can bet something is wrong with it — either with the market for it or with the company.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q673. When can a bear make big money selling a stock, according to Livermore?

**A:** Only when that stock is too high — another reason he rejected the idea that bears can destroy sound stocks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q674. Why did Livermore say an unjustified decline cannot last?

**A:** If a decline were unjustified, the stock would soon sell below its real value and attract buying that would check the fall — so a persistent decline signals a real problem.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q675. Will insiders announce that their stock is too high?

**A:** Livermore said you could gamble your last cent that insiders will not proclaim to the world that their stock is too high.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXIV

### Q676. Why are tip-giving and tip-taking universal, according to Livermore?

**A:** Because the public always wants to be told.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q677. How far ahead of actual conditions did Livermore say the market moves?

**A:** He said the course of the market is always from six to nine months ahead of actual conditions, so brokers should not dwell too much on present conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q678. What conflict of interest did Livermore see in brokers' advice?

**A:** Brokers live on commissions and may promote stocks while holding insiders' selling orders, enticing the public to buy what insiders are selling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q679. What legal imbalance did Livermore criticize?

**A:** The law punished people who spread false bearish rumours but not "bull liars"; he believed punishing bull liars too would save the public millions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q680. What did Livermore say keeps a stock rising?

**A:** Continuous buying. When a stock is going up, no elaborate explanation is needed — it takes continuous buying to keep it going up.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q681. What final conclusion about beating the market does Reminiscences reach?

**A:** That no man can consistently and continuously beat the stock market, though he may make money in individual stocks on certain occasions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q682. What sales techniques did Livermore warn could mislead investors?

**A:** Devices such as partial-payment plans and stock splits, which can inflate prices and obscure true value, leaving retail buyers with losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q683. How did Livermore view brokers' market letters?

**A:** As a channel of the public's demand to be told, often focused on present conditions even though the market discounts the future.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q684. What psychological trick did Livermore see in making stock "easy to buy"?

**A:** He compared it to repackaging a hard-to-sell $1 pound of goods as a 25-cent quarter-pound box, and asked why the public does not wonder why a stock is being made easy to buy.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q685. How did Livermore recognize that a stock's trend had turned down?

**A:** When, after a long steady rise, it gradually begins to fall with only occasional small rallies, the line of least resistance has obviously changed from upward to downward.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q686. Who knows why a declining stock is falling, according to Livermore?

**A:** Usually only a few insiders, who either keep the reasons to themselves or actually tell the public the stock is cheap.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q687. Can experience make speculation completely safe, according to Livermore?

**A:** No. However experienced a trader is, the possibility of losing plays is always present, because speculation cannot be made 100 per cent safe.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q688. What did Livermore say the public should realize about the truth of the market?

**A:** That the nature of the game is such that the truth cannot be told by the few who know.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature


---

## Part 1 · *Reminiscences of a Stock Operator* — Additional passages (chapter not pinpointed)

### Q689. What mattered more to Livermore than reviewing the past week?

**A:** He said the analysis of the week just past was less important to him than the forecast of the weeks to come.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923). https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q690. What did Livermore say about feeling angry at being human?

**A:** That there is no need to feel anger over being human.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923). https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q691. What did Livermore say persuasion can do to a trader even when it fails to convince him?

**A:** A man cannot be convinced against his own convictions, but he can be talked into uncertainty and indecision — which is even worse, because then he cannot trade with confidence and comfort.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923). https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q692. What did Livermore recall H. H. Rogers saying about times when everything goes right?

**A:** That there are times when a man can no more help making money than he can help getting wet if he goes out in a rainstorm without an umbrella.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923). https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected


---

## Part 2 · *How to Trade in Stocks* (1940) — Preface by Edward Jerome Dies

### Q693. How did Edward Jerome Dies describe the role of chance in Livermore's trading?

**A:** In his preface to How to Trade in Stocks, Dies wrote that blind chance never entered into Livermore's market moves; each was backed by unusual talent, endless research and a stubborn, Griselda-like patience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q694. How intensely did Livermore study markets, according to the 1940 preface?

**A:** Dies said that for forty years Livermore studied world and domestic economic conditions with almost fanatical intensity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q695. What did Dies call Livermore's "world" and his "science"?

**A:** His world was the movement of prices, and his science was correctly anticipating those movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q696. How completely did markets fill Livermore's life, according to Dies?

**A:** Dies wrote that over four decades Livermore studied, talked about, dreamed about, lived with and traded in speculative markets.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q697. How did Dies rank Livermore among speculators?

**A:** For intellectual scope and natural aptitude, Dies regarded him as the greatest speculator and market analyst since the turn of the century.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q698. What thought experiment did Dies use to express confidence in Livermore's ability?

**A:** He said Livermore could be stripped of every dollar, given a small brokerage credit and locked in a room with tickers, and within a few active months emerge with a new fortune.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Resilience, bankruptcy & comebacks

### Q699. What was Livermore's "first sensation," according to the preface?

**A:** At fifteen he dumped a thousand dollars in five-dollar bills into his mother's lap — his first gleanings from the market — and she was the person most surprised.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Relationships, loyalty & personal life

### Q700. What academic feat did Dies attribute to the young Livermore?

**A:** Completing four years of mathematics in a single year while working as a board marker in a brokerage house.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q701. Why do great speculators guard their methods, according to Dies?

**A:** Like state secrets — sometimes from vanity or suspicion, but more often for practical reasons.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q702. What personal trait did Dies say Livermore showed by publishing his rules?

**A:** Characteristic frankness: by publicly revealing his rules, Livermore showed an audacity unusual among top speculators of his era.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q703. How did Dies describe Livermore's reputation as a "plunger"?

**A:** He agreed Livermore had been a plunger whose operations occasionally made Wall Street blink in wonder, but insisted every move was grounded in study rather than blind chance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind


---

## Part 2 · *How to Trade in Stocks* (1940) — Ch. I, "The Challenge of Speculation"

### Q704. What kind of person did Livermore say speculation is not suited for?

**A:** He said it is not a game for the stupid, the mentally lazy, people of poor emotional balance, or get-rich-quick adventurers — such people will die poor.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q705. How did Livermore feel about strangers asking him at dinner how to make money in the market?

**A:** He found it hard to be patient with them; in younger days he explained the difficulties or politely evaded the question, but later he simply answered that he did not know.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q706. Why did Livermore consider the "how can I make money in the market?" question disrespectful?

**A:** He felt it was no compliment to someone who had made a scientific study of speculation — like asking a lawyer or surgeon how to make quick money in law or surgery.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q707. Why did Livermore write How to Trade in Stocks despite his impatience with easy-money seekers?

**A:** He came to believe many people would be willing to work and study if they had a guide pointing them in the right direction, and he wrote for them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q708. What did Livermore say a reader's success would depend on?

**A:** On the honesty and sincerity of the reader's own effort — keeping his own records, doing his own thinking and reaching his own conclusions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q709. What analogy did Livermore use to explain why traders must do their own work?

**A:** He said you cannot read a book on keeping fit and delegate the exercises to someone else; likewise, you cannot delegate keeping your records.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q710. How modest was Livermore about the guidance his book could offer?

**A:** He said he could only light the way, and would be happy if his guidance helped readers take more money out of the market than they put in.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q711. How did Livermore want readers to think about speculation?

**A:** As a business to be learned and run as such, not as a pure gamble as so many people regard it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q712. Did Livermore think he had finished learning about speculation after forty years?

**A:** No. He said he had discovered — and was still discovering — new rules to apply to the business.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q713. How did new trading ideas come to Livermore, according to his book?

**A:** He often went to bed puzzled about why he had not foreseen a move and woke early with a new idea, impatient for morning so he could test it against his records.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q714. What role did Livermore give the subconscious in developing his method?

**A:** He said even when a new idea proved far from fully right, whatever was good in it was stored in his subconscious mind, where later ideas built on it until a method crystallized.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q715. What did Livermore's records convince him about speculation, in his 1940 book?

**A:** That nothing new ever happens in speculating or investing in securities or commodities.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q716. Did Livermore think there are always good times to speculate?

**A:** No. He said there are times when one should speculate and, just as surely, times when one should not.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q717. What racing adage did Livermore apply to markets?

**A:** "You can beat a horse race, but you can't beat the races" — money can be made at certain times, but not consistently by trading every day or week.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q718. What did Livermore say about trying to trade every day or every week?

**A:** Only the foolhardy try it; consistent profits from constant trading are simply not in the cards.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q719. What did Livermore advise about anticipating the effect of news?

**A:** To try to anticipate the psychological effect of a news item on the public — especially the part of the public most interested — before judging its market impact.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q720. Why should a trader not trust his own opinion about news until the market confirms it?

**A:** Because the market's reaction may be weaker than expected; after a long trend, news may be ignored if the market is overbought or oversold.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q721. What did Livermore say about markets versus opinions?

**A:** That markets are never wrong but opinions often are, and opinions are worthless unless the market acts in accordance with them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q722. Did Livermore think any individual could make or break the market in 1940?

**A:** No. He said no one man or group of men could make or break a market at that time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q723. How does acting on an opinion too soon wear down a trader, according to Livermore?

**A:** The stock moves against him, he grows tired and gets out; re-enters, is hit again, doubts himself and sells; by the time the real move comes he has lost courage and is out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q724. What did Livermore advise after forming a definite opinion on a stock?

**A:** Not to be too anxious to get in — wait and watch the stock's action until the market itself confirms the opinion.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q725. How did Livermore advise readers to feel about missing the lower entry price?

**A:** Not to be aggravated at missing it; had they bought earlier they might have grown tired of waiting and been out, disgruntled, when the real move began.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q726. In Livermore's view, where has the real money in speculation come from?

**A:** From commitments that show a profit right from the start, made at the psychological time when the force behind a move is strong enough to carry it through.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q727. How did Livermore explain his own lapses of impatience?

**A:** He admitted that despite his experience he was human and subject to human weaknesses; like all speculators, he sometimes let impatience outmanoeuvre good judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q728. What card-game weakness did Livermore compare to speculation?

**A:** The common urge to have an interest in every jackpot or play every hand — a human frailty he called the speculator's greatest enemy if not guarded against.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q729. Why did Livermore say mixing hope and fear into speculation is so dangerous?

**A:** Because both are natural human traits, and in speculation traders tend to confuse them, hoping when they should fear and fearing when they should hope.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q730. What mistake do traders make when a new purchase quickly shows a small profit?

**A:** They become fearful the profit will vanish and sell — exactly when they should be most hopeful, since the stock is proving them right.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q731. What mistake do traders make when a new purchase shows a small loss?

**A:** They dismiss it as a temporary reaction and hope for recovery — exactly when they should fear the loss growing and protect themselves by selling.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q732. What did Livermore say about profits and losses taking care of themselves?

**A:** Profits take care of themselves, but losses never do; the speculator must insure against big losses by taking the first small loss.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q733. What did Livermore mean by calling the speculator "his own insurance broker"?

**A:** That only by guarding his capital and never losing enough to jeopardize future operations can a speculator stay in business until his judgment is right.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q734. Why did Livermore insist on specific rules or a guide for entering trades?

**A:** Because successful speculation is anything but a guess; to be consistently successful a trader needs rules telling him when to make his first commitment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q735. Did Livermore claim his guides were infallible?

**A:** No. He said no guide can be 100% right; when a stock did not act as anticipated he concluded the time was not ripe and closed out, ready to re-enter later.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q736. Why might Livermore's personal guides not work for someone else?

**A:** Because a guide is valuable to the person who developed it and knows what result it should produce; he encouraged readers to develop their own through study.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q737. What was Livermore's attitude toward charts in his 1940 book?

**A:** Charts never appealed to him and seemed too confusing, though he acknowledged chartists might be right and he wrong; he preferred keeping records with equal fanaticism.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q738. When did Livermore say his records became truly useful?

**A:** Only when he began taking the time element into account, which let him anticipate coming movements of importance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q739. Why did Livermore insist that traders write their own figures?

**A:** Because doing it yourself generates new ideas no one else could give you — your own discoveries, which he said you should keep secret.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q740. What rule did Livermore give about speculations turning into investments?

**A:** Never let speculative ventures turn into investments; investors often take tremendous losses simply because their stocks are bought and paid for.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q741. What self-deception did Livermore see in investors who say they "never speculate"?

**A:** They believe paid-for stocks need no watching because they will eventually come back, ignoring that changed conditions can turn "investment stocks" speculative or worthless.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q742. Whom did Livermore call "the big gamblers"?

**A:** Investors who let their investments ride: they make a bet, stay with it, and if it goes wrong lose it all, whereas an intelligent speculator heeds danger signals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q743. What did Livermore say about selling a stock because it seems too high?

**A:** Never do it; a stock that went from 10 to 50 might go to 150 under favourable conditions, and many lost their capital shorting stocks that "seemed too high."

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q744. What did Livermore say about buying a stock because it has fallen a lot?

**A:** Never do it; the decline probably has a very good reason, and the stock may still be expensive even if it looks low.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q745. When did Livermore buy in an upward trend, according to his 1940 method?

**A:** As soon as a stock made a new high on its movement after a normal reaction — following the trend rather than buying on reactions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q746. What did Livermore say about buying on reactions or shorting on rallies?

**A:** He never did either; he followed the trend his records signalled.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q747. What did Livermore call foolhardy regarding a second trade?

**A:** Making a second trade when the first shows a loss.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q748. How emphatic was Livermore about averaging losses?

**A:** He told readers never to average losses and to write that rule indelibly on their minds.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q749. What example did Livermore give of "safe" investments collapsing?

**A:** Railroad stocks once considered safer than a bank — New Haven, St. Paul, Chicago Northwestern, Great Northern — had fallen to a tiny fraction of their former prices by 1940.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q750. How did Livermore compare speculators' losses with investors' losses?

**A:** He believed the money lost by speculation alone was small compared with the huge sums lost by so-called investors who let their investments ride.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q751. What must an investor do, in Livermore's view, to avoid becoming an "unwilling speculator"?

**A:** Guard his capital account just as a successful speculator does, instead of assuming investments never need watching.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q752. How did Livermore define speculation in 1940?

**A:** As nothing more than anticipating coming movements — which requires a definite basis for the anticipation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q753. What did Livermore say a trader must ignore when the market reaches an extreme?

**A:** His personal opinion — he must give strict attention to the action of the market itself and to how past situations unfolded.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q754. Did Livermore credit his own buying for the big moves he caught?

**A:** No. He said the moves carried through not because of his operations but because the force behind the stock was so strong it simply had to go.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q755. What did Livermore say a profit proves while a trade is acting right?

**A:** That you are right — if you were not, you would have no profit at all — so there is no reason to hurry to take it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q756. What did Livermore urge traders to have while a profitable position keeps acting well?

**A:** The courage of their convictions: let the profit ride and ride along with it as long as the market gives no cause to worry.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q757. Why does taking small losses keep a speculator "in order," according to Livermore?

**A:** It preserves his capital so that when he next has a constructive idea he can take on as large a position as before.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q758. What two qualities did Livermore say let a person devise a reliable trading guide?

**A:** The instinct of a speculator and patience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q759. What did Livermore say about predicting how far a stock will fall or rise?

**A:** Nobody can tell how far a falling stock will go, nor guess the ultimate top of a stock in a broad advance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q760. What mental anchor did Livermore tell traders to drop when a stock has declined?

**A:** Its past high range: forget the old high and judge the stock afresh by its current timing and price action.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q761. How did Livermore describe what happens to "gilt-edged" investors' fortunes over time?

**A:** He said great investments tumble and take the fortunes of so-called conservative investors with them in the continuous redistribution of wealth.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q762. How candid did Livermore intend How to Trade in Stocks to be?

**A:** He said he would include some highlights of a lifetime of speculation — failures as well as successes — and the lessons each taught.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models


---

## Part 2 · *How to Trade in Stocks* (1940) — Ch. II, "When Does a Stock Act Right?"

### Q763. How did Livermore describe the "personality" of stocks?

**A:** He said stocks, like individuals, have character and personality — some high-strung, nervous and jumpy, others forthright, direct and logical — and one comes to know and respect them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q764. What did Livermore say to fear and not to fear in a stock's movement?

**A:** Never be afraid of a normal reaction, but be very fearful of abnormal movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q765. What did Livermore warn about patience after a good profit?

**A:** You must be patient, but not let patience create a frame of mind that ignores danger signals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q766. What did Livermore consider a danger signal in a rising stock?

**A:** An abnormal reaction — for example, a single-day drop of six or more points from that day's extreme, something the stock had not done before — which must not be ignored.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q767. What should a trader do when a danger signal appears, according to Livermore?

**A:** Having had the patience to stay with the stock during its normal progress, have the courage and good sense to honour the signal and step aside.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q768. Did Livermore claim his danger signals were always right?

**A:** No. He said no rules about stock fluctuations are 100% right, but paying consistent attention to them profits a trader immensely in the long run.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q769. What is the "express train" story Livermore told about danger signals?

**A:** A speculator of great genius told him that when he saw a danger signal he did not argue — he got out, just as he would step off a railroad track for an oncoming express and get back on after it passed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q770. What did Livermore say keeps most speculators from closing a losing position?

**A:** Something inside them keeps them from mustering the courage to close out; they hesitate, and during the hesitation the market moves many points against them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q771. What happens when traders promise to "get out on the next rally"?

**A:** When the rally comes, they forget their intention because the market seems to be acting fine again; the rally fades and they are caught in the real decline.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q772. What did Livermore call the greatest enemy of the average investor or speculator?

**A:** The human side of every person.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q773. Why is hoping for a rally at a particular time a mistake, in Livermore's view?

**A:** A falling stock will rally from some level, but there is no reason to expect it to rally exactly when you want it to — and the vacillating trader may not use the rally anyway.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q774. What did Livermore say must be banished from speculation?

**A:** Wishful thinking.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q775. How many times a year did Livermore think a trader should commit to trades?

**A:** Only a few — possibly four or five times a year; in between, the market is shaping itself for the next big movement.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q776. How did Livermore view periods of doing nothing?

**A:** He said that while you are doing nothing, traders who feel they must trade every day are laying the foundation for your next venture — you will profit from their mistakes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q777. What did Livermore say about the excitement of speculation?

**A:** That it is far too exciting: most speculators haunt brokerage offices, take constant phone calls and talk markets at every gathering, so engrossed in minor swings that they miss the big movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q778. On which side are most speculators when a major trend begins, according to Livermore?

**A:** Almost invariably the wrong side, because they are caught up in daily minor movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q779. How did Livermore say the weakness of chasing minor moves can be corrected?

**A:** By keeping and studying records of price movements and how they occur, while taking the time element carefully into account.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q780. Who was the "man from the mountains" in Livermore's book?

**A:** A highly successful speculator who lived in the California mountains with three-day-old quotations, visiting his broker only two or three times a year to place large orders.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q781. Why did the man from the mountains avoid being close to the market?

**A:** He said he would be a failure if he let himself be distracted by minor changes in the confusion of things; he liked to be away where he could think.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q782. What did the man from the mountains understand about real market movements?

**A:** That real movements do not end the day they start — they take time to complete, and distance let him give them all the time they needed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q783. How did the man from the mountains affect Livermore?

**A:** Livermore said he was something of an inspiration, driving him to work harder than ever to blend the time element with his other data.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q784. What did Livermore say using a guide would have done for hesitating traders?

**A:** It would have told them what to do — saving them money and eliminating their worries.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q785. What did Livermore say a trader must do once his first commitment shows a profit?

**A:** Simply stay alert for the danger signal that tells him to step aside and convert paper profits into real money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q786. What did Livermore say comes from studying individual stocks over time?

**A:** One comes to know and respect individual securities; their behaviour becomes predictable under varying conditions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q787. What did Livermore mean by "Don't let the stock go stale on you"?

**A:** Patience must not become complacency: once a good profit is in hand, a trader must stay alert to signs the move is tiring.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q788. What did the speculator in the express-train story say stepping aside saved him?

**A:** A lot of worry as well as money — he could always get back in later if everything looked right.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q789. How did the man from the mountains act once his records showed a change?

**A:** He made up his mind immediately, went to town and "got busy" — patience in waiting, decisiveness in acting.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control


---

## Part 2 · *How to Trade in Stocks* (1940) — Ch. III, "Follow the Leaders"

### Q790. What temptation did Livermore say follows a period of success?

**A:** The temptation to become careless or excessively ambitious; keeping what you have then requires sound common sense and clear thinking.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q791. What did Livermore believe lies behind major price movements?

**A:** An irresistible force — and he said that is all one needs to know; being too curious about the reasons risks clouding the mind with nonessentials.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q792. What did Livermore say about arguing with a market trend?

**A:** Do not argue with the condition, and above all do not try to combat it; steer your speculative ship along with the tide.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q793. Why did Livermore warn against spreading out over too many stocks?

**A:** It is much easier to watch a few stocks than many; he made that mistake years earlier and it cost him money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q794. What overgeneralization did Livermore admit making about the whole market?

**A:** Turning completely bearish or bullish on the entire market because one group had clearly reversed, instead of waiting for other groups to signal the same.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q795. What did Livermore say replaced his common sense when he traded the whole market prematurely?

**A:** A costly urge for activity — the hankering to be busy everywhere replaced judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q796. What happened when Livermore assumed the late-1920s bull market was over everywhere?

**A:** After copper and motor stocks topped, he concluded he could sell everything; he lost more over six months trying to find the top in utilities than he made on his copper and motor deals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q797. How did Livermore feel recounting his late-1920s utility losses?

**A:** He wrote that he would hate to tell readers how much money he lost acting on that faulty premise.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q798. What did Livermore advise when one industry group gives a clear signal?

**A:** Act on that group, but wait patiently for clear signs before acting the same way in another group — the same tip-off will come in time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q799. How did Livermore compare market leadership to fashion?

**A:** Like styles in women's gowns and hats, old market leaders are dropped and new ones rise to take their place.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q800. What mental quality did Livermore urge regarding market leaders?

**A:** To keep mentally flexible, remembering that today's leaders may not lead two years from now.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q801. What happens to traders who follow too many stocks, according to Livermore?

**A:** They become entangled and confused; analysing a few groups gives a truer picture than dissecting the whole market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q802. How did Livermore first test his ability to anticipate prices?

**A:** By recording fictitious trades in a little book he always carried, before making his first actual trade.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q803. How did Livermore describe his very first real trade in his 1940 book?

**A:** He never forgot it: a half interest with a friend in five shares of Chicago, Burlington & Quincy, earning his share of $3.12 — after which he became a speculator on his own.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q804. Why did Livermore think the old type of big-volume speculator had little chance by 1940?

**A:** Markets had become narrower, so a speculator who took a large position and was wrong would suffer a devastating loss trying to get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q805. What advantage did Livermore see for the patient speculator of 1940?

**A:** Fewer artificial movements, giving the trader with patience and judgment to wait for the proper time a better chance of eventually cashing good profits.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q806. What did Livermore say an intelligent speculator would learn to do in the new age of markets?

**A:** Study a limited number of groups and their leaders — and look before he leaps.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q807. What did Livermore say is required to keep money once acquired?

**A:** Holding fast to sound principles; it is not necessary to lose money once you have it if you stick to them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q808. What did Livermore say about traders who cannot profit from leading stocks?

**A:** If you cannot make money out of the leading active issues, you are not going to make money out of the stock market as a whole.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q809. How did Livermore suggest reducing worry about the whole market?

**A:** By analysing two leading stocks in each of a few prominent groups correctly — then you need not worry about what the rest are going to do.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control


---

## Part 2 · *How to Trade in Stocks* (1940) — Ch. IV, "Money in the Hand"

### Q810. What did Livermore say about delegating the handling of surplus money?

**A:** Do not delegate it to anyone: it is your money and will stay with you only as long as you guard it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q811. How did Livermore expose the absurdity of averaging down?

**A:** If averaging were sound, one would have to keep doubling purchases at every lower level — 200, 400, 800 shares and more — and he asked how many speculators could stand such pressure.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q812. What did Livermore call the one sure tip from a broker?

**A:** Your margin call. When it arrives, close your account — you are on the wrong side, so why send good money after bad?

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q813. How did Livermore compare cash to a speculator with a merchant's stock?

**A:** Cash is to the speculator what merchandise on the shelves is to a merchant, so he should risk only a limited amount on any one venture, like a merchant spreading credit among customers.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q814. What did Livermore call a major mistake of all speculators?

**A:** The urge to get rich too fast — trying to make 500% in two or three months instead of two or three years.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q815. Why did Livermore call fast speculative gains "unhealthy money"?

**A:** Because money that rolls in rapidly stays only for a short visit; the speculator loses his sense of balance and starts imagining what he will make next.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q816. What happens psychologically to a trader who makes 500% in two months, according to Livermore?

**A:** He is never satisfied, keeps "shooting the works" until something drastic happens, and finally meets a margin call he cannot cover, going out "like a lamp."

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q817. How did Livermore compare speculators' expectations with shopkeepers'?

**A:** A businessman opening a store would not expect more than about 25% the first year, but speculators scorn 25% and look for 100% — failing to run speculation on business principles.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q818. What profit-withdrawal rule did Livermore recommend?

**A:** Each time a successful deal is closed, take half the profit and lock it in a safe deposit box; the only money speculators ever take out of Wall Street is what they withdraw after winning.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Money, spending & wealth

### Q819. What happened when Livermore wired for a million dollars to be sent to his bank from Palm Beach?

**A:** The telegraph operator, after twenty years of sending margin calls, asked to keep the slip — it was the first message he had ever sent asking a broker to deposit money for a customer.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Money, spending & wealth

### Q820. Why do most speculators never withdraw their winnings, according to Livermore?

**A:** After a loss they need the money for margin, and after a win they tell themselves that next time they will make twice as much — so the money never becomes real to them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q821. Why did Livermore make a habit of drawing out cash and counting it?

**A:** He said it had psychological value: feeling real money in his hands made it tangible and gave him a sense of possession.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Money, spending & wealth

### Q822. How does handling real cash affect risk-taking, according to Livermore?

**A:** The sense of possession makes you a little less inclined to take headstrong chances with your gains.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q823. What should a speculator do on doubling his capital, according to Livermore?

**A:** Immediately withdraw half the profit and set it aside as a reserve — a policy he said helped him greatly.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Money, spending & wealth

### Q824. What did Livermore regret about his profit-withdrawal rule?

**A:** That he had not followed it throughout his career; in places it would have smoothed his path.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q825. How successful was Livermore with businesses outside Wall Street?

**A:** He said he never made a dollar outside Wall Street but lost many millions taken from it in Florida real estate, oil wells, airplane manufacturing and new inventions — losing every cent.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q826. What did a friend tell Livermore when he sought $50,000 for an outside venture?

**A:** The friend said Livermore would never succeed in any business outside his own, but that if he wanted $50,000 to speculate he could have it — and sent a check the next morning.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Relationships, loyalty & personal life

### Q827. What three influences did Livermore tell speculators to resist?

**A:** Excitement, flattery and temptation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q828. How can brokers become the undoing of speculators, according to Livermore?

**A:** Brokers earn commissions only when customers trade, so they often encourage overtrading; the uninformed speculator treats his broker as a friend and soon overtrades.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q829. Why is overtrading so hard to stop once it becomes a habit?

**A:** Livermore said few speculators are smart enough to stop; they are carried away, lose their essential sense of balance, and never think of the day they will be wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q830. What was Livermore's closing rule in "Money in the Hand"?

**A:** Never make any trade unless you know you can do so with financial safety.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q831. Did Livermore think his money-management lessons depended on the size of one's account?

**A:** No. He said the same principal lesson applies whether you are dealing in millions or in thousands.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q832. How does averaging down increase a trader's worry, according to Livermore?

**A:** Adding to a losing position gives the trader a "double worry" when the price falls further, with losses on both lots.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q833. Why must a speculator plan for abnormal market moves?

**A:** Because although extreme moves are rare, they are exactly the ones that cause disaster if he has not guarded against them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q834. What did Livermore say to do with money saved by closing a losing position?

**A:** Keep it for another day and risk it on something more attractive than an obviously losing deal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q835. How did Livermore describe the overextended plunger at the end?

**A:** Facing a final margin call he cannot meet, he may plead with his broker for a little more time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q836. What did Livermore say might allow a wiped-out plunger to start again?

**A:** A nest egg saved beforehand, if he is fortunate enough to have one, may permit a modest new start.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Resilience, bankruptcy & comebacks

### Q837. What general failing did Livermore see in how speculators handle their money?

**A:** Too much looseness: the average speculator treats money in a brokerage account as unreal and fails to secure his gains.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q838. Did Livermore think overtrading was always wrong?

**A:** Not in principle: if a speculator knew exactly when to trade heavily it would be justified — but once the habit forms, very few are smart enough to stop.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q839. What do habitual overtraders forget, according to Livermore?

**A:** They never think of the day when they will be wrong — but that day arrives and the easy money "takes wing."

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility


---

## Part 2 · *How to Trade in Stocks* (1940) — Ch. V, "The Pivotal Point"

### Q840. What did Livermore say happened whenever he waited for a "Pivotal Point"?

**A:** Whenever he had the patience to wait for the market to reach a Pivotal Point before trading, he always made money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q841. Why did trading at Pivotal Points free Livermore from worry?

**A:** He started at the psychological moment at the beginning of a move and acted promptly, so he never had a loss to worry about and could simply sit tight.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q842. Why did Livermore say getting in near the beginning of a move matters psychologically?

**A:** An early entry provides a backlog of profit, which gives the courage and patience to sit through minor reactions until the move is complete.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q843. What did Livermore say markets will give a patient trader?

**A:** A positive tip-off when to get in and, just as surely, a tip-off when to get out — if he has the patience to wait for them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q844. What proverb did Livermore apply to market movements?

**A:** "Rome was not built in a day": no important movement ends in a day or a week, and a large part of it often occurs in the final forty-eight hours.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q845. Why did Livermore avoid the words "bullish" and "bearish"?

**A:** Because people hearing them imagine the market will go that way for a very long time; he preferred "Upward Trend" and "Downward Trend," which describe only what is happening now.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q846. How does avoiding "bullish/bearish" labels help a trader psychologically?

**A:** Livermore said that without a fixed bullish or bearish conviction, it is much easier to accept a reversal in trend when the market changes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q847. How did Livermore develop his record-keeping method?

**A:** Through many attempts: each new record improved on the last, until he merged the time element with price movements and his records "began to talk" to him.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q848. What happened to Livermore's Anaconda trade at the 300 Pivotal Point?

**A:** Unlike at 100 and 200, the stock failed to follow through above 300, so he read it as a danger signal and sold his 8,000 shares; it soon fell sharply.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q849. What did Livermore learn was the main thing to watch at a Pivotal Point?

**A:** The follow-through: if vitality was lacking after a stock crossed the line, it was easy to turn around and get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q850. How long did Livermore wait before buying Bethlehem Steel in 1915, according to his book?

**A:** About three weeks; he bought as it neared the 100 Pivotal Point and it rose rapidly, which he cited as the reward for patience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q851. What happened when Livermore lost patience and traded before Pivotal Points?

**A:** He said every time he lost patience and "fiddled around" for easy profits in the meantime, he lost money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q852. What satisfaction did Livermore say comes from trading on your own discoveries?

**A:** A singular pleasure and satisfaction far greater than any profit from tips or someone else's guidance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q853. What did Livermore say about people who beg for market tips?

**A:** Few people make money on occasional tips; many beg for information and then do not know how to use it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q854. What happened when Livermore gave a dinner-party guest a tip on Cerro de Pasco?

**A:** Pestered into a tip, he told her to buy; the stock rose and when he signalled her to sell, he learned she had never bought because she wanted to see first whether his information was right.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q855. How did Livermore feel about others improving on his method?

**A:** He said future users might discover points of value he missed, and assured readers he would not be jealous of their success.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q856. Did Livermore claim his records were perfect?

**A:** No. He said he did not consider them perfection except as they served him, though he believed a sound basis for anticipating moves was there.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q857. What did Livermore say price patterns remind a trader of?

**A:** That every important movement is a repetition of similar past movements, so familiarity with past actions lets a trader anticipate and act correctly.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q858. What two qualities did Livermore say made waiting for market signals pay off?

**A:** Nerve and patience — whenever he had both, the market invariably gave him the signal to take his profits.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q859. What assurance did Livermore say a correctly read Pivotal Point gives?

**A:** The positive assurance of being right from the start of the commitment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q860. How did Livermore describe the study of Pivotal Points?

**A:** As fascinating almost beyond belief — a golden field for personal research.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q861. What did Livermore say trading on your own discoveries develops?

**A:** A proper trend of thinking, along with patience and attention to danger signals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q862. Why did Livermore watch even markets he rarely traded, such as cocoa?

**A:** Because treating speculation as a business means automatically keeping an eye on all markets for the big opportunities.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q863. How confident was Livermore that others could profit from his record method?

**A:** He said anyone who studies the records, keeping them personally, cannot fail to profit in their operations.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q864. Why did Livermore stop searching for improvements to his method?

**A:** He said it had entirely served his personal purpose for some time, so he had not looked for further points.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind


---

## Part 2 · *How to Trade in Stocks* (1940) — Ch. VI, "The Million Dollar Blunder"

### Q865. What did Livermore say about buying a whole line at one price?

**A:** Too many speculators buy or sell impulsively at almost one price, which he called wrong and dangerous.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q866. How did Livermore recommend building a position?

**A:** Buy part, and add only if the market advances, each purchase at a higher price than the last; apply the reverse rule when selling short.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q867. What did Livermore say to decide right after making a commitment?

**A:** Decide definitely how much money you are willing to risk if your calculations prove wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q868. What did Livermore say consistency would guarantee for a patient trader?

**A:** By re-entering whenever the Pivotal Point is reached, even after one or two small losses, you cannot help but be in when the real move occurs.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q869. How did Livermore feel about telling the story of his "million dollar blunder"?

**A:** He said he almost wanted to turn his face away in embarrassment while telling it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q870. What was Livermore's "million dollar blunder" in cotton?

**A:** Convinced cotton would rise, he bought before the market was ready, sold in disgust when it sagged, and repeated this five times in six weeks — losing nearly $200,000.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q871. How did Livermore feel after losing on cotton five times in six weeks?

**A:** Disgusted with himself; he had his manager remove the cotton ticker so he would not be tempted to look at a market he found too depressing for clear thinking.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q872. What happened after Livermore had the cotton ticker removed?

**A:** Two days later cotton started up and rose about 500 points with only one sizeable reaction — the move he had foreseen but was no longer in.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Luck, fate, chance & the unexpected

### Q873. What two reasons did Livermore give for missing the cotton profit?

**A:** First, he lacked the patience to wait for the psychological moment price-wise; second, he let himself become angry and disgusted with the market because of his own bad judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q874. What role did willpower play in the cotton blunder?

**A:** Livermore said he knew the level at which cotton would be on its way, but lacked the willpower to wait, wanting to make a few extra dollars quickly first.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q875. Why did Livermore call his anger at the cotton market unjustified?

**A:** Because becoming angry and disgusted with the market over his own bad judgment was inconsistent with good speculative procedure — the fault was his impatience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q876. What did Livermore say about making excuses when wrong?

**A:** He learned not to make excuses but simply to admit the mistake and try to profit by it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q877. What should a speculator do when he first realizes he is wrong, according to Livermore?

**A:** Clear out, take his loss, try to keep smiling, study the record to find the cause, and wait for the next big opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q878. What did Livermore say the speculator is really interested in?

**A:** The net result over a period of time, not any single trade.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q879. What is Livermore's "subconscious tip-off"?

**A:** A highly developed sense of knowing you are wrong even before the market tells you — a signal from within based on knowledge of past market behaviour.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q880. How did Livermore's uneasiness show up near market turning points in the late 1920s?

**A:** After holding large positions calmly through normal reactions, he would suddenly become restless after the close, sleep badly, wake thinking about the market, and almost fear looking at the newspapers.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q881. Why did Livermore learn to suppress laughter at his restless nights?

**A:** Because although the next day's market might look perfect, the following day often brought a sudden turning point after a prolonged move — the uneasiness had been justified.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q882. Did Livermore fully trust his "inner mind" signals?

**A:** He said he was always suspicious of the inner-mind tip-off and usually preferred the cold scientific formula, but admitted he had benefited greatly by heeding great uneasiness.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q883. Who experiences the market's "feeling of danger ahead," according to Livermore?

**A:** Mainly those sensitive to market action whose thinking follows a scientific pattern; for the rank and file, bullish or bearish feelings come from something overheard or published.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q884. How did Livermore describe the average person's approach to speculation?

**A:** For the overwhelming majority it is a hit-and-miss, costly sideline; most would not be trading at all if someone had not passed along a tip.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q885. Why can a corporate insider tell you when to buy but not when to sell?

**A:** Livermore explained that telling outsiders to sell would invite competition with the insider and his associates, who are selling themselves — almost treason to them, and a matter of self-preservation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q886. What did Livermore urge traders to print in their notebooks?

**A:** A warning to beware of inside information — all inside information.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q887. What did Livermore say about easy money and effort?

**A:** Success in speculation comes only to those who work for it; if easy money were lying around, no one would be forcing it into your pocket.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q888. At what price did Livermore sell the last of his cotton in each failed attempt?

**A:** At the lowest price of the reaction — selling in disgust at exactly the worst moment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q889. Why did Livermore keep re-entering cotton after selling in disgust?

**A:** He could not dismiss it from his mind or revise his belief that a big move was coming, so a few days later it "appealed" to him again.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q890. How did waiting feel to Livermore during the cotton blunder?

**A:** He said waiting "irked" him, so he sold again rather than wait for the move to start.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q891. What did Livermore say he got for the $200,000 lost in the cotton episode?

**A:** Not even a semblance of satisfaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q892. How did Livermore rate the cotton play he missed?

**A:** As one of the most attractive and soundest plays he had ever figured out — lost entirely through impatience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q893. How does the market tell a speculator he is wrong, according to Livermore?

**A:** By making him lose money; he said we all know when we are wrong, and that is the time to clear out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q894. What did ignoring his inner uneasiness cost Livermore near market tops?

**A:** The day before a sudden turn he could have sold his whole line within two points of the extreme; once the turn came, rapid liquidation was far costlier.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q895. How much attention do even intelligent business and professional men give to speculation?

**A:** Livermore said that for most of them it is a sideline given little attention, which is why it proves costly.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q896. What did Livermore recommend writing in a trader's notebook besides the warning on inside information?

**A:** Interesting market information, ideas worth rereading, and little personal observations on price movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models


---

## Part 2 · *How to Trade in Stocks* (1940) — Ch. VII, "The Three Million Dollar Profit"

### Q897. What did Livermore set out to show with his "three million dollar profit" story?

**A:** The result of biding his time and waiting for the psychological moment, in contrast with the impatience that cost him the cotton profit.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q898. What mistake did Livermore make after his wheat position showed a 25-cent profit?

**A:** He cashed in and then watched wheat rise another 20 cents within days, asking himself why he had been afraid of losing something he never really had.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q899. How did Livermore's courage return after his premature wheat exit?

**A:** He re-entered at a higher price, but at first had the courage for only half his original position — then stayed with it until the danger signal came.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q900. Did Livermore care why another operator abandoned the rye market?

**A:** No. He reasoned the result would be the same either way and said the man's reason did not concern him — only the market's action mattered.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q901. How did Livermore feel once his wheat short broke below the $2.00 Pivotal Point?

**A:** He felt sure of his position and said he never had any worries about that trade.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q902. What rule did Livermore break by placing a limit order before the market opened?

**A:** Experience had taught him not to give an order at a specified price before the opening, yet temptation overcame his better judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q903. What did Livermore tell himself after breaking his pre-opening order rule?

**A:** "It serves you right for breaking a rule you know you should not have broken" — calling it a case of human instinct overcoming innate judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q904. How did Livermore's broken rule turn out on the wheat purchase?

**A:** By chance it worked in his favour: his floor agent waited for the opening and filled the order far below his limit, saving about $350,000 — the first time he had ever received such an execution.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Luck, fate, chance & the unexpected

### Q905. What benefit did Livermore see in short sellers during panics?

**A:** Shorts become willing buyers, and those buyers act as a much-needed stabilizer in times of panic.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q906. Whom did Livermore expect to replace the old-style speculator after 1940?

**A:** The "semi-investor," who would make money more slowly but over time make more and be able to keep it, operating only at the psychological time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q907. Why did the difficulty of filling Livermore's second wheat order encourage him?

**A:** Because it was much harder to accumulate the second five million bushels than the first, showing the market was in a strong position.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q908. Did Livermore foresee the full size of the 1924 wheat bull market?

**A:** No. He calculated a move of several months but admitted he did not realize the full possibilities ahead.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q909. What anomaly alerted Livermore that the 1925 wheat market was in trouble?

**A:** Rye, which had always led wheat's advances, lagged badly in the recovery — something entirely new that struck him forcibly as a sign something was wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q910. How did Livermore test his analysis of the rye market before acting in wheat?

**A:** He sold rye in three separate 200,000-bushel orders, watching how the market absorbed each one, until the lack of buying support confirmed his view.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control


---

## Part 2 · *How to Trade in Stocks* (1940) — Ch. VIII, "The Livermore Market Key"

### Q911. What realization took Livermore many years of speculation to reach?

**A:** That nothing new was happening in the market — price movements simply repeated, with the same general pattern despite variations among stocks.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q912. Why were Livermore's first record-keeping efforts unfruitful?

**A:** Because he had a purely speculative mind and was trying to trade in and out constantly, catching small intermediate moves — which he came to recognize as wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q913. How did Livermore use ink colour to influence his own perception of trends?

**A:** He recorded Upward Trend prices in black ink and Downward Trend prices in red, so the persistent colours "talked" to him and impressed the actual trend on his mind.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q914. How strictly did Livermore follow his recording rules?

**A:** He said he never deviated, made no exceptions, and made no excuses when results were not what he anticipated.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q915. How did Livermore describe his confidence in the six-point recording rule?

**A:** He said it would be presumptuous — even misleading and insincere — to claim he had found the exact point; he only felt he had arrived somewhere near a usable basis.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q916. What mental quality did Livermore say his method depends upon?

**A:** Courage to act, and act promptly, when the records say so — there is no place for vacillation, and you must train your mind accordingly.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q917. Why did Livermore warn against waiting for explanations before acting?

**A:** If you wait for someone else's explanations, reasons or reassurance, the time for action will have escaped.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q918. What did the 1939 steel stocks example prove to Livermore?

**A:** That waiting for a "good reason" is folly: the steels lagged for months before the public learned that British and Canadian sales explained it, by which time prices were much lower.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q919. What did Livermore say is reason enough to change your opinion?

**A:** Whenever the market does not act right or as it should — change your opinion, and change it immediately.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q920. What did Livermore say about the timing of learning the reasons behind price action?

**A:** There is always a reason for a stock's behaviour, but you will probably learn it only later, when it is too late to act on profitably.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q921. How did Livermore approach the task of keeping price records?

**A:** He said the urge to keep records fell upon him and that he undertook it "with some zest."

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q922. What kept Livermore going when his early records were not useful?

**A:** He kept recording, confident the records had a genuine value that only awaited his discovery.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Resilience, bankruptcy & comebacks

### Q923. How did Livermore decide what to stop paying attention to?

**A:** Once he concluded that minor intermediate swings were only confusing, he resolved they were no longer to be his concern.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q924. Why did Livermore stress that the prices in his records were "not my prices"?

**A:** To emphasize objectivity: the figures were actual prices registered in the market, not his opinions or wishes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance


---

## Part 2 · *How to Trade in Stocks* (1940) — Ch. IX, "Explanatory Rules"

### Q925. What role did patience and attention play in Livermore's Pivotal Point rules?

**A:** His rules required watching closely whenever prices approached a marked Pivotal Point and letting the subsequent action decide whether to act.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q926. Why did Livermore require two related stocks to confirm a trend change?

**A:** To avoid being caught by a false movement in a single stock; the combined "Key Price" of two stocks in a group gave reasonable assurance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q927. What did Livermore's rules say indicates that an upward trend is over?

**A:** If, after a natural reaction, a stock fails to carry through its previous Pivotal Point and instead sells three or more points below it, the upward trend is indicated to be over.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control


---

## Part 3 · Life, Habits, Relationships, Money & Final Years (biographical and period sources)

### Q928. What kind of family did Livermore come from?

**A:** He was born on July 26, 1877, in Shrewsbury, Massachusetts, to a poverty-stricken family, and moved to Acton, Massachusetts, as a child.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q929. How early did Livermore learn to read and write?

**A:** According to Business Insider (cited by Wikipedia), he learned to read and write at about three and a half.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q930. Why did Livermore leave home at fourteen?

**A:** His father pulled him out of school to work on the farm; with his mother's blessing, he ran away.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q931. What role did Livermore's mother play in his decision to leave the farm?

**A:** She gave her blessing to his running away when his father took him out of school — support that let him escape farm labour for the brokerage world.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q932. What was Livermore's first job and pay in Boston?

**A:** In 1891, at fourteen, he became a "board boy" posting stock quotes at a Boston branch of PaineWebber, at $5 a week.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q933. When did Livermore make his first market profit, and how?

**A:** In 1892, at fifteen, he bet on five shares of the Chicago, Burlington and Quincy Railroad at a bucket shop and made $3.12.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q934. What did the nickname "Boy Plunger" originally imply?

**A:** "Plunger" was a colloquial term for a reckless gambler or speculator; fellow traders gave him the name when, at sixteen, he was earning about $200 a week in Boston bucket shops.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q935. How did Livermore's mother view his bucket-shop earnings?

**A:** When he brought home $1,000 to repay the $5 she had given him before he left, she disapproved of his "gambling"; he countered that he was not gambling but "speculating."

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q936. What distinction did Livermore draw for his mother between gambling and speculating?

**A:** He insisted his trading was speculation, not gambling — a distinction he defended from his teens onward.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q937. How did Livermore respond to being banned by Boston bucket shops?

**A:** He tried disguises and false names to keep trading, which only delayed a city-wide ban caused by his consistent winning.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Resilience, bankruptcy & comebacks

### Q938. What happened at Haight & Freese, the last Boston bucket shop that would take his business?

**A:** They gradually widened the bid-ask spread and imposed restrictive margins, making it harder and riskier for him to profit.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Resilience, bankruptcy & comebacks

### Q939. How did Livermore fare right after moving to New York in 1900?

**A:** Arriving September 14, 1900, at twenty-three, he traded the long side of a strong bull market and turned $10,000 into $50,000 in five days.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Hope, fear, greed & emotional control

### Q940. What happened when Livermore went short in May 1901?

**A:** Anticipating a correction, he shorted on heavy margin and lost his entire stake because the ticker tape was not updated fast enough for current decisions.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Mistakes, losses & learning from them

### Q941. How did Livermore rebuild after losing his stake in 1901?

**A:** He borrowed $2,000 from Edward Francis Hutton and moved to St. Louis, where he was not known, to bet at bucket shops again.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Resilience, bankruptcy & comebacks

### Q942. What was Livermore's first big win, according to Wikipedia?

**A:** In 1901, at twenty-four, he bought Northern Pacific stock and turned $10,000 into $500,000.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Hope, fear, greed & emotional control

### Q943. What does Wikipedia say prompted Livermore's 1906 Union Pacific short?

**A:** It reports that while vacationing in Palm Beach he took a massive short position in Union Pacific at the direction of Thomas W. Lawson, the day before the San Francisco earthquake, for a $250,000 profit.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Independence, tips & self-reliance

### Q944. What happened when Livermore later let Ed Hutton talk him out of a Union Pacific long?

**A:** Hutton, his friend and the owner of the brokerage he mostly used, erroneously convinced him to close the position, and he lost $40,000.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Independence, tips & self-reliance

### Q945. How much did Livermore make during the Panic of 1907?

**A:** His huge short positions reportedly made him $1 million in a single day.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Ego, vanity, pride & humility

### Q946. How did Livermore respond when J. P. Morgan asked him to stop short selling in 1907?

**A:** Morgan, whom Wikipedia calls his idol, asked him to refrain; Livermore agreed, switched to profiting from the rebound, and raised his net worth to $3 million.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q947. How did Livermore regard J. P. Morgan?

**A:** As his idol — which helps explain why he complied when Morgan asked him to stop selling during the 1907 panic.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Ego, vanity, pride & humility

### Q948. How did Livermore spend his 1907 fortune?

**A:** He bought a $200,000 yacht, a rail car and an apartment on the Upper West Side, joined exclusive clubs and had mistresses.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Money, spending & wealth

### Q949. What happened when Livermore followed cotton trader Theodore Price's advice in 1908?

**A:** Price told him to buy cotton while secretly selling; Livermore lost most of his previous year's profits and, not fully recovered, filed for bankruptcy in 1915.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Mistakes, losses & learning from them

### Q950. What does the Theodore Price episode show about Livermore's vulnerability?

**A:** That even a fiercely independent trader could be undone by trusting another speculator's advice — the person urging him to buy was quietly on the other side.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Independence, tips & self-reliance

### Q951. Why did Livermore say he cornered the cotton market after World War I?

**A:** When President Woodrow Wilson called him to the White House and asked why, he reportedly replied, "To see if I could, Mr. President."

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Ego, vanity, pride & humility

### Q952. What does Livermore's answer to President Wilson suggest about his motivation?

**A:** It suggests a love of challenge and testing himself, not just profit — consistent with his lifelong drive to prove he was right.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q953. How did Livermore resolve his post-war cotton corner?

**A:** After the White House discussion he agreed to sell the cotton back at break-even, preventing a troublesome price rise.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Ethics, fairness & views on manipulation

### Q954. What did Livermore do in the grain markets and Piggly Wiggly in 1924–1925?

**A:** Wikipedia says he made $10 million trading wheat and corn in a battle with Arthur Cutten and engineered a short squeeze in Piggly Wiggly stock.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Ethics, fairness & views on manipulation

### Q955. How did Livermore hide his short selling in early 1929?

**A:** He used more than 100 stockbrokers to keep anyone from seeing how large his short positions were.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Discipline, rules & self-control

### Q956. How much was Livermore down before the 1929 crash, and what did he do?

**A:** By spring 1929 he was down more than $6 million on paper, yet he held his short positions until the crash.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Patience, timing & sitting tight

### Q957. How much did Livermore reportedly make in the 1929 crash?

**A:** About $100 million.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Money, spending & wealth

### Q958. How did the public treat Livermore after the 1929 crash?

**A:** After newspapers called him the "Great Bear of Wall Street," the public blamed him for the crash; he received death threats and hired an armed bodyguard.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Stress, mental health & final years

### Q959. Which events does Wikipedia link to the decline in Livermore's mental health?

**A:** His second divorce in 1932, the non-fatal shooting of his son by his ex-wife in 1935, and a lawsuit from a Russian mistress.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Stress, mental health & final years

### Q960. What external change affected Livermore's trading in the 1930s?

**A:** The creation of the U.S. Securities and Exchange Commission in 1934 brought new rules that affected the way he traded.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Resilience, bankruptcy & comebacks

### Q961. What were the figures in Livermore's 1934 bankruptcy?

**A:** He filed for bankruptcy — his third, according to Wikipedia — listing assets of $84,000 and debts of $2.5 million.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Resilience, bankruptcy & comebacks

### Q962. What happened to Livermore's Chicago Board of Trade membership in 1934?

**A:** He was suspended as a member on March 7, 1934.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Stress, mental health & final years

### Q963. What did Livermore do about his large tax bill in 1937?

**A:** He paid off an $800,000 tax bill; the New York Times noted his attorney was silent about any plans for another comeback.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q964. What business did Livermore start in 1939?

**A:** A financial advisory business selling a technical analysis system.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Resilience, bankruptcy & comebacks

### Q965. Which book about crowd psychology was one of Livermore's favourites?

**A:** Charles Mackay's Extraordinary Popular Delusions and the Madness of Crowds (1841) — also a favourite of his close friend Bernard Baruch.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Study, self-knowledge & mental models

### Q966. Who was one of Livermore's close friends among great speculators?

**A:** Bernard Baruch, a stock trader who shared his fondness for Mackay's book on crowd delusions.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q967. What did Livermore enjoy outside the market?

**A:** Fishing; in 1937 he caught a 486-pound swordfish, nearly a club record at Montauk.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q968. How quickly did Livermore marry his first wife?

**A:** He married Nettie Jordan of Indianapolis in October 1900, at twenty-three, after knowing her only a few weeks.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q969. What damaged Livermore's first marriage early on?

**A:** Less than a year after marrying he went broke and asked Nettie to pawn the jewellery he had bought her for a new stake; she refused, permanently damaging the relationship.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q970. How did Livermore show loyalty to his first wife's family after their separation?

**A:** He funded the legal defence of his brother-in-law, Chester S. Jordan, who was charged with murdering his wife.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q971. When did Livermore's first marriage formally end?

**A:** He and Nettie separated soon after the jewellery dispute but did not divorce until October 1917.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q972. Whom did Livermore marry in 1918?

**A:** Dorothea "Dorothy" Fox Wendt, a former Ziegfeld Follies dancer, on December 2, 1918, when he was forty.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q973. Did Livermore remain faithful in his second marriage?

**A:** No; Wikipedia, citing Business Insider, says he had affairs with several Ziegfeld dancers.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q974. What children did Livermore have?

**A:** Two sons with Dorothy: Jesse Livermore II, born in 1919, and Paul, born in 1922.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q975. How generous was Livermore with household spending in his second marriage?

**A:** He bought an expensive house in Great Neck and let his wife spend as much as she wanted on furnishings.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Money, spending & wealth

### Q976. What frightening event happened at Livermore's home in 1927?

**A:** He and his wife were burgled at gunpoint.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Stress, mental health & final years

### Q977. What strained Livermore's second marriage?

**A:** Dorothy's drinking, Livermore's affairs with other Ziegfeld dancers, and the couple's lavish spending.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q978. How did Livermore's second marriage end?

**A:** Dorothy filed for divorce in 1931; it was granted on September 16, 1932, she immediately married her new partner, kept custody of the sons and received a $10 million settlement.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q979. How did the fate of the Great Neck house affect Livermore?

**A:** Dorothy sold the house — on which he had spent $3.5 million — for $222,000, and it was torn down, which Wikipedia says depressed Livermore.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Stress, mental health & final years

### Q980. Whom did Livermore marry in 1933 and how had they met?

**A:** Singer and socialite Harriet Metz Noble, on March 28, 1933; they met in Vienna in 1931, where she was performing and he was in the audience on vacation.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q981. What nickname did Livermore use for his third wife?

**A:** He called Harriet "Nina."

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q982. Who suggested that Livermore write How to Trade in Stocks?

**A:** His son, Jesse Jr., suggested it in late 1939.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q983. How was How to Trade in Stocks received in 1940?

**A:** It did not sell well, as World War II was under way and interest in the stock market was low; his methods were controversial and reviews were mixed.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Hope, fear, greed & emotional control

### Q984. When and where did Livermore die?

**A:** He died by suicide on Thanksgiving Day, November 28, 1940, at the Sherry-Netherland hotel in Manhattan, where he usually had cocktails.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Stress, mental health & final years

### Q985. To whom did Livermore address his final note, and what feelings did it express?

**A:** It was addressed to his wife Harriet ("Nina") and expressed exhaustion with struggling, feelings of being unworthy of her love, and a sense that he had failed.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Stress, mental health & final years

### Q986. What was Livermore's financial position at his death compared with his peak?

**A:** Once among the richest people in the world, at his death he had liabilities greater than his assets.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Lead. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Money, spending & wealth

### Q987. How is Livermore's legacy debated?

**A:** Some regard him as the greatest trader who ever lived; others see his life as a cautionary tale about using leverage to chase large gains instead of smaller, more consistent returns.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Lead. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Ego, vanity, pride & humility

### Q988. Why are Livermore's principles still studied?

**A:** Wikipedia notes that his principles — including the effects of emotion on trading — continue to be studied.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Lead. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Study, self-knowledge & mental models

### Q989. What method did Livermore rely on in an era of poor financial disclosure?

**A:** With accurate financial statements rare and manipulation rampant, he relied on what is now called technical analysis — reading price action.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Lead. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Study, self-knowledge & mental models

### Q990. What modern trading style is Livermore considered a pioneer of?

**A:** Day trading.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Lead. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q991. What nicknames did Livermore acquire?

**A:** "Boy Plunger," "The Great Bear of Wall Street," and "The Wolf of Wall Street."

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Infobox. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q992. How did TIME describe Livermore's last evening at the Stork Club?

**A:** A society photographer asked to take his picture; he agreed but remarked it would be the last one, as he was "going away for a long time," then sat brooding while his wife danced with friends.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q993. How did TIME describe Livermore's origins?

**A:** As a towheaded greenhorn from West Acton, Massachusetts, the son of a poor Yankee farmer.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q994. What choice did Paine, Webber put to the teenage Livermore, according to TIME?

**A:** They told him to stay out of the bucket shops or quit his job — and he quit.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Independence, tips & self-reliance

### Q995. How long did it take Livermore to master the New York market, according to TIME?

**A:** TIME said Wall Street quickly relieved him of his bankroll and it took him eight years to catch on to the New York market.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Mistakes, losses & learning from them

### Q996. How did TIME characterize Livermore's 1906 earthquake profit?

**A:** As requiring "an act of God": a hunch at Atlantic City to short Union Pacific in a roaring bull market, followed two days later by the San Francisco earthquake.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Luck, fate, chance & the unexpected

### Q997. What lesson did TIME say Livermore drew from the 1906 windfall?

**A:** That big money could be made only on the big swings — and he now had enough capital to play that way.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience, timing & sitting tight

### Q998. What reputation did Livermore gain from the 1907 panic, according to TIME?

**A:** While older and wiser traders were wiped out, he made about a million and a "reputation beyond price"; at thirty he was again dubbed the Boy Plunger, this time by Wall Street.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Ego, vanity, pride & humility

### Q999. How much did Livermore spend trying to save his brother-in-law, according to TIME?

**A:** TIME reported he spent $200,000 trying to save his brother-in-law from execution for killing his wife.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Relationships, loyalty & personal life

### Q1000. According to TIME, what did Livermore care about in stocks?

**A:** Nothing about the stocks themselves — only their quotations.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1001. What was Livermore's "60/40" theory, according to TIME?

**A:** He expected to be right 60% of the time and wrong 40%, and to pyramid a fortune out of the 20% difference.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Study, self-knowledge & mental models

### Q1002. How did TIME describe Livermore's situation from 1911 to 1914?

**A:** A directionless market that "couldn't make up its mind," which for him meant starvation; in 1915 he declared bankruptcy.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Resilience, bankruptcy & comebacks

### Q1003. How long did Livermore watch Bethlehem Steel before buying in 1915, according to TIME?

**A:** Six weeks, until he judged it ripe; the day after he bought, it jumped 45 points.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience, timing & sitting tight

### Q1004. How much did Livermore make in the two years after his 1915 comeback, according to TIME?

**A:** Roughly $5,000,000, bulling and bearing his way through the war markets.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Resilience, bankruptcy & comebacks

### Q1005. What did TIME report about Livermore's Piggly Wiggly campaign?

**A:** Hired to push the stock after the war, he drove it up 52 points in a day and cornered it, forcing the Exchange to set aside its rules and give shorts five days to cover.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Ethics, fairness & views on manipulation

### Q1006. How did Livermore trade the 1925 wheat market, according to TIME?

**A:** He bought in 5,000,000-bushel lots while it rose, turned bear at the top and sold 50,000,000 bushels short, for roughly $10,000,000 profit.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Discipline, rules & self-control

### Q1007. What anecdote did TIME tell about Livermore's impatience with travel discomfort?

**A:** Unable to get a lower berth on a Florida train in 1927, he chartered a special train from Palm Beach to Jacksonville.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Money, spending & wealth

### Q1008. How did Livermore run his office during the late-1920s bull market, according to TIME?

**A:** He barricaded himself and a staff of about twenty in a Squibb Building suite with a nameless, guarded door; no one could leave while the market was open and only outgoing calls were allowed.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1009. How did TIME picture Livermore at work?

**A:** Like a "grand croupier," sitting with a bank of telephones at his elbow and his sharp blue eyes on his private quotation board.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1010. What did TIME say about the stories that Livermore caused the 1929 crash?

**A:** It noted angry stories claimed he smashed the market, but asserted that the crash had in fact smashed him — reporting he was short 20,000 and long 80,000 shares.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Crowd psychology & human nature

### Q1011. What did TIME report about Livermore's second divorce and the Great Neck estate?

**A:** Three years after the crash his second wife divorced him and married a former Prohibition agent; to satisfy her debts he sold his $1,350,000 Great Neck estate for $169,000.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Relationships, loyalty & personal life

### Q1012. How did TIME summarize Livermore's position in 1934?

**A:** A year after marrying Harriet Metz Noble he was bankrupt again — TIME called it his fourth, for $2,259,000 — and "at 56, he was back where he started at 16."

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Resilience, bankruptcy & comebacks

### Q1013. Why did TIME believe Livermore could not make another comeback?

**A:** It said he would undoubtedly have come back and paid his debts if the SEC had not changed the rules; by 1937 the market was too strictly regulated for operators of his type.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Resilience, bankruptcy & comebacks

### Q1014. What did TIME say Livermore never learned about securing his future?

**A:** That he was never a real market insider and never learned that it can be better to take stock than cash — to gain control of a business that could support him in old age.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Study, self-knowledge & mental models

### Q1015. How did TIME sum up Livermore's identity?

**A:** "A trader, a gambler — one of the sharpest."

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1016. How did TIME interpret Livermore's decision to publish his system and trade for customers?

**A:** As a sign that he was through, adding its own judgment that no man who could make money for himself ever told the public how to do it.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Ego, vanity, pride & humility

### Q1017. How did TIME describe Livermore's behaviour on his last day?

**A:** Tense and distraught, he lunched alone, spoke to no one, and periodically wrote in a small memorandum book.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Stress, mental health & final years

### Q1018. What did TIME report his final note repeated?

**A:** TIME reported the eight-page note to his wife repeatedly expressed that he was tired of fighting, felt unworthy of her love, and considered himself a failure.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Stress, mental health & final years

### Q1019. How many times did Livermore go bankrupt?

**A:** Sources differ: Wikipedia calls the 1934 filing his third bankruptcy, while TIME (1940) called it his fourth.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing Forbes (1999). https://en.wikipedia.org/wiki/Jesse_Livermore ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Resilience, bankruptcy & comebacks

### Q1020. What did Livermore's Great Neck estate sell for?

**A:** Wikipedia says Dorothy sold it for $222,000 after he had spent $3.5 million on it; TIME says he sold the estate, valued at $1,350,000, for $169,000 to satisfy her debts. Both describe a steep, painful loss.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life, citing Business Insider (2015). https://en.wikipedia.org/wiki/Jesse_Livermore ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Money, spending & wealth

### Q1021. Did Livermore profit or lose in the 1929 crash?

**A:** Wikipedia reports about $100 million in profit from his shorts; TIME (1940) claimed the crash "smashed him," citing a net long position. The legend and this contemporary account conflict.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing Business Insider (2015). https://en.wikipedia.org/wiki/Jesse_Livermore ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Crowd psychology & human nature

### Q1022. How did Livermore's standing change between 1907 and 1934?

**A:** After 1907 Wall Street gave him "a reputation beyond price" (TIME); by 1934 he was bankrupt and suspended from the Chicago Board of Trade (Wikipedia).

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing Smitten (2001). https://en.wikipedia.org/wiki/Jesse_Livermore ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Ego, vanity, pride & humility

### Q1023. How did Livermore's marriages intersect with his financial cycles?

**A:** His first marriage was damaged when he went broke and asked his wife to pawn her jewellery (Wikipedia); TIME links the sale of his Great Neck estate to satisfying his second wife's debts after their divorce.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life, citing Business Insider (2015). https://en.wikipedia.org/wiki/Jesse_Livermore ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Relationships, loyalty & personal life

### Q1024. What clues to Livermore's state of mind appear in his final years?

**A:** Wikipedia records a decline in his mental health during the 1930s; TIME describes him brooding at the Stork Club and tense and distraught the following day.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Stress, mental health & final years

### Q1025. What did TIME report in 1925 about rumours that Livermore had quit the market?

**A:** Rumours spread that, at one of the peaks of his success — estimated at $20,000,000 — he intended to get out of the stock market for good.

*Source:* TIME, "Business: Nevermore?" (June 1, 1925). https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Money, spending & wealth

### Q1026. What did 1925 rumours say Livermore had done with his office tickers?

**A:** That he had removed all the tickers from his office and had not traded a share of stock for as much as a year.

*Source:* TIME, "Business: Nevermore?" (June 1, 1925). https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Discipline, rules & self-control

### Q1027. Why was Livermore rumoured in 1925 to be turning to grain and commodities?

**A:** Because those markets were considered statistically more of a known quantity than the stock market.

*Source:* TIME, "Business: Nevermore?" (June 1, 1925). https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Study, self-knowledge & mental models

### Q1028. How did Wall Street receive the 1925 rumour of Livermore's retirement?

**A:** Everyone listened to the accounts, but many were sceptics.

*Source:* TIME, "Business: Nevermore?" (June 1, 1925). https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Crowd psychology & human nature

### Q1029. Is it known exactly how Livermore lost his fortune in the 1930s?

**A:** No. Wikipedia notes that it is unknown exactly how it happened, though he eventually lost his fortune and filed for bankruptcy in 1934.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Study, self-knowledge & mental models

### Q1030. What did Livermore do after his 1927 Mexican Petroleum campaign, according to TIME?

**A:** Having pushed the stock up 75 points, he suddenly went off on vacation "with another bull fortune in his pocket."

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1031. What breadth of knowledge did Livermore tell Wyckoff the market requires?

**A:** He said no one can succeed without a fundamental knowledge of economics and familiarity with conditions of every sort — a company's finances, history and production, its industry, and the general economic situation.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Study, self-knowledge & mental models

### Q1032. What two essentials of market success did Livermore name to Wyckoff?

**A:** Knowledge and patience.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience, timing & sitting tight

### Q1033. Why did Livermore tell Wyckoff that so few people succeed in the market?

**A:** Because they have no patience: they want to get rich quickly and tend to buy when things are going up and near the top, rather than waiting.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Crowd psychology & human nature

### Q1034. How did Livermore rank patience among the elements of success, according to Wyckoff?

**A:** He said that in the long run patience counts more than any other element except knowledge.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience, timing & sitting tight

### Q1035. What was Livermore's morning routine, according to Wyckoff?

**A:** He made sure of plenty of sleep, rose early refreshed, and spent an hour or two before breakfast studying world conditions — banking, trade, money, crops, corporate reports and statistics.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Discipline, rules & self-control

### Q1036. Why did Livermore do his studying early in the morning, according to Wyckoff?

**A:** Because his mind was then rested and cleared of the previous day's impressions — like a fresh photographic plate — and the quiet house let him think without interruption.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Discipline, rules & self-control

### Q1037. To what did Wyckoff attribute Livermore's success?

**A:** To a deep study of the stock market and of himself — which Wyckoff called the way to succeed at anything.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Study, self-knowledge & mental models

### Q1038. Where did Livermore say the real news is found, according to Wyckoff?

**A:** Not in the headlines; one must seek it elsewhere.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Study, self-knowledge & mental models

### Q1039. Why did Livermore avoid sitting among other traders in a brokerage office, according to Wyckoff?

**A:** Because the neighbour in the next chair always wants to share his hopes and fears — what he sees, hears, thinks or knows — which clouds independent judgment.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Independence, tips & self-reliance

### Q1040. What small personal work habit did Wyckoff record about Livermore's telephoning?

**A:** That he did his telephoning standing up.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Character, temperament & habits of mind

### Q1041. What did Livermore consider essential to sound, independent judgment, according to Wyckoff?

**A:** Silence and seclusion: thinking, planning and execution are best done with concentration, away from the broker's office.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Independence, tips & self-reliance

### Q1042. Why did Livermore think insiders are often poor judges of their own stocks?

**A:** Wyckoff reported his view that insiders know too much and stand too close to see weak spots, and are often ignorant of technical market considerations.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Crowd psychology & human nature

### Q1043. What "appalling" habit of the public did Livermore point out, according to Wyckoff?

**A:** The public takes profits of two or three points but stands for losses of ten to thirty points or more — reversing the first principle of cutting losses and letting profits run.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Hope, fear, greed & emotional control

### Q1044. When did Livermore close out a trade, according to Wyckoff?

**A:** Whenever it did not act right — regardless of whether it stood at break-even, a little above, or a little below his entry.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Discipline, rules & self-control

### Q1045. How do TIME and Wyckoff describe Livermore's need for isolation at work?

**A:** TIME describes a guarded office with a nameless door where no one could leave during trading hours; Wyckoff reports he considered silence and seclusion essential to independent judgment.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/ ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Independence, tips & self-reliance


---

## Part 4 · Cross-Source Synthesis (two or more sources compared)

### Q1046. How consistent was Livermore's view of hope and fear between 1923 and 1940?

**A:** Very consistent. Reminiscences says the trader must reverse his instincts — fear a loss growing and hope a profit grows — and How to Trade in Stocks repeats that people confuse the two, hoping when they should fear and fearing when they should hope.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q1047. How did Livermore's rule on losing positions develop from his cotton mistakes to his 1940 book?

**A:** In Reminiscences he admits selling profitable wheat while keeping losing cotton; by 1940 he states flatly that one should take the first small loss and never average losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1048. Did Livermore's distrust of tips change between 1923 and 1940?

**A:** No. Reminiscences argues that trading on tips makes you dependent on the tipster, and How to Trade in Stocks says few people make money on tips and many cannot use them even when they get them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q1049. How do Livermore's two books treat inside information?

**A:** Both warn against it: Reminiscences describes anonymous insider statements misleading the public, and How to Trade in Stocks tells traders to write "beware of inside information" in their notebooks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q1050. How does "sitting tight" in Reminiscences relate to the Pivotal Point in How to Trade in Stocks?

**A:** Both are about patience. Reminiscences credits his big money to sitting tight; How to Trade in Stocks explains that entering at a Pivotal Point builds a profit cushion that supplies the courage to sit through reactions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q1051. Where does Livermore say "there is nothing new in Wall Street" in his books?

**A:** Reminiscences presents it as a lesson learned at fourteen; How to Trade in Stocks says forty years of records proved nothing new ever occurs in speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q1052. How do the two books decide who is "right"?

**A:** Both make the market the judge: in Reminiscences he is right only when he makes money, and How to Trade in Stocks says markets are never wrong while opinions often are.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q1053. How do the two books describe the urge to trade constantly?

**A:** Reminiscences calls the constant trader the "Wall Street fool"; How to Trade in Stocks says perhaps four or five commitments a year are justified, and that daily traders lay the groundwork for the patient trader's profits.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q1054. How do the 1923 "hunches" compare with the 1940 "subconscious tip-off"?

**A:** Both describe unease before a market turn — the Sugar episode in Reminiscences and the restless nights in How to Trade in Stocks — explained as inner signals built from experience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q1055. Did Livermore treat his intuition as mystical?

**A:** No. Reminiscences attributes "hunches" to observation and experience, and How to Trade in Stocks calls the inner tip-off a product of long study while preferring a cold, rule-based formula.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q1056. How did Livermore try to protect his money from his own spending?

**A:** After his 1915 comeback he bought annuities and set up trusts (Reminiscences); in 1940 he urged traders to withdraw half their profits and lock them away (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Money, spending & wealth

### Q1057. How did Livermore's view of his own spending change over time?

**A:** In Reminiscences he said the more he made the more he spent; in How to Trade in Stocks he regretted not withdrawing profits consistently and confessed losing millions in ventures outside Wall Street.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q1058. How do the two books describe Livermore's first trade?

**A:** Both give a $3.12 profit on Chicago, Burlington & Quincy shares bought jointly with a friend. Reminiscences stresses testing his notebook; How to Trade in Stocks adds that he first recorded fictitious trades.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q1059. How do Reminiscences and the 1940 preface describe his first $1,000 and his mother?

**A:** Reminiscences says he laid the cash before her at fifteen and she worried it was not real money; Dies's preface says he dumped $1,000 in five-dollar bills into her lap and she was most surprised.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Relationships, loyalty & personal life

### Q1060. Do the sources agree on Livermore's school mathematics feat?

**A:** Not exactly. Reminiscences says he did three years of arithmetic in one; Dies's preface says he completed four years of mathematics in a single year while working as a board marker.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q1061. Do the sources agree on why Livermore shorted Union Pacific before the 1906 earthquake?

**A:** No. Reminiscences and TIME describe an unexplained hunch during an Atlantic City vacation; Wikipedia, citing the New York Times, says he acted at Thomas W. Lawson's direction while in Palm Beach.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing D. Henriques, NYT (2001). https://en.wikipedia.org/wiki/Jesse_Livermore ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Intuition, hunches & the subconscious

### Q1062. Who talked Livermore out of his Union Pacific position at Saratoga?

**A:** Reminiscences calls the broker "Ed Harding" (Lefèvre used pseudonyms); Wikipedia names Edward Hutton. Both show a trusted broker's advice overriding his own reading, at a cost.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing Business Insider (2015). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Independence, tips & self-reliance

### Q1063. How long did Livermore wait before buying Bethlehem Steel in 1915?

**A:** Accounts differ: Reminiscences mentions waiting two weeks while it rose thirty points, How to Trade in Stocks says about three weeks, and TIME says six weeks. All agree the waiting was deliberate.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience, timing & sitting tight

### Q1064. Who was the cotton adviser behind Livermore's 1908 losses?

**A:** Reminiscences calls him "Percy Thomas"; Wikipedia identifies the real trader as Theodore H. Price, who urged him to buy while secretly selling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing NYT (Feb. 18, 1915). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Mistakes, losses & learning from them

### Q1065. What did Livermore think of charts in 1923 and 1940?

**A:** Reminiscences warns that average chart readers become obsessed with peaks and dips; How to Trade in Stocks says charts never appealed to him and that he preferred keeping his own price records.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q1066. How did Livermore's record-keeping develop over his life?

**A:** From a boyhood notebook of predictions checked against the tape (Reminiscences) to a six-column record of trends and Pivotal Points kept in coloured ink (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q1067. Did Livermore always keep his temper with the market?

**A:** Reminiscences says he never lost his temper or argued with the tape, yet How to Trade in Stocks admits he grew angry and disgusted with cotton after his own bad judgment — and calls that a mistake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q1068. How did sleep figure in Livermore's psychology?

**A:** He kept early hours because he could not trade well on too little sleep (Reminiscences), and he described unexplained restless nights as a warning before market turns (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1069. How do the "sleeping point" story and Livermore's restless nights connect?

**A:** Both treat sleep as a gauge: a position too big to sleep with should be cut (Reminiscences), and sudden sleeplessness while holding a big line could signal danger (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q1070. How did Livermore treat luck in his two books?

**A:** He acknowledged unusual and unexpected events (Reminiscences) and described a lucky order fill worth $350,000 that came from breaking his own rule (How to Trade in Stocks), but credited lasting success to method, not luck.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Luck, fate, chance & the unexpected

### Q1071. How do Livermore and TIME frame the role of chance in his career?

**A:** Livermore called life itself a gamble and ranked the unexpected high among speculative hazards (Reminiscences); TIME described his first great windfall as needing "an act of God."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Luck, fate, chance & the unexpected

### Q1072. Where do sources agree that the big money came from big swings?

**A:** Reminiscences says the money lies in main movements, not fluctuations; TIME says that after 1906 he had learned big money could be made only on the big swings.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience, timing & sitting tight

### Q1073. How did Livermore's secrecy show up early and late in life?

**A:** As a youth he kept his business to himself and played a lone hand (Reminiscences); in the late 1920s he worked behind a guarded, nameless office door (TIME).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Independence, tips & self-reliance

### Q1074. How did Livermore's willingness to share his methods change?

**A:** In Reminiscences he would say whether he was bullish or bearish but never which stock to buy; in 1940 he published his rules, which Dies called an unusually frank move among top speculators.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q1075. How did contemporaries read Livermore's 1940 book?

**A:** Dies praised it as a frank, audacious revelation of a lifetime's method; TIME saw publishing the system and trading for customers as a sign he was finished.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Ego, vanity, pride & humility

### Q1076. How did public blame follow Livermore through his career?

**A:** In Reminiscences he complains that gossips blamed him for every decline after 1907; after 1929, Wikipedia says the public blamed him for the crash and he received death threats.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing Forbes (1999). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Crowd psychology & human nature

### Q1077. How did Livermore's view of "bear raids" contrast with how the public saw him?

**A:** He argued that no manipulation can keep stocks down unless conditions justify it (Reminiscences), yet after 1929 the public cast him as the villain of the crash (Wikipedia).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing Forbes (1999). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Crowd psychology & human nature

### Q1078. How did gratitude and loyalty shape Livermore's decisions?

**A:** Gratitude to Dan Williamson tied his hands in the market (Reminiscences), and loyalty led him to fund his brother-in-law's legal defence even after separating from his wife (Wikipedia).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life, citing Smitten (2001) and NYT (1908). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q1079. What pattern links "Percy Thomas" in Reminiscences and Theodore Price in history?

**A:** In both, a persuasive cotton expert led him to abandon his own judgment — a recurring vulnerability to strong personalities that cost him a fortune.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing NYT (1915) and Business Insider (2015). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Independence, tips & self-reliance

### Q1080. How do the two books describe self-knowledge?

**A:** Reminiscences says a trader must know himself thoroughly, including his capacity for folly; How to Trade in Stocks admits he was human and subject to weaknesses such as impatience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q1081. How did Livermore guard against stubbornness about market direction?

**A:** Reminiscences says a man need not "marry" one side of the market; How to Trade in Stocks avoids the words bullish and bearish so that a reversal is easier to accept.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1082. What did Livermore say about changing his mind?

**A:** Don't stay wedded to one side (Reminiscences), and change your opinion immediately whenever the market does not act as it should (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1083. Was Livermore a gambler or a speculator?

**A:** He insisted to his mother that he was figuring and speculating, not gambling (Reminiscences; Wikipedia). TIME's 1940 profile nonetheless called him "a trader, a gambler — one of the sharpest."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life, citing Forbes (1999). https://en.wikipedia.org/wiki/Jesse_Livermore ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1084. How did Livermore distinguish speculation from gambling?

**A:** Reminiscences calls grasping the difference between stock gambling and stock speculation vital; How to Trade in Stocks says speculation must be run as a business, not treated as a pure gamble.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q1085. Why did Livermore struggle to build lasting wealth outside trading?

**A:** He admitted he never made a dollar outside Wall Street and lost millions in outside ventures (How to Trade in Stocks); TIME said he never learned to take control of a business to support himself in old age.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Mistakes, losses & learning from them

### Q1086. How did Livermore and TIME view the end of the old-style speculator?

**A:** Livermore wrote that the day of the old speculator was gone and the patient "semi-investor" would replace him; TIME said that by 1937 the market was too strictly regulated for operators of his type.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Resilience, bankruptcy & comebacks

### Q1087. How does Livermore's warning about getting rich quickly relate to his legacy?

**A:** He warned that fast money is "unhealthy" and robs traders of balance (How to Trade in Stocks); Wikipedia notes critics see his life as a cautionary tale about using leverage to chase big gains.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Lead, citing K. Fisher (2007). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Hope, fear, greed & emotional control

### Q1088. How did Livermore's interest in crowd psychology show?

**A:** He learned early that market behaviour repeats (Reminiscences), and one of his favourite books was Mackay's Extraordinary Popular Delusions and the Madness of Crowds (Wikipedia).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life, citing Smitten (2004). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Crowd psychology & human nature

### Q1089. How did Livermore's lifestyle compare with the discipline he described?

**A:** Reminiscences stresses early bedtimes and keeping pleasure out of business; Wikipedia records a yacht, a private rail car, exclusive clubs and mistresses after 1907.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing Business Insider (2015). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q1090. To whom did Livermore dedicate How to Trade in Stocks?

**A:** "To Nina" — the nickname he used for his third wife, Harriet Metz Noble.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q1091. What prompted Livermore to put his methods on paper?

**A:** His son Jesse Jr. suggested the book in late 1939 (Wikipedia); in it Livermore says he wrote for people willing to study if someone pointed them in the right direction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life, citing Smitten (2001). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q1092. How did Livermore's emotional state after huge losses compare in 1908 and the 1930s?

**A:** In 1908 he described being sick, nervous and unable to reason calmly (Reminiscences); in the 1930s, divorce, family violence and a lawsuit led to a decline in his mental health (Wikipedia).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Stress, mental health & final years

### Q1093. How does Livermore's claim that money losses never worried him compare with his final days?

**A:** He said money losses never troubled him but "other troubles could and did" (Reminiscences); TIME's account of his last days describes a tense, distraught man whose final note dwelt on failure and exhaustion.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Stress, mental health & final years

### Q1094. How did Livermore's resilience show across repeated busts?

**A:** He said he had been flat broke several times but always believed he would get another chance (Reminiscences); Wikipedia records losses and comebacks from 1901 through the 1930s.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Resilience, bankruptcy & comebacks

### Q1095. How can Livermore mock imaginary trading yet recommend fictitious trades?

**A:** Reminiscences ridicules "ghost gamblers" who prove with imaginary dollars how right they are, while How to Trade in Stocks says he first tested his ability with fictitious trades — as a test of judgment, not a substitute for real risk.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q1096. What did Livermore think about consistently beating the market?

**A:** Reminiscences says no man living can beat the stock market; How to Trade in Stocks says money cannot be made consistently by trading every day or week. Both reject the idea of perpetual winning.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q1097. Why did Livermore insist on doing his own work?

**A:** As a youth his trading was a "one-man business" (Reminiscences); in 1940 he insisted readers keep their own records, do their own thinking and reach their own conclusions (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q1098. How consistent was Livermore's rule for building a position?

**A:** Very: Reminiscences says to buy on a scale up, never down, and How to Trade in Stocks says each purchase should be at a higher price than the last.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1099. What did timing lessons cost Livermore, according to his books?

**A:** Reminiscences says learning to begin at exactly the right time cost him hundreds of thousands of dollars; How to Trade in Stocks says impatience in cotton cost him a million-dollar profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q1100. How does fear of losing a profit appear in both books?

**A:** Reminiscences says fear makes traders take profits too soon; How to Trade in Stocks recounts selling wheat at a 25-cent profit and asking why he had feared losing something he never really had.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q1101. How did Livermore view the public's dependence on others' opinions?

**A:** "The public always wants to be told" (Reminiscences); most people's bullish or bearish feelings come from something overheard or printed (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q1102. How do the two books describe brokers' incentives?

**A:** Brokers live on commissions and may steer the public into buying (Reminiscences), and they often encourage overtrading (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q1103. How did Livermore consistently treat the "why" of price movements?

**A:** As secondary: in Reminiscences the tape does not explain itself and "the reason can wait"; in How to Trade in Stocks waiting for a good reason means missing the moment to act.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q1104. How do bucket-shop margin wipeouts relate to Livermore's later "danger signals"?

**A:** He saw the bucket shop's automatic closing as an ideal stop-loss (Reminiscences); in 1940 his danger signals served the same purpose — prompt exits before losses grew (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1105. How does Livermore's idea of losses as "tuition" fit his 1940 advice?

**A:** He treated losses as tuition paid for experience (Reminiscences), but in 1940 he stressed guarding capital so no loss could jeopardize future operations (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q1106. How did Livermore warn about overconfidence after success?

**A:** Reminiscences blames the "swelled head" for many smashes by brilliant men; How to Trade in Stocks warns that success breeds carelessness and excessive ambition.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Ego, vanity, pride & humility

### Q1107. How does persuasion figure in both books?

**A:** Persuasive personalities overrode his judgment (Reminiscences), and he later warned speculators not to be swayed by excitement, flattery or temptation (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Independence, tips & self-reliance

### Q1108. How did friendship affect Livermore's trading?

**A:** A friend's kindness trapped him at Williamson & Brown (Reminiscences), while another friend wisely told him to stick to speculation and stay out of outside businesses (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Relationships, loyalty & personal life

### Q1109. How did Livermore describe the satisfaction of independent discovery?

**A:** Observation gives the best tips (Reminiscences), and profits from one's own discoveries bring far more satisfaction than profits from tips (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q1110. How did Livermore connect history with human psychology?

**A:** Successful speculation assumes people will repeat their past mistakes (Reminiscences); nothing new ever happens in speculation (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q1111. What did Livermore say about being right at the right time?

**A:** Big money comes from being right at exactly the right time (Reminiscences); entering at a Pivotal Point means starting at the psychological moment (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience, timing & sitting tight

### Q1112. How does "it fails to respond" in Reminiscences echo "danger signals" in How to Trade in Stocks?

**A:** Both teach that when a stock stops behaving as expected, that behaviour alone is reason enough to get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1113. How did Livermore describe stocks as having "behaviour" or "personality"?

**A:** Reminiscences speaks of judging a stock's behaviour; How to Trade in Stocks says stocks have character and personality — some nervous and jumpy, others steady.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q1114. How do the sources portray Livermore's role in manipulation?

**A:** Reminiscences explains manipulation as advertising through the tape and distributing stock without misrepresentation; TIME reports he was hired to push Piggly Wiggly stock after the war.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Ethics, fairness & views on manipulation

### Q1115. How did debt affect Livermore psychologically in 1914 and in 1934?

**A:** In 1914 debt worry blocked his trading until he chose bankruptcy (Reminiscences); in 1934 he went bankrupt again amid mounting personal crises (Wikipedia).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing Forbes (1999). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Stress, mental health & final years

### Q1116. How did Livermore treat obligations to creditors and the government?

**A:** After his 1915–16 comeback he repaid debts that bankruptcy had discharged (Reminiscences), and in 1937 he paid an $800,000 tax bill (Wikipedia).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing NYT (Apr. 1, 1937). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Relationships, loyalty & personal life

### Q1117. How did the "Cotton King" label follow Livermore?

**A:** A 1908 newspaper story dubbed him the cotton king (Reminiscences), and the New York Times later headlined his 1915 bankruptcy "Cotton 'King' A Bankrupt" (cited by Wikipedia).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing NYT (Feb. 18, 1915). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Character, temperament & habits of mind

### Q1118. How did the "Boy Plunger" nickname reflect his changing reputation?

**A:** Bucket shops called him the Boy Plunger as a teenager (Reminiscences); TIME says Wall Street re-dubbed him the Boy Plunger at thirty after the 1907 panic.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1119. How did Livermore's independence show in his youth?

**A:** He ran away from the farm at fourteen with his mother's blessing (Wikipedia) and from the start kept his trading a one-man business (Reminiscences).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life, citing Business Insider (2015). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Independence, tips & self-reliance

### Q1120. How did Livermore think about saving while building a stake?

**A:** He always saved part of his winnings for his return to Wall Street (Reminiscences) and later told traders to withdraw half their profits as a reserve (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Money, spending & wealth

### Q1121. How did Livermore handle the distraction of constant market news?

**A:** He kept leisure separate from trading hours (Reminiscences) and admired a trader who stayed in the mountains with old quotations so he could think (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Character, temperament & habits of mind

### Q1122. What did Livermore say about the excitement of markets?

**A:** As a youth he let the craving for excitement beat his judgment (Reminiscences); later he called speculation "far too exciting" for most people (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q1123. How did Livermore value study across his life?

**A:** He found nothing irksome that made him trade more intelligently (Reminiscences), and after forty years he was still discovering new rules (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q1124. How long did Livermore's methods take to develop?

**A:** Five years to learn to make big money when right (Reminiscences), and more than thirty years of study behind his 1940 recording method (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q1125. How does Anaconda feature in Livermore's lessons?

**A:** He bought Anaconda on impulse and sold at a loss when it failed (Reminiscences); in 1940 he described selling Anaconda when it failed to follow through above 300 (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Mistakes, losses & learning from them

### Q1126. How did Livermore explain the public's losses?

**A:** Through ignorance, greed, fear and hope (Reminiscences), and through "investors" who let losing stocks ride — losses he said dwarf those of speculators (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q1127. What did Livermore say about people chasing easy money?

**A:** They pay to prove easy money cannot be found (Reminiscences), and speculation is no game for get-rich-quick adventurers (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q1128. How did Livermore think about position size relative to capital?

**A:** He traded within his means and kept an ample margin of safety (Reminiscences), and said never to trade unless you can do so with financial safety (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1129. How did Livermore advise handling anger, and how did he face public anger?

**A:** He said getting angry gets a man nowhere (Reminiscences); after 1929, facing public fury and death threats, he hired an armed bodyguard (Wikipedia).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career, citing Forbes (1999). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Hope, fear, greed & emotional control

### Q1130. How did Livermore control the flow of information around himself?

**A:** He listened silently until a proposal was complete before deciding (Reminiscences), and in the late 1920s he ran an office where only outgoing calls were allowed (TIME).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1131. Why can Reminiscences be used to study Livermore's psychology even though it is presented as fiction?

**A:** It is a roman à clef dedicated "To Jesse Lauriston Livermore," and Wikipedia identifies Livermore as the basis for its narrator — so it is read as his mediated autobiography.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Lead. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Study, self-knowledge & mental models

### Q1132. How did Livermore contrast speculators with investors?

**A:** Reminiscences says plainly that the speculator is not an investor; How to Trade in Stocks goes further, calling investors who let losing stocks ride "the big gamblers."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Crowd psychology & human nature

### Q1133. What did Livermore say about buying on declines in both books?

**A:** Reminiscences mocks the "semi-sucker" who loves buying on declines; How to Trade in Stocks says never buy a stock just because it has fallen from its high.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1134. How did hope distort judgment in both books?

**A:** Tips feed "hope bandaged by the unwillingness to do any thinking" (Reminiscences), and traders hope a losing stock will recover exactly when they should fear (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Hope, fear, greed & emotional control

### Q1135. What role did memory and records play in Livermore's thinking?

**A:** Reminiscences says experience and memory are essential to speculation; How to Trade in Stocks makes written records a substitute memory that also generates new ideas.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Study, self-knowledge & mental models

### Q1136. How did Livermore relate to the "game" itself?

**A:** Beating the market absorbed him from ten to three every day (Reminiscences), and TIME said he cared nothing for stocks themselves — only for their quotations.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1137. What success rate did Livermore expect from his methods?

**A:** He said no guide can be 100% right (How to Trade in Stocks); TIME reported he expected to be right about 60% of the time and to pyramid profits out of the difference.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Study, self-knowledge & mental models

### Q1138. How did Livermore's trust in his own reading grow over time?

**A:** In 1906 he gained real confidence in his own judgment (Reminiscences); by 1940 he described his records as "talking" to him (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Intuition, hunches & the subconscious

### Q1139. How did Livermore use gambling metaphors for life and markets?

**A:** He called life from cradle to grave a gamble (Reminiscences) and compared speculation to wanting to play every hand at cards or trying to beat "the races" (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Luck, fate, chance & the unexpected

### Q1140. How did Livermore balance work and pleasure according to different sources?

**A:** He said pleasure never interfered with business (Reminiscences), yet TIME recounts extravagances such as chartering a special train when he could not get a lower berth.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Character, temperament & habits of mind

### Q1141. How does the railroad-track image appear in both of Livermore's books?

**A:** In Reminiscences he says he would simply sidestep an oncoming train; in How to Trade in Stocks he quotes a "speculator of great genius" who stepped off the track for an express and got back on later — both teach stepping aside at danger signals without argument.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Discipline, rules & self-control

### Q1142. How do Reminiscences and Wyckoff's interviews agree on handling a stock that "does not act right"?

**A:** Both describe the same reflex: Reminiscences says to get out when the tape signals danger, and Wyckoff reports he closed any trade that did not act right regardless of its small profit or loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Discipline, rules & self-control

### Q1143. How do How to Trade in Stocks and Wyckoff's profile describe the value of distance from market noise?

**A:** Livermore admired a trader who stayed in the mountains to think (How to Trade in Stocks), and Wyckoff reported that Livermore considered silence and seclusion, away from the broker's office, essential to independent judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Independence, tips & self-reliance

### Q1144. How do Reminiscences and Wyckoff describe Livermore's attention to sleep and freshness?

**A:** Reminiscences says he was usually in bed by ten because he could not trade well short of sleep; Wyckoff describes him sleeping well, rising early and studying before breakfast with a rested mind.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Discipline, rules & self-control

### Q1145. How do Reminiscences and Wyckoff's interviews treat other traders' talk?

**A:** Reminiscences describes people craving to give and get tips; Wyckoff reports Livermore avoided the neighbour in the next chair who always wanted to share his hopes and fears.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979 ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Independence, tips & self-reliance

### Q1146. How do How to Trade in Stocks and Wyckoff's interviews agree on what success requires?

**A:** Both stress study and patience: the 1940 book says speculation is no game for the mentally lazy or the get-rich-quick, and Wyckoff quotes him naming knowledge and patience as the essentials.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience, timing & sitting tight

### Q1147. How do Reminiscences and Wyckoff's profile treat insiders' judgment?

**A:** Reminiscences warns that insiders' anonymous bullish statements mislead the public; Wyckoff reports Livermore's view that insiders are often poor judges of their own stocks because they stand too close.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979 ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Crowd psychology & human nature

### Q1148. How does Wyckoff's observation about the public's profits and losses echo Reminiscences?

**A:** Wyckoff reports the public takes small profits and big losses; Reminiscences explains why — hope makes people hold losers and fear makes them sell winners too soon.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Hope, fear, greed & emotional control

### Q1149. How do How to Trade in Stocks and Wyckoff describe self-study?

**A:** Livermore admitted in 1940 that he was subject to human weaknesses like impatience, and Wyckoff credited his success to deep study of the market and of himself.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Study, self-knowledge & mental models

### Q1150. How do How to Trade in Stocks and Wyckoff describe the value of public news?

**A:** Livermore wrote that the reasons for price moves usually become public too late to act on; Wyckoff quoted him that the real news is not in the headlines.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Study, self-knowledge & mental models

### Q1151. How does a 1925 rumour about Livermore's office echo his own 1940 account?

**A:** TIME reported in 1925 a rumour that he had removed all the tickers from his office; in How to Trade in Stocks he describes having the cotton ticker removed to stop himself from looking at a depressing market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W ; TIME, "Business: Nevermore?" (June 1, 1925). https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Discipline, rules & self-control

### Q1152. How does the 1925 rumour about commodities fit Livermore's stated preferences?

**A:** TIME reported he was said to be turning to grain and commodities as more of a statistically known quantity; in Reminiscences he said commodity trading, based on supply and demand facts, always appealed to him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Nevermore?" (June 1, 1925). https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Study, self-knowledge & mental models

### Q1153. How consistent was Livermore's view of tips across Reminiscences?

**A:** Very: early on he argued that trading on tips makes you dependent on the tipster (Ch. III); later he called tip-taking hope without thinking, driven by greed and vanity (Ch. XVI).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q1154. How did Livermore's patience in 1915 contrast with his youthful impatience?

**A:** As a youth the craving for excitement beat his judgment and he traded out of season (Ch. II); in 1915 he stayed away from his broker for six weeks to avoid temptation before buying Bethlehem (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q1155. How well did Livermore keep his lone-hand principle?

**A:** He kept his business to himself from the bucket shops on (Ch. I) and called the lone hand wisest and cheapest (Ch. XII) — then broke it by following Percy Thomas, at great cost.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q1156. What do the Percy Thomas and Dan Williamson episodes have in common?

**A:** In both, another person overrode his judgment — persuasion with Thomas (Ch. XII), gratitude with Williamson (Ch. XIII) — and both cost him dearly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q1157. How did Livermore's description of anger at the market develop?

**A:** Early he said getting sore at the market gets you nowhere (Ch. II); later he likened anger at the market to being mad at your lungs for having pneumonia (Ch. VIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q1158. How did the Sugar episode foreshadow the 1906 Union Pacific hunch?

**A:** Both involved acting on unexplained discomfort (Ch. I), and by 1906 he said he usually yielded to such feelings and regretted ignoring them (Ch. VI).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q1159. How do Chapters VI and XVII explain Livermore's "hunches" differently?

**A:** Chapter VI reports friends calling it the subconscious, creative mind at work; Chapter XVII insists hunches have little to do with success and that quick decisions rest on facts gathered over years.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q1160. How did Livermore's understanding of his own spending develop?

**A:** He admitted the more he made the more he spent (Ch. V), and later, knowing a man will spend anything he can lay hands on, he locked money into annuities and trusts (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q1161. How did Livermore regard money losses across the book?

**A:** A loss never bothered him after he took it (Ch. X); money losses never worried him, though lost opportunities and other troubles did (Ch. XIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Money, spending & wealth

### Q1162. How did Livermore's view of losses as teachers mature?

**A:** Losing everything teaches what not to do (Ch. IV); money lost is tuition for experience — though some lessons cost a disproportionate price (Ch. XIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Mistakes, losses & learning from them

### Q1163. How did Livermore's view of how trading is learned evolve?

**A:** Early he said the game itself taught him, harshly (Ch. III); later he said knowledge can be passed on but experience cannot (Ch. XVII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q1164. How did "sitting tight" play out in Livermore's 1915–1916 campaign?

**A:** He had said sitting tight made the big money (Ch. V); in 1915–16 he held through the bull market and changed sides only when the leaders stopped leading (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience, timing & sitting tight

### Q1165. How does the "plain sucker" of Chapter V connect with the boom psychology of Chapter XXI?

**A:** The plain sucker buys blindly because he hopes blindly (Ch. V); in booms, the top is never in sight when vision is clouded by hope (Ch. XXI).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q1166. How consistent was Livermore's view of insider information?

**A:** The Deacon White story shows a veteran judging insider talk by market action (Ch. VII), and Chapter XXIII warns that insiders' anonymous bullish statements mislead the public.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q1167. How did Livermore treat the "reasons" for price moves at the start and end of Reminiscences?

**A:** At the start, the reason can wait — act on the tape now (Ch. I); at the end, a rising stock needs no elaborate explanation, since continuous buying is reason enough (Ch. XXIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q1168. How did Livermore view fortunate accidents in Chapters XI and XIV?

**A:** Wall Street suspects profitable accidents and blames unprofitable ones on greed (Ch. XI); accidents tend to run along the line of least resistance, so a trader positioned with the trend gets help from "a kindly fate" (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q1169. How did Livermore's view of the unexpected develop?

**A:** Early he said the unusual makes life interesting and people different (Ch. III); later he ranked the unexpected high among speculative hazards, to be borne like a storm (Ch. XV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q1170. How did Livermore reconcile the unexpected with betting on probabilities?

**A:** He accepted that the unexpected happens (Ch. XV) but insisted a trader must still bet on probabilities, relying on experience to act instantly when surprises come (Ch. XVII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Luck, fate, chance & the unexpected

### Q1171. How did Livermore's 1907 triumph relate to his later warnings about the swelled head?

**A:** In 1907 he felt "permanently out of the gambler class" and "king for a day" (Ch. IX); soon after he lost his fortune and warned that the swelled head ruins brilliant men (Ch. XIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q1172. How did Livermore separate confidence from vanity?

**A:** He credited his Tropical Trading profit to faith in his judgment, not cleverness or vanity (Ch. XVIII), while calling the swelled head an expensive disease (Ch. XIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ego, vanity, pride & humility

### Q1173. How did Livermore's focus shift from the tape to general conditions?

**A:** He learned the big money lies in main movements (Ch. V), then stopped confining himself to daily fluctuations and studied general conditions (Ch. VIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q1174. How did Livermore describe his promotion in the "school of speculation"?

**A:** Thinking of basic conditions instead of individual stocks promoted him to a higher grade (Ch. VI), and he called studying general conditions his greatest discovery (Ch. IX).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q1175. What did Livermore repeatedly call his strongest allies?

**A:** Underlying conditions: in his 1906–07 bear campaign they were his "strongest and truest" allies (Ch. VIII), and against the Tropical Trading insiders "the strongest of all allies are conditions" (Ch. XVIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q1176. How did Livermore's trading frequency change from youth to 1915?

**A:** As a youth he was the "Wall Street fool" who thinks he must always trade (Ch. II); in 1915 he waited six weeks without trading for the right moment (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q1177. How did Livermore's self-belief carry him through ruin?

**A:** He always knew he would get another chance (Ch. III), and in his debt years he refused self-pity, reasoning that the market would sooner or later offer an opportunity (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Resilience, bankruptcy & comebacks

### Q1178. How did trusted people's advice cost Livermore in Chapters VI and XIII?

**A:** A friendly broker's suspicion made him abandon Union Pacific before a dividend surprise (Ch. VI), and Williamson's "inside" advice made him cover a correct short (Ch. XIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Independence, tips & self-reliance

### Q1179. What gave Livermore pleasure in trading, early and later?

**A:** As a boy, being right by using his head was "all the fun there is" (Ch. I); later, his pleasure was matching his brains against unseen traders (Ch. XII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Character, temperament & habits of mind

### Q1180. How consistent was Livermore's refusal to trade with price limits?

**A:** He never traded with limits because he was beating the market, not a price (Ch. III), and the Anaconda sale confirmed it: when you want to get out, get out (Ch. IX).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q1181. How do Livermore's comments on "buying on declines" and stocks that "look cheap" connect?

**A:** He mocked semi-suckers who measure bargains by the drop from the top (Ch. V) and said millions are lost buying what looks cheap or selling what looks dear (Ch. X).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q1182. Did hope damage Livermore himself, not just the public?

**A:** Yes. He described how hope makes traders hold losers (Ch. X) and then did exactly that, keeping losing cotton and averaging down under Percy Thomas's influence (Ch. XII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control

### Q1183. How does the public's appetite for tips connect to brokers' market letters?

**A:** People crave tips (Ch. XVI), and because the public always wants to be told, tip-giving and brokers' letters flourish (Ch. XXIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q1184. How consistent was Livermore's sense of fair dealing?

**A:** He fought crooked brokers but punished them lightly and insisted on payment of what he had won (Ch. IV), and later valued fair play and the pledged word even when betrayed (Ch. XV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Ethics, fairness & views on manipulation

### Q1185. How did obligations to friends affect Livermore's business decisions?

**A:** Gratitude to Williamson tied his hands (Ch. XIII), and friendship led him to help Jim Barnes sell Consolidated Stove despite reservations (Ch. XXII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Relationships, loyalty & personal life

### Q1186. How did Livermore use medical analogies?

**A:** A trader's training resembles a physician's and market behaviour is like a patient's pulse (Ch. XVII); a pool seeks a manipulator as it would seek a physician (Ch. XX).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q1187. How did Livermore's trading principles carry into manipulation?

**A:** He acted on observed behaviour as a trader (Ch. XVII) and never forgot to be a trader while manipulating — if a stock does not respond, quit (Ch. XX).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q1188. How did Livermore link wishful belief with boom behaviour?

**A:** People believe what pleases them (Ch. XIX), and in booms hope hides the top while the public's paper profits stay on paper (Ch. XXI).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Crowd psychology & human nature

### Q1189. How did Livermore distinguish real reasons from public stories in falling stocks?

**A:** A persistent decline means something is wrong (Ch. XXIII), but the reasons are known only to a few, who may even call the stock cheap (Ch. XXIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Study, self-knowledge & mental models

### Q1190. How do Chapters VII and X describe Livermore's "test" positions?

**A:** Begin with part of the line and add only if it shows a profit (Ch. VII); buy one-fifth, and if it shows no profit you have begun wrong (Ch. X).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Discipline, rules & self-control

### Q1191. How did Livermore recognize market tops in Chapters XIV and XVII?

**A:** By leaders failing to come back after reactions (Ch. XIV) and by a huge market with great power to absorb selling at the end of a move (Ch. XVII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Intuition, hunches & the subconscious

### Q1192. How did worry affect Livermore after the Williamson episode?

**A:** The vision of what might have been unsettled him (Ch. XIII), and he concluded he could accomplish nothing useful while worried — so he chose bankruptcy (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Hope, fear, greed & emotional control
