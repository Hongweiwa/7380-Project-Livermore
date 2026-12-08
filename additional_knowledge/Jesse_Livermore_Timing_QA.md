# Jesse Livermore — Timing Q&A Dataset

**1,019 individually cited question–answer pairs for a RAG knowledge base**
Prepared for: GenAI course project — Jesse Livermore trading chatbot (Timing label)
Compiled: December 2026

## 1. Scope

Timing only: when Livermore entered, added to, held and exited positions, and how he decided. Covers waiting for the right moment, confirmation and the line of least resistance, Pivotal Points and the time element, probing and scaling in, sitting tight through normal reactions, danger signals and exits, recognising tops, bottoms and trend changes, big swings versus minor fluctuations, general conditions and market leaders, the Livermore Market Key, the timing of news, and the timing of large orders. Psychology appears only where it explains a timing decision (impatience, fear of losing a profit, the urge to trade constantly). Documented trades — 1901, 1906, 1907, 1915–16, the 1924–25 grain campaigns and 1929 — are covered for their timing.

## 2. How to read an entry

Every entry has a **Q**, an **A**, a *Source* line (author, title, date, chapter or section, link) and a *Theme* tag. Entries are self-contained, so each one can be chunked and embedded on its own.

**Chunking for RAG.** Each Q&A is its own `###` block — split on `###` headings (e.g., a Markdown header splitter) so one entry becomes one chunk. Avoid fixed-size splitting, which can cut an entry in half and separate an answer from its source. A JSONL version with the same entries and metadata (id, theme, part, section, source, URLs) accompanies this file.

**Naming convention.** In entries citing *Reminiscences of a Stock Operator*, "Livermore" means the book's narrator, Larry Livingston — Edwin Lefèvre's thinly veiled portrait of Livermore (the book is dedicated "To Jesse Lauriston Livermore"). Read these as Livermore's views as reported through Lefèvre.

**Part 5 (applied scenarios).** These entries apply a cited rule to a hypothetical situation ("a stock just crossed a Pivotal Point on heavy activity — what would Livermore do?"). The answer states what the cited rule implies; it is an application, not a quotation, and the chatbot should present it that way.

## 3. Sources

| Short name | Full source | What it is | Access |
|---|---|---|---|
| *Reminiscences* | Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923) | Roman à clef based on Livermore's life up to the early 1920s | Public domain in the US — Project Gutenberg eBook #60979: https://www.gutenberg.org/ebooks/60979 |
| *How to Trade in Stocks* | Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), with a preface by Edward Jerome Dies | Livermore's only book, written in his own voice; sets out the Pivotal Point and the Market Key | Library record: https://openlibrary.org/works/OL5750694W |
| Wikipedia | "Jesse Livermore," English Wikipedia (accessed Dec. 2026) | Encyclopedia article | https://en.wikipedia.org/wiki/Jesse_Livermore |
| TIME 1940 | "Business: Boy Plunger," *TIME*, Dec. 9, 1940 | Contemporary profile published days after his death | https://time.com/archive/6764404/business-boy-plunger/ |
| Wyckoff | Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* — interview-based articles first published in *The Magazine of Wall Street* in the 1920s | Period profile of Livermore's habits and rules (paraphrased) | Goodreads record: https://www.goodreads.com/book/show/15895233 |
| TIME 1925 | "Business: Nevermore?," *TIME*, June 1, 1925 | Contemporary news item | https://content.time.com/time/magazine/article/0,9171,751361,00.html |

## 4. Verification notes — read before presenting

- **Built on the Psychology dataset.** Facts and chapter pinpoints were drawn from the companion *Jesse Livermore — Psychology Q&A Dataset* (1,192 entries), whose verification notes apply here: *Reminiscences* Ch. I–IV, part of Ch. V and the Williamson section of Ch. XIII, all of *How to Trade in Stocks*, the Wikipedia article and both TIME articles were checked word for word there; other *Reminiscences* chapter pinpoints were assigned from chapter-indexed quotations and published chapter summaries.
- **Not drawn from the companion dataset — spot-check before presenting:** (1) the mechanical detail of the Livermore Market Key in Part 2, Ch. VIII–IX, and the Part 5 and Part 6 entries that restate it — column names, ink and pencil conventions, the six-point and three-point thresholds, the twelve-point and six-point Key Price figures, the line-drawing rules and the steel pair used for the Key Price; (2) the Part 2, Ch. III points on following the leading stocks of the day, leadership changing over time, sister stocks moving together and watching a limited number of stocks; (3) the *Reminiscences* Ch. IX entries describing Livermore covering and buying at the height of the 1907 panic. These come from the compiler's knowledge of the books rather than from verified text. Confirm them against the sources before treating them as exact.
- **Quotations:** short quotations come only from the public-domain *Reminiscences*. Everything from *How to Trade in Stocks*, Wikipedia, TIME and Wyckoff is paraphrased.
- **Conflicting accounts are flagged, not resolved:** how long he waited before buying Bethlehem Steel in 1915 (two, three or six weeks); the 1929 outcome (about $100 million in profit vs. TIME's claim the crash "smashed him"); what triggered the 1906 Union Pacific short (a hunch vs. Thomas W. Lawson's direction).
- **Not investment advice.** The dataset describes Livermore's historical methods. If the chatbot is deployed, it should say so when users ask what they themselves should buy or sell.

## 5. Contents

| Part | Entries |
|---|---|
| Part 1 · *Reminiscences of a Stock Operator* (24 chapters) | 273 |
| Part 2 · *How to Trade in Stocks* (Preface + 9 chapters) | 233 |
| Part 3 · Timing in Livermore's career — biographical and period sources | 52 |
| Part 4 · Cross-source synthesis | 92 |
| Part 5 · Applied timing scenarios | 300 |
| Part 6 · Timing concepts & glossary | 69 |

### Theme index

| Theme | Entries |
|---|---|
| Patience & waiting for the right moment | 96 |
| Confirmation & entry signals | 85 |
| Pivotal Points & the time element | 40 |
| Probing, scaling in & pyramiding | 56 |
| Sitting tight & letting the move run | 87 |
| Danger signals, stops & exits | 114 |
| Tops, bottoms & trend reversals | 119 |
| Big swings vs. minor fluctuations | 45 |
| General conditions, cycles & market leaders | 74 |
| Premature timing & timing mistakes | 94 |
| Records & the Livermore Market Key | 89 |
| News, reasons & speed of action | 45 |
| Execution, liquidity & timing of large orders | 75 |


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter I

### Q1. How did the teenage Livermore learn to anticipate when a price move was coming?

**A:** By taking hundreds of mental observations of the quotation board, he noticed that prices showed recurring "habits" before they rose or fell. He treated past behaviour as precedents and tested each day's action against earlier days until he could anticipate moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q2. What role did precedent play in Livermore's earliest timing method?

**A:** Precedent was the method. He compared how a stock was acting today with how it had acted on earlier occasions just before an advance or decline, and expected similar behaviour to lead to a similar move.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q3. Why did the young Livermore record his predictions in a notebook?

**A:** To check his timing. He wrote down what he expected a stock to do and then verified whether it did, because what interested him most was whether he had observed accurately — whether he was right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q4. What did Livermore mean by "capitalizing experience" in relation to timing?

**A:** He remembered when and how past market events happened. Recalling the timing of earlier moves let him recognise the same conditions when they returned and act at the corresponding moment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q5. Why did Livermore say a trader should not wait to learn the reason for a price move?

**A:** Because the tape does not explain itself. The reason might surface days, weeks or months later, but the trader's business with the tape is now — the reason can wait, the action cannot.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q6. What is Livermore's principle that "the reason can wait"?

**A:** It means the timing of an action should come from the price behaviour itself. By the time the cause of a move becomes known, the best moment to act on it has usually passed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q7. What signal persuaded Livermore to make his first trade in Burlington?

**A:** His notebook showed Burlington acting as it usually did just before an advance. The trade was a test of whether his observed pattern really preceded a rise.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q8. What did Livermore's first trade prove about his timing observations?

**A:** The Burlington purchase made a profit of $3.12, confirming that the pattern he had recorded did precede advances. That convinced him to begin speculating on his own.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q9. How quickly did Livermore act when he sensed danger during the Sugar trade in the bucket shop?

**A:** Immediately. He gave up his seat at the ticker, stood at the counter with his tickets ready, and the moment the clerk turned away he slapped them down and ordered Sugar closed at the last price, 103.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q10. What did the timing of Livermore's Sugar exit save him from?

**A:** Just after he closed at 103, Sugar printed 108 — a manipulated run-up that wiped out the other short traders. Getting out a moment earlier than the others made the difference.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q11. What does the Sugar episode in Chapter I teach about acting on a feeling of danger?

**A:** That a timely exit does not need a full explanation. Livermore acted on his sense that something was wrong before the threat appeared on the tape, and the move that followed justified the speed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q12. Why did thin three-quarter-point margins make timing so unforgiving in bucket shops?

**A:** It took very little reaction to wipe out such a margin. A customer could be right about direction and still be closed out by a small move against him before the real move came.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q13. What first fascinated Livermore about price changes as a boy?

**A:** The changes themselves. He saw quotations as numbers that were always changing and was absorbed by when and how they moved, not by why.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q14. Why did Livermore value memory for figures in timing trades?

**A:** A strong memory for figures let him recall exactly how prices had behaved just before earlier rises or falls, so he could recognise the same behaviour as it happened.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q15. Why is "action now, reasons later" central to Livermore's timing?

**A:** Because by the time the cause of a move is understood, prices have already moved. He acted on what the tape showed and let the explanation come when it would.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q16. How did the notebook help Livermore improve his timing over time?

**A:** By recording hits and misses, he could see which observed patterns really preceded moves and which did not, refining his sense of when to act.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

## Part 1 · *Reminiscences of a Stock Operator* — Chapter II

### Q17. What did Livermore mean by "there is a time for all things, but I didn't know it"?

**A:** He meant his early losses came from trading when conditions did not justify it. He had not yet learned that some periods call for action and others for waiting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q18. Who is the "Wall Street fool" in Livermore's account of timing?

**A:** The trader who thinks he must be in the market all the time. Livermore said no one can have adequate reasons to trade every day, so constant trading guarantees many badly timed positions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q19. How did the craving for excitement damage Livermore's timing as a young trader?

**A:** With the board and ticker in front of him, he let the urge for action override his judgment and traded when there was no good reason to — the opposite of waiting for the right moment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q20. How did Livermore later contrast his youthful impatience with his behaviour in 1915?

**A:** In 1915, broke and needing to win, he waited two long weeks while a stock he was bullish on rose thirty points before he felt it was safe to buy. He had to be right, so he waited.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q21. Why did Livermore let a stock rise thirty points before buying it in 1915?

**A:** Because he could not afford to be wrong on that trade. He preferred paying a higher price after the stock proved itself to buying early on a forecast that might not work.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q22. How did Livermore time his Saturday trade at Teller's Hoboken bucket shop?

**A:** He expected traders to hammer the popular stocks after a weak bank statement, sold short shortly before noon, and covered just before the usual last-minute rally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q23. What predictable pattern did Livermore exploit in the Hoboken Saturday trade?

**A:** The tendency of a weak bank statement to bring selling, followed by a habitual late rally. He timed his entry to the selling and his exit to just before the rally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q24. How did Livermore use McDevitt to time a big play at the Hoboken shop?

**A:** McDevitt traded small lots until he was a familiar customer. When Livermore saw a break coming, he signalled McDevitt to plunge, earning $2,800 in a day.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q25. Why did Livermore praise the bucket shop's automatic margin wipeout as a stop-loss?

**A:** Because it closed a trade the moment the margin was exhausted. You could not lose more than you put up, and there was no risk of a late or badly executed exit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q26. How did Livermore disguise the timing of his real orders at Teller's shop?

**A:** He pretended to prefer horse racing and let the manager talk him into stocks, placing his real orders only at the moment he had planned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q27. Why did Livermore decide to take all of Teller's cash at once?

**A:** He judged Teller would not welsh while business was good, but if he did, the best move was to collect everything on hand immediately — so he did not wait.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q28. How did Livermore's youthful trading show the difference between activity and timing?

**A:** He traded constantly because the board was in front of him, not because conditions justified it. Activity substituted for timing, and he lost.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q29. Why did Livermore's 1915 wait show how much his timing had matured?

**A:** As a youth he could not resist trading; in 1915, under far more pressure, he deliberately let a stock rise before buying because he had learned that confirmation mattered more than price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

## Part 1 · *Reminiscences of a Stock Operator* — Chapter III

### Q30. What did Livermore learn about committing to a position before he was sure?

**A:** That he must not begin to advance until he was sure he would not have to retreat — and if he could not advance, he should not move at all.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q31. What is "the right side" of the market in Livermore's timing?

**A:** He said there are not two sides, bull and bear, but only one — the right side. Timing means being on the side the market is actually moving, not the side one prefers.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q32. What happened when Livermore turned bearish too early in 1901?

**A:** He knew the buying of "Any Old Thing" had to end, but every time he sold short he lost. Only by retreating quickly did he avoid bigger losses — he was right on direction and wrong on timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q33. How did Livermore time his Northern Pacific position in 1901?

**A:** He held a thousand shares against everyone's advice and took about a thirty-point profit near 110, building a balance of nearly $50,000 — the most he had accumulated until then.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q34. Why did Livermore lose money on May 9, 1901, even though he foresaw the panic?

**A:** The ticker lagged far behind the market, so his orders were filled at prices much worse than the tape showed. He said he was "dead right" and still lost every cent.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q35. What did the May 9, 1901 panic teach Livermore about timing in a fast market?

**A:** That reading the tape is useless when the tape is late. In a panic the printed price can be far from the real price, so orders timed off the ticker fill at unexpected levels.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q36. What impulsive timing decision cost Livermore in the 1901 panic?

**A:** Seeing his shorts filled at what looked like bargain levels, he instantly decided to cover and go long. Delayed fills meant he paid far more than he figured on both sides.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q37. Why did Livermore's bucket-shop timing fail in a real brokerage?

**A:** In a bucket shop his trade was filled at the printed price instantly. In a real brokerage his orders had to be executed in the market, so a method built on catching small, quick moves broke down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q38. How did Livermore's 1901 trading show the cost of short-term timing in a boom?

**A:** He made money when he bought and chipped it away when he sold short, so heavy activity produced little net profit. He was fighting the main trend with short-term timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q39. Why did partial success slow Livermore's learning about timing?

**A:** Because making money some of the time let him keep a defective method. If he had lost consistently he might have found the timing flaw sooner.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q40. Why did Livermore avoid trading with price limits from his early years?

**A:** He was trying to beat the market, not a particular price. A limit could leave him out of a trade he wanted, so he traded at the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q41. What did Livermore say about how long it takes to learn timing from mistakes?

**A:** He said it takes a man a long time to learn all the lessons of all his mistakes — the "don'ts" accumulate slowly through losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q42. Why did Livermore's bucket-shop method fail in a real brokerage, in timing terms?

**A:** It was built to catch small, quick moves filled instantly at the printed price. In a real market, execution delays and slippage ate those small gains.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q43. What does Livermore's 1901 experience show about being early in a boom?

**A:** That a boom can run far longer than a sound bear argument expects. Each early short was a loss until the trend actually turned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

## Part 1 · *Reminiscences of a Stock Operator* — Chapter IV

### Q44. What did Livermore mean by trading "out of season"?

**A:** Trading when his system gave no signal. When he could not play according to his method he went in anyway and gambled, hoping to win instead of knowing he ought to win on form.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q45. Why did Livermore say he lost his first $10,000?

**A:** Because he traded out of season all the time — he took positions when conditions did not justify them, so his timing was guesswork.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q46. How did Livermore separate his timing losses when he studied them in Chapter IV?

**A:** He divided losses he understood — out-of-season gambling and the lagging tape of May 9 — from those he did not, then looked for practice to test remedies.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q47. What did stepping away from the market teach Livermore about timing?

**A:** He had time to think calmly about his foolish plays and said one can see the whole better from a little distance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q48. How did Livermore trade with the five wire houses when he returned home?

**A:** He traded in a small way so the houses would not be frightened off, won week in and week out on balance, and did not expect to win every single time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q49. What did Livermore blame at first for his poor timing results in New York?

**A:** Poor execution by brokers. He later recognised that this missed the deeper problem — his method was designed for instant fills, not for real markets.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q50. What does Livermore's stop at a New Haven bucket shop on the drive to New York show about his timing at the time?

**A:** That he could not resist trading when an opportunity to play was in front of him, even without a planned campaign — the same urge he had to learn to control.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q51. How did Livermore judge how long it was safe to trade with a bucketing firm?

**A:** He reasoned that while things went the firm's way it probably would not welsh, so trading there was an acceptable risk for a time, not indefinitely.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

## Part 1 · *Reminiscences of a Stock Operator* — Chapter V

### Q52. What did Livermore say is all a man needs to know to time the market?

**A:** How to appraise conditions. He argued that even a world war cannot stop a bull market when conditions are bullish, or a bear market when conditions are bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q53. What timing mistake did Livermore make by following the "elder statesmen" in a bull market?

**A:** He curbed his impetuousness, took profits and waited to buy back on reactions that never came, then watched his stock climb ten points further while he held only a four-point profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q54. Why did waiting to "buy back on the reaction" fail Livermore in a bull market?

**A:** Because in a strong bull market the expected reaction may never come. He sold to re-enter lower, the stock kept rising, and he was left outside the move.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q55. What does Livermore mean by "you never grow poor taking profits... but neither do you grow rich"?

**A:** That taking small profits early keeps you safe but caps your gains. Where he should have made $20,000, his conservatism earned him $2,000.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q56. How does the semi-sucker time his purchases, according to Livermore?

**A:** He waits for declines and measures bargains by how far a stock has fallen from the top, believing that buying dips is the wise timing — which Livermore regarded as a costly habit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q57. How does the plain sucker's timing play out in a big bull market?

**A:** He buys blindly because he hopes blindly. He makes most of the money while the market rises, then a healthy reaction takes it all away at one fell swoop.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q58. What did old Partridge answer whenever someone asked him when to sell?

**A:** "You know, it's a bull market!" — meaning the timing question was settled by the kind of market they were in, not by small fluctuations.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q59. Why did Partridge refuse to sell his Climax Motors to buy back on a reaction?

**A:** Because it was a bull market, and selling would mean losing his position — and with it the certainty of a big profit. He had learned that the big swing makes the big money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q60. What did Partridge understand about timing that young Livermore did not?

**A:** That in a bull market the risk of being out of the market is greater than the risk of a reaction. Holding the position mattered more than catching every swing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q61. What is Livermore's famous statement about thinking versus sitting?

**A:** That it was never his thinking that made the big money for him — it was always his sitting. "My sitting tight!"

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q62. Why did Livermore say being right early is "no trick at all"?

**A:** Because early bulls and early bears are common. Their experience matched his: they made no real money from being right, because they could not sit tight until the move paid off.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q63. How rare did Livermore think it is to be both right and able to sit tight?

**A:** Uncommon. He found it one of the hardest things to learn, but said only after grasping it can a stock operator make big money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q64. Why do intelligent traders lose even when they read the market correctly?

**A:** Because they become impatient or doubtful when the market takes its time. The market does not beat them; they beat themselves by getting out before the move develops.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q65. What did Livermore say about trying to catch every fluctuation?

**A:** That disregarding the big swing to jump in and out was fatal to him. Nobody can catch all the fluctuations.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q66. Where did Livermore say the big money lies?

**A:** Not in individual fluctuations but in the main movements — not in reading the tape but in sizing up the entire market and its trend.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q67. What are "the most expensive eighths in the world"?

**A:** The first eighth and the last eighth of a move. Livermore said one of the most helpful things a trader can learn is to give up trying to catch them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q68. Why should a trader give up trying to buy the exact bottom and sell the exact top?

**A:** Because the first and last fractions of a move are the hardest and costliest to catch. Trying for them causes missed entries and late exits that cost far more than they save.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q69. What did Livermore discover when he studied his winning trades at Fullerton's?

**A:** That although he was often 100 per cent right on conditions and trend, he was not making as much money as his "rightness" entitled him to — because he did not stay in long enough.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q70. What was Livermore's "game" in a bull market?

**A:** To buy and hold until he believed the bull market was near its end, judging that from general conditions rather than from tips or special factors.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q71. How did Livermore say a trader should decide when a bull market is ending?

**A:** Wait until you see — or think you see — the turn of the market and the beginning of a reversal in general conditions, using your brains and your vision.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q72. How did Livermore feel during reactions once he had learned to sit tight?

**A:** He could wait without a twinge of impatience and see a setback without being shaken, knowing it was only temporary.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q73. How often did old Partridge trade, and why is that relevant to timing?

**A:** Rarely. He made little commission for the office because he held positions through the whole move instead of trading every fluctuation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q74. What was the difference between Livermore and Partridge in timing terms?

**A:** Young Livermore traded swings and took quick profits; Partridge held his whole position through the bull market. Livermore came to see that Partridge's approach caught the big money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q75. Why did Livermore say the big money is not in reading the tape?

**A:** Because tape reading catches fluctuations, while the money lies in the main movement. Sizing up the whole market and its trend mattered more than reading each tick.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q76. How does sitting tight depend on correct entry timing?

**A:** A trader who enters at the right time has a profit cushion and can hold through reactions; one who enters early is shaken out by them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q77. Why did Livermore call learning to sit tight "one of the hardest things to learn"?

**A:** Because it requires doing nothing while the market tests you with reactions and delays — going against the natural urge to act.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q78. Why does Livermore say the bull market's end must be judged from conditions rather than fluctuations?

**A:** Because reactions happen throughout a bull market. Only a change in general conditions, not a pullback, signals that the move is ending.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

## Part 1 · *Reminiscences of a Stock Operator* — Chapter VI

### Q79. What timing impulse did Livermore feel at Atlantic City in 1906?

**A:** While on vacation and out of the market, he developed a strong urge to sell Union Pacific short in the middle of a bull market, without a clear reason he could state.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q80. How did Livermore act on his 1906 Union Pacific feeling despite his friend's doubts?

**A:** He could not justify the sale logically but trusted his feeling and kept selling, even though his companion was bullish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q81. How did the San Francisco earthquake affect the timing of Livermore's Union Pacific short?

**A:** It came soon after he sold, and the resulting decline turned his short into a large profit — an event no one could have timed in advance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q82. What did Livermore say determines how the market responds to news?

**A:** The prevailing state of the market and of other people's minds. The public is never independently responsive to news, so the same news can mean different things at different times.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q83. How did a friendly broker's suspicion affect Livermore's Union Pacific timing in Chapter VI?

**A:** It made him abandon a position shortly before a dividend surprise — an early exit caused by someone else's doubt rather than by the market's action.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q84. What shift in Livermore's timing approach began after the 1906 episodes?

**A:** He moved from focusing on individual stocks and quick moves toward studying broad market conditions as the basis for when to trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q85. What "promotion" did Livermore describe in Chapter VI?

**A:** Thinking about basic conditions instead of individual stocks promoted him to a higher grade in the school of speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

## Part 1 · *Reminiscences of a Stock Operator* — Chapter VII

### Q86. How did Livermore build positions in a rising market?

**A:** He bought on a rising scale — never buying long stock on a scale down — adding only as the price confirmed his judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q87. What did Livermore say it took him years to realise about beginning a trade?

**A:** How much depends on beginning at exactly the right time. Learning it cost him some hundreds of thousands of dollars.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q88. How did Livermore test whether the time was ripe before committing his full line?

**A:** He started with part of his intended line and watched. If the first purchase did not show a profit, he did not add, taking it as a sign the time was not ripe.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q89. What did Livermore say about pyramiding?

**A:** That a man can pyramid and make big money he could not otherwise make, but pyramiding without judgment and confirmation is dangerous.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q90. Did Livermore try to buy at the bottom or sell at the top?

**A:** No. He stressed timing and confirmation over trying to catch the lowest price or the highest sale.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q91. How did Livermore use test orders when he was unsure of direction?

**A:** He placed an initial order and watched. If the market absorbed it easily or the price moved against him, he considered himself wrong for now and got out; if the price responded, he added.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q92. What did Livermore call the most comfortable way to buy stocks?

**A:** Buying on a rising market — paying more as the price confirms you, rather than trying to buy as cheaply as possible.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q93. How could the way his orders were filled tell Livermore his timing was right?

**A:** If he could build his line only by paying up as the stock rose and held through reactions, the manner of getting the shares itself confirmed he was right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q94. Why did Livermore distrust getting stock too easily or too cheaply?

**A:** Because easy fills at low prices suggested there was no strong demand. Having to pay up as he bought was evidence the move was real.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q95. What did Livermore say about the timing of selling a large position?

**A:** A big operator cannot sell at will. He must sell when he can, not when he wants to, and learn the time by watching and testing the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q96. What did Livermore advise after making the first purchase in a new position?

**A:** Don't make a second purchase unless the first shows a profit — wait and watch, using tape reading to judge the proper time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q97. How did the veteran Deacon White judge insider talk, in Livermore's account?

**A:** By the market's action rather than by the words. What a stock actually did mattered more than what insiders said about it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q98. Why did Livermore never average down on a long position?

**A:** Because buying more as the price falls means adding to a position the market is proving wrong. He only added on a rising scale, after confirmation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q99. Why did Livermore say buying on a rising market is the "most comfortable" way?

**A:** Because each purchase is made after the market has confirmed the previous one, so the trader is never adding to a losing position.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q100. Why is beginning at the right time so important in Livermore's method?

**A:** Because the first commitment determines everything after it. A well-timed start shows a profit at once and makes adding and holding easy; a badly timed one produces losses that shake confidence.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q101. How did Livermore learn when he could sell a large line?

**A:** By watching and testing the market — seeing how it absorbed offerings — rather than deciding the time in advance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

## Part 1 · *Reminiscences of a Stock Operator* — Chapter VIII

### Q102. What was Livermore's one steadfast prejudice?

**A:** A prejudice against being wrong. He tried to hold no speculative bias other than wanting to be right, so he could change sides when the timing changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q103. What changed when Livermore stopped relying only on the tape?

**A:** He stopped concentrating on daily fluctuations of specific stocks and began studying general conditions to judge whether he was in a bull or a bear market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q104. What did Livermore learn about selling too early at the start of a bear market?

**A:** That even when properly bearish, it is wise not to sell in bulk until there is no danger of "the engine back-firing." Early selling cost him money on rallies.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q105. What does "the engine back-firing" mean in Livermore's timing?

**A:** A sharp rally against an early short position. Until the bear market is well established, such rallies can force a premature bear out at a loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q106. How did Livermore react when Reading kept rising although conditions said "Down!"?

**A:** He treated it as an insult to his "true allies," general conditions, and concluded that the answer was to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q107. What timing signal did Livermore read in heavy advertising of new railroad securities?

**A:** A sign of money scarcity and financial strain — a harbinger of decline that strengthened his bearish timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q108. What happened when Livermore sold short too early in the 1906–1907 bear market?

**A:** He was too early several times, and the last attempt cleaned him out. His brokers advanced him more money, and he finally profited when the decline came.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q109. What sustains a big market swing, according to Livermore?

**A:** Basic conditions, not manipulation by pools or financiers. The swing runs as far, as fast and as long as the impelling forces determine.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q110. What does a big swing require to produce big money, in Livermore's view?

**A:** A big line — and to swing a big line, a big balance at the broker's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q111. What condition did Livermore attach to relying on general conditions as allies?

**A:** That he not get too impatient. Conditions were dependable, but only for a trader willing to give them time to work.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q112. What simple timing conclusion did Livermore draw from studying general conditions?

**A:** That the obvious thing to do was to be bullish in a bull market and bearish in a bear market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q113. How did Livermore treat his losses from selling too early?

**A:** He studied them, concluding that a correct opinion still needs correct timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q114. Did Livermore think his bear campaign depended on hunches or luck?

**A:** No. He said the inexorable logic of events was making money for him, not his tape-reading knack or hunches.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q115. Why did Livermore call general conditions "allies"?

**A:** Because when conditions supported his position, the market eventually moved his way regardless of short-term rallies — provided he was patient.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q116. What did Livermore conclude about timing after being cleaned out by early selling?

**A:** That a correct opinion still needs correct timing, and that early commitment in size can wipe out a trader before he is proved right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

## Part 1 · *Reminiscences of a Stock Operator* — Chapter IX

### Q117. What did Livermore feel on a fishing trip when he heard of a big market rally?

**A:** Though he had been enjoying his time away, he felt compelled to check the market — he said his pressing need was the sight of the quotation board.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q118. What did Livermore do when he found a brokerage office full of bullish talk during a rally?

**A:** His own reading said the bear market was not over, so he decided to sell into the rally despite the mood around him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q119. Why was Livermore drawn to Anaconda as it neared a key price?

**A:** He admitted that whatever moves fast always appeals to him, and Anaconda was approaching a round-number level that, in his experience, often led to fast moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q120. How did Livermore decide in advance when to abandon his Anaconda purchase?

**A:** He fixed a level beforehand: if the stock fell back to it, the rally was false. When it did, he sold everything at a loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q121. Why did Livermore sell his Anaconda at a loss when others doubted the decision?

**A:** Because the stock failed the test he had set in advance. His exit was decided by the stock's behaviour at that level, not by other people's opinions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q122. What did Livermore say is the way to make big money?

**A:** To be right at exactly the right time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q123. What timing rule did the Anaconda sale fix for Livermore about limits?

**A:** Never trade at limits when getting out. Had he limited his selling price he would never have got out; his rule was simple: when you want to get out, get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q124. What did Livermore call his "greatest discovery" about timing?

**A:** That beyond tape reading, timing and sticking to a position, a man must study general conditions and size them up so as to anticipate probabilities.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q125. Why do timid traders avoid buying stocks at new highs?

**A:** They don't like paying a record price. Livermore had history to guide him: stocks crossing 100, 200 or 300 for the first time tended to keep going.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q126. What did Livermore observe about stocks crossing 100, 200 or 300 for the first time?

**A:** That such crossings tended to be followed by further fast advances, so a first-time cross of a round number was a buying signal rather than a reason for caution.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q127. Did learning patience change Livermore's preference for speed?

**A:** Not entirely. He had learned patience and how to sit tight, but his personal preference was still for fast movements.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q128. What did the 1907 campaign represent for Livermore's timing?

**A:** His first deliberately planned trading campaign — proof that foresight and a clear-cut plan, not luck, could produce a fortune.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q129. What did Livermore call his "biggest winnings" from the 1907 campaign?

**A:** Not the money but the lesson: he had been right, had looked ahead and followed a clear-cut plan, and had learned what a man must do to make big money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q130. How did Livermore turn from bear to bull at the climax of the 1907 panic?

**A:** At the height of the money panic he covered his shorts and bought, profiting from the rebound instead of pressing his bear position — a reversal timed to the panic's peak.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q131. How did J. P. Morgan's request in 1907 relate to Livermore's timing?

**A:** Morgan asked him to stop selling during the panic. Livermore agreed and switched to the long side, which coincided with the panic's turning point.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q132. Why did Livermore buy stocks crossing round numbers for the first time?

**A:** Because his experience showed such crossings were usually followed by fast moves, so the new high was a signal of strength, not of danger.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q133. Why did the Anaconda false rally not shake Livermore's confidence in the method?

**A:** Because he had set the exit in advance and followed it. Taking the planned small loss was part of the method working, not a failure of it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q134. Why did Livermore call the 1907 campaign "planned"?

**A:** Because he had studied conditions, looked ahead and followed a clear-cut plan — timing the campaign from conditions rather than from tape impulses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

## Part 1 · *Reminiscences of a Stock Operator* — Chapter X

### Q135. What is the "line of least resistance"?

**A:** Livermore's idea that prices, like everything else, move along the line of least resistance — they do whatever comes easiest. The trader's job is to identify that direction from the tape and trade with it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q136. What did Livermore advise about anticipating moves in a narrow market?

**A:** Not to anticipate. A trader should wait until the market shows by its action which way the line of least resistance runs before committing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q137. Why is a narrow, directionless market a time to wait, in Livermore's view?

**A:** Because in such a market there is no line of least resistance yet. Guessing which way it will break is gambling; the breakout itself shows the direction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q138. How did Livermore limit the cost of being wrong at the start of a trade?

**A:** By beginning with a small position and increasing it only when the market confirmed his judgment, so early errors cost little.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q139. How does fear spoil a trader's exit timing?

**A:** When the market goes his way, he fears the next day will take away his profit and gets out too soon. Fear keeps him from making as much as he ought to.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q140. How does hope spoil a trader's exit timing?

**A:** When the market goes against him, he hopes each day will be the last of the decline and stays in too long, letting a small loss grow into a large one.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q141. What must a successful trader do with his natural instincts about timing exits?

**A:** Reverse them: instead of hoping he must fear, and instead of fearing he must hope — fear that a loss may grow larger, and hope that a profit may become a big profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q142. What does an experienced trader need to know above all, according to Chapter X?

**A:** Whether it is a bull or a bear market. If he knows that, he knows whether to buy or to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q143. How do traders on the wrong side help confirm a breakout?

**A:** There is always a crowd short because a stock "looked weak" or long because it "looked strong." When the market goes against them they must close out, which adds force to the move and further defines the line of least resistance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q144. Does price level decide when to buy or sell, in Livermore's view?

**A:** No. He said stocks are never too high to buy or too low to sell, and that price itself has nothing to do with establishing the line of least resistance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q145. What did Livermore notice about news released between sessions?

**A:** That if you trade along the line of least resistance, important news coming out overnight is usually in harmony with that line.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q146. Why did Livermore tell a friend to wait until wheat crossed $1.20 before buying?

**A:** Asked why not buy at $1.14, he replied that he did not yet know it was going up at all — confirmation first, commitment second.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q147. What does Livermore's $1.14 versus $1.20 wheat example teach about entry price?

**A:** That a higher entry price after confirmation is better than a lower one before it. The lower price only looks cheaper; the trader does not yet know the move has begun.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q148. What is Livermore's one-fifth rule for starting a position?

**A:** Buy one-fifth of the full line. If that shows no profit, do not add, because you have begun wrong — and there is no profit in being wrong at any time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q149. What trailing stop did Livermore describe one speculator using?

**A:** He placed a stop one point below the price of his last purchase and simply moved it up as the price kept rising.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q150. What has cost speculators "millions upon millions," according to Livermore?

**A:** Buying stocks because they looked cheap or selling them because they looked dear, instead of waiting for the tape to say the time is ripe.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q151. What did Livermore say a trader must guard against most of all when timing trades?

**A:** Himself — human nature. Trading along the line of least resistance sounds easy, but the trader's own impulses are the main danger.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q152. What did Livermore's wheat-crop example show about bullish news and timing?

**A:** Bulls exaggerate reports of local crop damage. When the full harvest arrives and the damage proves small, they find they have merely helped the bears.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q153. Could anyone beat the market as a whole at all times, according to Livermore?

**A:** No. A man may beat a stock or a group at a certain time, but no man living can beat the stock market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q154. How did Livermore distinguish a speculator's timing goal from an investor's?

**A:** The speculator's object is to profit from price movements, so he must time entries and exits; the investor seeks a steady return on capital.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q155. Why did Livermore consider the average man's way of trading fundamentally wrong?

**A:** Because he bets on hopes and tips instead of waiting for the market to confirm a well-founded judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q156. What happens when a stock breaks out of a range in the direction of the line of least resistance?

**A:** Livermore expected it to keep going that way, because the move shows which side has the stronger force and forces traders on the wrong side to close out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q157. How can a trader tell which way the line of least resistance runs?

**A:** By watching which way prices move most easily — breaking out of a range, moving further on less effort, and forcing traders on the wrong side to close out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q158. Why does the line of least resistance make a breakout self-reinforcing?

**A:** Traders who were short because a stock "looked weak" must cover when it rises, adding to the buying and pushing the price further along the line.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q159. Why does starting small protect a trader who is wrong about timing?

**A:** Because only a fraction of the intended line is at risk. If the first part shows no profit, the trader stops before the mistake becomes large.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q160. Why did Livermore say fear causes early exits but hope causes late ones?

**A:** Fear of losing a profit makes traders sell winners too soon; hope that a loss will recover makes them hold losers too long. Both are timing errors driven by emotion.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q161. Why is buying what "looks cheap" a timing error?

**A:** Because a falling stock can keep falling. Looking cheap says nothing about when the decline will end; only the tape can show that.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XI

### Q162. How did Livermore time his escape from the corn short during the Stratton corner?

**A:** Using rumours that powerful Armour interests opposed Stratton, he bought corn while selling oats, expecting traders to react to falling oats by selling corn to him. The tactic let him cover his whole short.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q163. Why did Livermore sell oats while covering corn in the Stratton episode?

**A:** To create selling in corn at the moment he needed to buy. Weakness in oats made other traders sell corn, giving him the supply he needed to cover without driving the price up on himself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q164. Why did Livermore want to clear his corn position before his fishing trip?

**A:** He wanted to leave without an open danger hanging over him, so he found a way to cover his short before departing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q165. What was Addison Cammack's timing warning, as Livermore recalled it?

**A:** "Don't sell stocks when the sap is running up the trees" — a caution against selling short into the public's springtime optimism.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q166. What does "the sap is running up the trees" mean for timing short sales?

**A:** That there are seasons when public buying is naturally strong. Selling short into that optimism is fighting the current, however sound the bearish argument.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q167. How was Livermore able to unload his July cotton at the top in 1908?

**A:** A New York World article claimed he had cornered cotton, setting off a buying rush that let him sell his whole line into strength. He called it a fortunate accident rather than a plan.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q168. What does the 1908 July cotton exit show about selling a large line?

**A:** That a big line can be sold only when there are enough buyers. A sudden rush of demand is the moment to unload, whatever its cause.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q169. How did Livermore say Wall Street treats profitable accidents?

**A:** With suspicion: a profitable accident is assumed to be a scheme, while an unprofitable one is blamed on greed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XII

### Q170. How did Percy Thomas affect the timing of Livermore's cotton trades?

**A:** Thomas's bullish arguments overrode Livermore's own bearish view, and he went heavily long cotton at the wrong time, against what his own reading told him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q171. What timing error did Livermore admit about his wheat and cotton positions in Chapter XII?

**A:** He sold his profitable wheat while keeping his losing cotton — cutting the winner short and letting the loser run, the reverse of correct exit timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q172. What did Livermore call one of the greatest speculative blunders?

**A:** Trying to average a losing game — adding to a position that is going against you.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q173. Why is trading to pay a specific bill bad for timing?

**A:** Because the trader needs an immediate profit and cannot afford to wait. He hopes and gambles instead of waiting for conditions, and so runs far greater risks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q174. What did Livermore say about trying to make the market pay your bills?

**A:** He called it one of the most prolific sources of loss in Wall Street, because the trader's deadline replaces the market's timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q175. What lasting timing lesson did the Percy Thomas episode teach?

**A:** That another person's conviction cannot tell you when to act. Livermore's own reading had been correct; following a magnetic personality put him on the wrong side.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XIII

### Q176. How did Livermore analyse the timing of his 1908 disaster?

**A:** He studied it in detail and had no difficulty seeing where he had been silly; he could spot the exact time and place of his error.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q177. Why did Livermore fear he could not time small trades after going broke in 1908?

**A:** Used to swinging lines of more than a hundred thousand shares, he feared his sense of proportion was gone and that he would not know when to take profits on small positions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q178. How quickly did Livermore recover his timing at Williamson & Brown?

**A:** Fearing he had lost the knack, he found he had not: in three weeks he turned the $25,000 Williamson advanced into a profit of $112,000.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q179. How did Williamson interfere with Livermore's Chesapeake & Atlantic short?

**A:** He covered Livermore's short without asking and went long, saying he knew something Livermore could not. Out of gratitude, Livermore gave in, and lost a well-timed position.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q180. How long did Livermore say the Williamson episode delayed his recovery?

**A:** Several years. He said five years is a long time for a man to be poor.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q181. How did Livermore size his short line when he was only moderately bearish at Williamson's?

**A:** He was bearish on the whole market but "not violently or insanely bearish," so he carried a moderate short line rather than a full one.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q182. How did Livermore wait out the years of lost opportunity after Williamson & Brown?

**A:** He said he was young enough to wait with patience for the "strayed millions" to come back, though five years of poverty was hard to relish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q183. Why did Livermore wait to hear the full offer from Dan Williamson before deciding?

**A:** He wanted all the facts first. Hearing the whole proposition let him decide at once, rather than react to part of it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XIV

### Q184. Why did Livermore stay away from his broker's office for six weeks in 1915?

**A:** He feared that, knowing he could buy five hundred shares, he might be tempted to trade at the wrong time or in the wrong stock. So he removed the temptation and simply read the tape.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q185. Why did Livermore wait for Bethlehem Steel to cross 100 before buying in 1915?

**A:** Though "morally certain" it would rise, he had to win on his very first play, so he waited for the confirmation of its crossing par.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q186. What does the 1915 Bethlehem Steel trade show about entry timing after a bankruptcy?

**A:** That when a trader cannot afford a loss, waiting for confirmation is worth more than a lower price. Livermore bought only when the stock proved its strength.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q187. What did Livermore say about the importance of starting right?

**A:** That there is a great deal in starting right. After the Bethlehem deal he did so well you would not have believed it was the same man trading.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q188. What did Livermore mean by not "marrying" one side of the market?

**A:** That a trader should switch from bull to bear when conditions change. No side deserves loyalty once the market turns.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q189. What did Livermore learn about covering very large short positions?

**A:** That even in a bear market a man cannot always cover a huge line — such as 120,000 shares — without putting the price up on himself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q190. How did Livermore adjust as the 1915–1916 bull market weakened?

**A:** He shorted stocks that had stopped advancing while keeping longs in stronger ones, and turned entirely bearish once the market turned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q191. What did Livermore advise about selling at the top?

**A:** Never try to sell at the top — it isn't wise. Sell after a reaction if there is no rally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q192. What is Livermore's rule for selling after a top?

**A:** Wait for a reaction from the high, and if the stock fails to rally back, sell. The failure to rally confirms the top better than any guess.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q193. When did Livermore say it is wise to cover shorts in a bear market?

**A:** Whenever complete demoralization suddenly develops.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q194. How did Livermore say bull markets end?

**A:** Not in one grand blaze of glory nor with a sudden reversal. A market often ceases to be a bull market long before prices generally begin to break.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q195. What warning sign told Livermore the 1916 bull market was over?

**A:** One after another, the market's leaders reacted several points from their tops and, for the first time in many months, did not come back.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q196. What did Livermore say the tape owes a trader when it is time to get out?

**A:** Only a signal. The experienced trader must not expect the tape to become a lecturer; he should listen for it to say "Get out!" rather than wait for a legal brief.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q197. How did Livermore respond when unexpected news broke the market in his favour?

**A:** He covered his shorts at once. A big break gives a big market in which to turn paper profits into real money, and he used the opportunity "a kindly fate" offered.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q198. Why is a sudden big break a good time to cover a large short line?

**A:** Because the break brings heavy selling, which means there are sellers to buy from. A large line can be covered then without pushing the price up.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q199. How did Livermore build his short line while the 1916 market was turning?

**A:** Gradually over about a month to sixty thousand shares — not a heavy line, he said, because the market was not yet definitely bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q200. Why didn't Livermore turn fully bearish as soon as he saw the 1916 bull market ending?

**A:** He saw no sense in being "more royalist than the king," especially too soon. The tape showed only patrols of the bear army, so it was time to get ready, not to plunge.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q201. What did Livermore mean by seeing "patrols of the bear army"?

**A:** Early, scattered signs of a turn — leaders failing to recover — that justified preparing for a bear market but not yet committing fully to it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q202. How did Livermore say lucky accidents tend to run?

**A:** Along the line of least resistance. In thirty years he found that unexpected events usually helped a trader positioned with the trend.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q203. Why did Livermore lose on cotton when the German peace note surprised the market?

**A:** In stocks and wheat he was positioned with the line of least resistance, so the surprise helped. In cotton he had bet on an outside event — President Wilson's peace efforts — and that bet failed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q204. How did Livermore watch for the end of the 1915–1916 bull market?

**A:** With eyes open but without fixating. He did not try to guess which quarter the warning would come from, so he did not stare at one spot.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q205. Did past profits from one side of the market earn Livermore's loyalty?

**A:** No. A bull or bear market having been generous to him was no reason to stay on that side once he received the warning to get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q206. How did Livermore trade the transition from bull to bear in 1916 stock by stock?

**A:** He shorted the former leaders that had stopped advancing and bought the new leaders. When those also stalled, he sold them and shorted them too.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q207. Why did Livermore keep trading big in 1916 rather than paying creditors immediately?

**A:** He wanted to repay everyone in full at once, not in driblets, so he kept trading as big as possible while the market was favourable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q208. Why did Livermore say adequate capital matters for timing?

**A:** Without enough margin he could not take the dispassionate attitude that comes from being able to afford a few small losses while testing the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q209. Did Livermore wait for "time and Providence" to fix his situation after 1914?

**A:** No. He studied his problem instead — but once he had a plan, he waited patiently for the right moment to begin.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q210. Why did Livermore prefer selling after a failed rally to selling at the high?

**A:** Because the failure to rally is evidence; the high is only a guess. Waiting for the failed rally sacrifices a few points to gain certainty.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q211. Why did Livermore build his 1916 short line gradually?

**A:** Because the turn was not yet confirmed. Building over a month let him increase the line as evidence accumulated rather than committing fully on early signs.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q212. How did Livermore treat each stock during the 1916 transition?

**A:** Individually. He shorted stocks that had stopped advancing and kept or bought stocks still leading, switching each as it changed character.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q213. How did Livermore keep his mind ready for the end of the bull market without guessing it?

**A:** He watched broadly for the warning without fixing on a particular stock or date, so he would recognise it whenever it appeared.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XV

### Q214. What did Livermore do after nine months of losses on coffee?

**A:** Sure his views were sound and that he had only been wrong on timing, he sold out at a big loss and soon bought three times as much in longer-dated contracts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q215. Why did Livermore switch to longer-dated coffee contracts?

**A:** Because he believed his view was right but premature. Later delivery months gave the expected move more time to arrive.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q216. How did Livermore treat losses caused by events no one could foresee?

**A:** He thought of them no more vindictively than of an inconveniently timed storm. What happened because he lacked second sight, he could bear undisturbed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q217. What did Livermore say about bear raids and the timing of declines?

**A:** That no manipulation can put stocks down and keep them down. Prices fall and stay down because of real conditions, so declines are timed by conditions, not by a bear's selling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q218. How did Livermore view risk and the unexpected in timing?

**A:** He said life itself is a gamble from cradle to grave, and that some unexpected events will always upset even well-timed plans.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XVI

### Q219. What was "Old Baron Rothschild's recipe" that Livermore endorsed?

**A:** Rothschild reportedly said making money was easy because he never bought at the bottom and always sold too soon. Livermore said this applied with even greater force to speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q220. How does the Rothschild recipe fit Livermore's view of tops and bottoms?

**A:** Both reject chasing extremes. Giving up the bottom on entry and the top on exit leaves the safe middle of the move.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q221. How did a tip in Borneo Tin show the cost of timing trades on others' word?

**A:** Mrs. Livingston bought on a promoter's assurance while Livermore, being bearish, was selling the same stock — a tip put her in at the wrong time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XVII

### Q222. Why did Livermore buy 20,000 shares of U.S. Steel on the first day of a bull move?

**A:** Because the stock "did act right." Its behaviour confirmed his judgment, whereas Utah Copper, which acted poorly, made him cautious.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q223. Why did Livermore treat U.S. Steel and Utah Copper differently on the same day?

**A:** Steel's action confirmed the move, so he bought heavily; Copper did not act right, so he held back. The timing came from each stock's behaviour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q224. How did Livermore use group behaviour to time a short sale?

**A:** Stocks in a group tend to move together. When Chester Motors lagged its group in a bull market, he took the delay as a warning and sold it short.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q225. What tape behaviour convinced Livermore a stock was strong?

**A:** When heavy selling produced only a brief reaction, followed almost instantly by a rally to a new high for the move, he read it as genuine underlying demand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q226. What medical analogy did Livermore use for reading timing signals?

**A:** He compared market behaviour to a patient's temperature and pulse — signs an experienced eye can read to judge condition and timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q227. Did Livermore look for the end of a bull market on a fixed date?

**A:** No. Timing the end on a date was beyond his power; he was always on the watch for the tip-off, which had become a business habit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q228. How did Livermore decide to sell out near the top in Chapter XVII?

**A:** He suspected the high prices made him think of his large paper profit, and his subconscious worked on it overnight. Next morning he saw a huge market able to absorb his selling and sold.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q229. When did Livermore say the opportunity to make profits real usually comes?

**A:** At the end of the move. He insisted that recognising it was neither tape reading nor a hunch, but experience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q230. Why is the end of a big move often the best time to sell a large line?

**A:** Because that is when the market is broad and eager, with enough buyers to absorb heavy selling. Earlier, the same selling would have driven prices down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q231. Why do experienced traders seem to time moves by instinct?

**A:** Like a seasoned physician, they diagnose from years of observation and act instantly. Livermore said it isn't automatism — it is experience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q232. What railroad image did Livermore use for getting out of danger?

**A:** If he saw a train coming at sixty miles an hour he would not keep walking on the ties — he would sidestep, without patting himself on the back for being wise.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q233. Why did Livermore compare timing to medical diagnosis?

**A:** Because both rely on recognising symptoms from long experience. A trained eye reads a market's behaviour the way a physician reads pulse and temperature.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q234. Why did Livermore insist that recognising the end of a move is experience, not a hunch?

**A:** Because what looks like instinct is the trained recognition of patterns seen many times before.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XVIII

### Q235. What did Livermore say about history in Wall Street in Chapter XVIII?

**A:** That history repeats itself all the time in Wall Street — which is why past timing patterns can guide present decisions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q236. How did Livermore behave when insiders tried to squeeze his Tropical Trading short?

**A:** He stood pat throughout, because he knew his position was sound, rather than covering at the moment the insiders wanted.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q237. How did Livermore counter the Tropical Trading insiders' rally?

**A:** He sold short a related company's stock, expecting the pressure to weigh on Tropical Trading, and the stock declined after the insiders' rally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q238. Did Livermore stay bearish on Tropical Trading after his short profit?

**A:** No. When he saw a shift in buying behaviour, he went long and profited as the stock rose — switching sides when the evidence changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q239. What told Livermore whether his position was correctly timed?

**A:** Not the market's course at any moment, but the character of the advance or decline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q240. What did Livermore call the strongest ally against the Tropical Trading insiders?

**A:** Conditions — "the strongest of all allies are conditions" — which would eventually override the insiders' efforts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XIX

### Q241. What drove old-time operators into badly timed ventures, according to Livermore?

**A:** Vanity and the desire for recognition, which pushed even experienced men into risky schemes such as corners.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q242. What did historic corners by Vanderbilt and Gould illustrate about timing an exit?

**A:** How rarely corners succeed: even legendary operators found it hard to get out of a cornered position at a profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XX

### Q243. How did Livermore define manipulation in Chapter XX?

**A:** As skilled market activity aimed at selling stock effectively — creating activity and public interest so a large block can be distributed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q244. What is the difference between "selling" and "distributing" stock?

**A:** Distributing means placing stock widely with buyers over time without collapsing the price — a matter of timing sales to demand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q245. What did Livermore call the greatest publicity agent in the world?

**A:** The ticker. He described manipulation as the art of advertising through the medium of the tape.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q246. How did Keene support stocks during his manipulations?

**A:** He bought on downturns to steady prices and prevent panic selling, balancing buying and selling to keep a favourable market climate.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q247. Which timing qualities did Livermore admire in James R. Keene?

**A:** He did not argue with the tape, was fearless but never reckless, and could turn around in a twinkling if he found he was wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q248. What is the trading public always looking for during a decline?

**A:** A rally. That expectation, together with short covering, is why a skilled operator can sell large amounts on the way down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q249. What did Livermore never forget while manipulating a stock?

**A:** To be a stock trader. He followed the line of least resistance either way, and his timing problems as a manipulator were the same as an operator's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q250. Why did Livermore show buying support for a stock on the way down?

**A:** To make plain there was demand on declines, which checks reckless short selling by professionals and panic liquidation by frightened holders.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q251. What proverb did Livermore apply to manipulators who miss the top?

**A:** When they fail to unload at the top, old-timers say you can lead a horse to water but cannot make him drink.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q252. Why did Livermore say a manipulator's timing problems are the same as a trader's?

**A:** Because both must follow the line of least resistance and sell only when the market can absorb the stock.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXI

### Q253. What did Livermore treat as a sufficient signal to sell during a manipulation?

**A:** When a stock fails to respond adequately to buying — he said you need no better tip to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q254. How did Livermore build interest in Imperial Steel without wild price swings?

**A:** He bought on dips and sold on rises, absorbing offerings and letting rising activity draw the public in gradually.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q255. Why do promoters and the public miss the end of booms?

**A:** Being human, they are unwilling to see the end. "The top is never in sight when the vision is vitiated by hope."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q256. How does the average man's idea of a stock's top keep shifting?

**A:** He thinks 30 must be the top, then 50, then 75. Thinking of prices rather than values, he finally stops believing there must be a limit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q257. How do outsiders who avoid buying at the top still lose in a boom?

**A:** They make up for their caution by not taking profits, so their boom gains stay on paper and disappear in the decline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXII

### Q258. What did Livermore say the absence of inside support usually signals?

**A:** It is generally taken as a pretty good bear tip.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q259. Why did Livermore sell a large holding on the way down rather than first pushing the price up?

**A:** On the way down he could reach buyers who always argue a stock is cheap when it sells fifteen or twenty points below a recent top — people anchored to the old high.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q260. What did Livermore know about the market when he agreed to sell Consolidated Stove?

**A:** That it was a waterlogged stock to be sold in a bull market about to breathe its last — the timing had to beat the end of the boom.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q261. How did Livermore stabilise Consolidated Stove before selling?

**A:** He got the other large holders to act together in a syndicate, reducing the danger of sudden selling before his own distribution.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXIII

### Q262. Why did Livermore say an unjustified decline cannot last?

**A:** If a decline were unjustified, the stock would soon sell below its real value and attract buying that would check the fall. A persistent decline therefore signals a real problem.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q263. What should a holder conclude from a persistent decline, according to Livermore?

**A:** That something is wrong with the stock, even if no one has said what. Blaming "bear raids" leads people to hold losers instead of heeding the decline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q264. When can a bear make big money selling a stock, according to Livermore?

**A:** Only when the stock is too high — the decline must be justified by conditions for the short to pay.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q265. Had Livermore seen a bear raid cause a big, lasting decline?

**A:** He said he did not recall a single instance. Lasting declines come from real conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q266. Why did Livermore distrust anonymous bullish statements when timing trades?

**A:** He believed most bullish articles quoting unnamed insiders gave misleading impressions, so acting on them put the public in at the wrong time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXIV

### Q267. How far ahead of actual conditions did Livermore say the market moves?

**A:** From six to nine months ahead, so traders should not dwell too much on present conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q268. What does "the market is six to nine months ahead of conditions" mean for timing?

**A:** That prices turn before business does. By the time conditions look bad or good to everyone, the market has usually already moved.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q269. How did Livermore recognise that a stock's trend had turned down?

**A:** When, after a long steady rise, it gradually begins to fall with only occasional small rallies, the line of least resistance has changed from upward to downward.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q270. Does a rising stock need an explanation before you act, according to Chapter XXIV?

**A:** No. Continuous buying is reason enough; the explanation may come later or never.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q271. Who knows the real reasons behind a falling stock, according to Livermore?

**A:** Only a few — and those few may even call the stock cheap while they sell. The public learns the reasons too late to act.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q272. Why does "the public always want to be told," and how does it hurt timing?

**A:** Because people wait for someone to explain or recommend. By the time they are told, the move is well under way or over.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q273. Why is a gradual decline with small rallies a stronger warning than one sharp drop?

**A:** Because it shows a persistent change in the balance of buying and selling — the line of least resistance has turned, not just a reaction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

## Part 2 · *How to Trade in Stocks* (1940) — Preface by Edward Jerome Dies

### Q274. How did Edward Jerome Dies describe the patience behind Livermore's market moves?

**A:** He wrote that blind chance never entered into them; each move was backed by talent, endless research and a stubborn, Griselda-like patience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q275. What did Dies call Livermore's "science"?

**A:** Correctly anticipating price movements — timing, in other words. His world was the movement of prices.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q276. How long did Livermore study conditions to time the market, according to Dies?

**A:** For forty years he studied world and domestic economic conditions with almost fanatical intensity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q277. How did Dies reconcile Livermore's reputation as a plunger with careful timing?

**A:** He agreed Livermore had been a plunger whose operations made Wall Street blink, but insisted every move was grounded in study rather than chance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q278. What did Dies say Livermore was revealing by publishing his rules?

**A:** The method behind his timing — something top speculators usually guarded like state secrets. Dies saw it as characteristic frankness.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q279. What thought experiment did Dies use to show confidence in Livermore's timing ability?

**A:** He said Livermore could be stripped of every dollar, given a small brokerage credit and a ticker, and within a few active months emerge with a new fortune.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

## Part 2 · *How to Trade in Stocks* (1940) — Ch. I, "The Challenge of Speculation"

### Q280. What racing adage did Livermore apply to the timing of trades?

**A:** "You can beat a horse race, but you can't beat the races." Money can be made at certain times, but not consistently by trading every day or week.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q281. What did Livermore say about trying to trade every day or every week?

**A:** Only the foolhardy try it. Consistent profits from constant trading are simply not in the cards.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q282. Why should a trader not trust his own reading of news until the market confirms it?

**A:** Because the market's reaction may be weaker than expected. After a long trend, news may be ignored if the market is overbought or oversold.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q283. How can the same news produce no move after a long trend?

**A:** If the market is already overbought or oversold, it may ignore news that would normally move it. The position of the market decides the reaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q284. What did Livermore say about markets versus opinions?

**A:** Markets are never wrong, but opinions often are. An opinion is worthless unless the market acts in accordance with it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q285. How does acting on an opinion too soon wear a trader down?

**A:** The stock moves against him, he tires and gets out; he re-enters, is hit again and doubts himself. By the time the real move comes he has lost courage and is out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q286. What did Livermore advise after forming a definite opinion on a stock?

**A:** Not to be too anxious to get in. Wait and watch the stock's action until the market itself confirms the opinion.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q287. How should a trader feel about missing a lower entry price while waiting for confirmation?

**A:** Not aggravated. Had he bought earlier he might have grown tired of waiting and been out, disgruntled, when the real move began.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q288. Where has the real money in speculation come from, according to Livermore?

**A:** From commitments that show a profit right from the start, made at the psychological time when the force behind a move is strong enough to carry it through.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q289. What is the "psychological time" in Livermore's 1940 book?

**A:** The moment when the force behind a move is strong enough to carry it through, so a commitment made then shows a profit right away.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q290. Did Livermore claim he never lost patience?

**A:** No. Despite his experience he admitted he was human and sometimes let impatience outmanoeuvre good judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q291. What card-game weakness did Livermore compare to badly timed trading?

**A:** The urge to play every hand or have an interest in every jackpot. He called it the speculator's greatest enemy if not guarded against.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q292. What mistake do traders make when a new purchase shows a small loss?

**A:** They dismiss it as a temporary reaction and hope for recovery — exactly when they should fear the loss growing and protect themselves by selling.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q293. When should a trader fear and when should he hope, according to Livermore?

**A:** Fear when a position shows a loss, because it may grow; hope when it shows a profit, because it may become a big one. Traders tend to do the opposite.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q294. Why did Livermore insist on rules for making the first commitment?

**A:** Because successful speculation is anything but a guess. To succeed consistently a trader needs rules telling him when to make his first commitment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q295. What did Livermore do when a stock did not act as his guide anticipated?

**A:** He concluded the time was not ripe, closed out, and stood ready to re-enter later when the stock gave the signal again.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q296. Did Livermore claim his timing guides were infallible?

**A:** No. He said no guide can be 100% right — which is why he closed out quickly when a stock failed to act as expected.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q297. When did Livermore say his records became truly useful?

**A:** Only when he began taking the time element into account, which let him anticipate coming movements of importance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q298. What is the "time element" in Livermore's method?

**A:** The role of time in price movements: how long moves and reactions take, and when a move is likely to begin or end. He combined it with price in his records.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q299. What was Livermore's view of charts for timing?

**A:** Charts never appealed to him and seemed too confusing. He preferred keeping his own price records, though he allowed that chartists might be right.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q300. Why did Livermore tell traders to write their own price records?

**A:** Because doing it yourself generates timing ideas no one else could give you — your own discoveries.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q301. What rule did Livermore give about speculations turning into investments?

**A:** Never let a speculative position turn into an investment because it has gone wrong. Holding on past the exit point is how investors take tremendous losses.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q302. Whom did Livermore call "the big gamblers," and why?

**A:** Investors who let their holdings ride. They make a bet and stay with it whatever happens, whereas an intelligent speculator heeds danger signals and gets out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q303. When did Livermore buy in an upward trend, according to his 1940 method?

**A:** As soon as a stock made a new high on its movement after a normal reaction — following the trend rather than buying on reactions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q304. Did Livermore buy on reactions or sell short on rallies?

**A:** No. He followed the trend his records signalled, buying on new highs after reactions and selling on new lows after rallies.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q305. Why did Livermore prefer to buy a new high after a reaction instead of the reaction itself?

**A:** Because the new high showed the trend had resumed. Buying the reaction meant guessing it would end; buying the new high meant acting on proof.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q306. How did Livermore define speculation in 1940?

**A:** As nothing more than anticipating coming movements — which requires a definite basis for the anticipation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q307. What must a trader ignore when the market reaches an extreme?

**A:** His personal opinion. He must attend strictly to the market's own action and to how similar past situations unfolded.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q308. Did Livermore credit his own buying for the big moves he caught?

**A:** No. The moves carried through because the force behind the stock was so strong it simply had to go.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q309. What does a profit prove while a trade is acting right?

**A:** That you are right — otherwise you would have no profit. So there is no reason to hurry to take it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q310. Why should a trader not rush to take a profit on a position acting right?

**A:** Because the profit itself is evidence he is on the right side. Rushing out abandons a correct position early.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q311. What two qualities let a person devise a reliable timing guide, according to Livermore?

**A:** The instinct of a speculator and patience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q312. Can anyone tell how far a falling stock will fall or how high a rising one will go?

**A:** No. Livermore said nobody can tell how far a falling stock will go, nor guess the top of a stock in a broad advance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q313. What anchor did Livermore tell traders to drop when a stock has declined?

**A:** Its past high. Forget the old high and judge the stock afresh by its current timing and price action.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q314. Why is a stock's old high a poor guide to when to buy it?

**A:** Because conditions that produced the old high may have changed. A stock far below its high is not cheap if its trend is down.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q315. What did Livermore say happens to "gilt-edged" holdings over time?

**A:** Great investments can tumble and take conservative investors' fortunes with them. Holding without watching is itself a timing decision — often a bad one.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q316. Why does acting before confirmation make it harder to catch the real move later?

**A:** Because each failed early entry costs money and confidence. By the time the move starts, the trader has been worn down and is out of the market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q317. Why does a commitment that shows a profit "from the start" matter so much to Livermore?

**A:** Because it proves the timing was right and removes the need to hope. The trader can hold with confidence instead of worrying about a loss.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q318. Why did Livermore say no one can beat "the races"?

**A:** Because no one can win consistently by betting on every race — or every market day. Profits come at certain times, and the skill is in choosing them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q319. Why did Livermore treat a failed signal as "the time not ripe" rather than as a wrong idea?

**A:** Because the view might still be right while the timing was early. Closing out kept the loss small and left him free to re-enter when the market confirmed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q320. Why did Livermore stress the time element over price alone?

**A:** Because price alone shows where a stock is, not whether a move is beginning or ending. Adding time let him anticipate important movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q321. Why is personal opinion dangerous at market extremes?

**A:** Because extremes are when emotion is strongest. Livermore said to rely on the market's action and on how past situations unfolded instead.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

## Part 2 · *How to Trade in Stocks* (1940) — Ch. II, "When Does a Stock Act Right?"

### Q322. What did Livermore say to fear and not to fear in a stock's movement?

**A:** Never be afraid of a normal reaction, but be very fearful of abnormal movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q323. How should a trader treat a normal reaction in a stock that is acting right?

**A:** As part of the move. Normal reactions are expected in a trend and are no reason to sell.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q324. What is the difference between a normal reaction and a danger signal?

**A:** A normal reaction is the routine pullback a trending stock makes. A danger signal is abnormal behaviour the stock has not shown before, such as an unusually large one-day drop.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q325. What example of a danger signal did Livermore give for a rising stock?

**A:** An abnormal reaction — for example, a drop of six or more points in a single day from that day's extreme, something the stock had not done before.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q326. Why does an unusually large one-day drop matter more than its size alone suggests?

**A:** Because it breaks the stock's established behaviour. Livermore treated a move the stock had never made before as a warning that the trend may be ending.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q327. What did Livermore warn about patience after a good profit?

**A:** You must be patient, but not let patience create a frame of mind that ignores danger signals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q328. What should a trader do when a danger signal appears?

**A:** Having had the patience to stay with the stock during its normal progress, have the courage and good sense to honour the signal and step aside.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q329. Did Livermore claim his danger signals were always right?

**A:** No. No rules about stock fluctuations are 100% right, but consistent attention to them profits a trader immensely over time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q330. What is the "express train" story in Livermore's book?

**A:** A speculator of great genius told him that on seeing a danger signal he did not argue — he got out, as he would step off a railroad track for an oncoming express, and got back on after it passed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q331. What does the express-train story say about re-entering after an exit?

**A:** That stepping aside is temporary. If the danger passes and the trend resumes, a trader can get back in.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q332. What keeps most speculators from closing a losing position in time?

**A:** Something inside them stops them from mustering the courage. They hesitate, and during the hesitation the market moves many points against them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q333. What happens when traders promise themselves to "get out on the next rally"?

**A:** When the rally comes, the market seems fine again and they forget their intention. The rally fades and they are caught in the real decline.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q334. Why is waiting for a rally to sell a falling stock a mistake?

**A:** A falling stock will rally from some level, but there is no reason it should rally exactly when you want — and the hesitating trader may not sell even if it does.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q335. What did Livermore call the greatest enemy of the average speculator?

**A:** The human side of every person — the impulses that make people act too soon or too late.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q336. How many times a year did Livermore think a trader should make commitments?

**A:** Only a few — possibly four or five times a year.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q337. What is the market doing between the few good opportunities each year?

**A:** Shaping itself for the next big movement. Livermore said those in-between periods are for waiting, not trading.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q338. Why did Livermore say speculation is "far too exciting"?

**A:** Because most speculators haunt brokerage offices, take constant calls and talk markets everywhere, so absorbed in minor swings that they miss the big movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q339. On which side are most speculators when a major trend begins?

**A:** Almost invariably the wrong side, because they are caught up in daily minor movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q340. How can the habit of chasing minor moves be corrected, according to Livermore?

**A:** By keeping and studying records of price movements and how they occur, taking the time element carefully into account.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q341. Who was the "man from the mountains"?

**A:** A highly successful speculator who lived in the California mountains with quotations three days old, visiting his broker only two or three times a year to place large orders.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q342. What did the man from the mountains understand about the timing of real moves?

**A:** That real movements do not end the day they start. They take time to complete, and his distance from the market let him give them that time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q343. How could three-day-old quotations be an advantage?

**A:** They kept the man from the mountains from reacting to daily noise. He saw only the larger movements and acted on them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q344. How did the man from the mountains act once his records showed a change?

**A:** He made up his mind immediately, went to town and "got busy" — patient in waiting, decisive in acting.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q345. How did the man from the mountains influence Livermore's method?

**A:** He inspired Livermore to work harder than ever to blend the time element with his other data.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q346. What must a trader do once his first commitment shows a profit?

**A:** Stay alert for the danger signal that tells him to step aside and convert paper profits into real money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q347. What did Livermore mean by "don't let the stock go stale on you"?

**A:** That patience must not become complacency. Once a good profit is in hand, watch for signs the move is tiring.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q348. What comes from studying individual stocks over a long time?

**A:** You learn to know and respect each security. Its behaviour becomes predictable under varying conditions, which sharpens timing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q349. In what sense did Livermore say stocks have character?

**A:** Each stock has its own habits of movement and reaction. Knowing them lets a trader tell normal action from abnormal action.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q350. Why should a danger signal be acted on even after a long, profitable holding?

**A:** Because the patience that held the stock through normal reactions must not turn into ignoring abnormal ones. The signal may mark the end of the move.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q351. How does knowing a stock's normal behaviour help timing?

**A:** It lets a trader hold calmly through routine reactions and recognise at once when the stock does something out of character.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q352. Why are most traders on the wrong side when a big trend starts?

**A:** Because they are absorbed in daily swings and miss the shift in the larger picture.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q353. Why did Livermore admire the man from the mountains' infrequent trading?

**A:** Because he acted only when his records showed a real change, and then acted decisively — the ideal balance of patience and promptness.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

## Part 2 · *How to Trade in Stocks* (1940) — Ch. III, "Follow the Leaders"

### Q354. What did Livermore believe lies behind major price movements?

**A:** An irresistible force — and that is all one needs to know. Being too curious about the reasons risks clouding the mind with nonessentials.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q355. What did Livermore say about arguing with a market trend?

**A:** Do not argue with the condition, and above all do not try to combat it. Steer your speculative ship along with the tide.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q356. What overgeneralisation did Livermore admit about timing the whole market?

**A:** Turning completely bearish or bullish on the entire market because one group had clearly reversed, instead of waiting for other groups to give the same signal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q357. What replaced Livermore's judgment when he traded the whole market prematurely?

**A:** A costly urge for activity — the hankering to be busy everywhere.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q358. What happened when Livermore assumed the late-1920s bull market was over everywhere?

**A:** After copper and motor stocks topped, he concluded he could sell everything. He lost more over six months trying to find the top in utilities than he made on copper and motors.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q359. What did Livermore learn from the utilities stocks in the late 1920s?

**A:** That groups top at different times. Copper and motors had turned, but utilities kept rising, so a short timed off other groups' tops was premature.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q360. What did Livermore advise when one industry group gives a clear signal?

**A:** Act on that group, but wait patiently for clear signs before acting the same way in another group. The same tip-off will come in time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q361. Why should a trader focus on the leading stocks of the day?

**A:** Because the leaders show the main direction first. Livermore advised following the active leaders rather than trying to trade the whole list.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q362. Do market leaders stay the same over time, according to Livermore?

**A:** No. Leadership changes, and yesterday's leaders may not lead the next move, so a trader must keep watching which stocks are leading now.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q363. How do stocks within the same group behave, according to Livermore?

**A:** They tend to move together. If one stock in a group turns, its sister stocks usually follow in time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q364. Why is a stock that fails to move with its group a timing warning?

**A:** If the group is rising and one member lags, something may be wrong with that stock. Group behaviour gives the context for judging each stock.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q365. How did Livermore first test his ability to time prices?

**A:** By recording fictitious trades in a little book he always carried, before making his first real trade.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q366. Why did Livermore think the old big-volume speculator had little chance by 1940?

**A:** Markets had become narrower, so a speculator with a large position who was wrong would suffer a devastating loss trying to get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q367. What advantage did Livermore see for the patient trader of 1940?

**A:** Fewer artificial movements, giving the trader with patience and judgment to wait for the proper time a better chance of cashing good profits.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q368. Why did Livermore advise watching a limited number of stocks?

**A:** Because trying to follow too many dilutes attention. Watching a few leaders closely makes it easier to see when they act right or wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q369. Why is following the leaders better for timing than following laggards?

**A:** Because leaders move first and most clearly. Their turns warn of the market's turns, while laggards can mislead.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q370. Why does an "urge for activity" damage timing?

**A:** It replaces waiting with doing. Livermore said it displaced his common sense when he tried to short the whole market at once.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q371. Why should each group's signal be judged on its own?

**A:** Because groups top and bottom at different times. A signal in copper or motors did not mean utilities had turned.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

## Part 2 · *How to Trade in Stocks* (1940) — Ch. IV, "Money in the Hand"

### Q372. What did Livermore call a major timing mistake of all speculators?

**A:** The urge to get rich too fast — trying to make 500% in two or three months instead of two or three years.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q373. What happens to a trader who makes 500% in two months, according to Livermore?

**A:** He is never satisfied and keeps pressing until something drastic happens, finally meeting a margin call he cannot cover.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q374. What profit-withdrawal rule did Livermore recommend after closing a winning trade?

**A:** Take half the profit and put it in a safe deposit box. The only money speculators ever take out of Wall Street is what they withdraw after winning.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q375. When is the right time to withdraw trading profits, according to Livermore?

**A:** Each time a successful deal is closed. Waiting for a later, bigger win usually means the money is never withdrawn.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q376. Which three influences did Livermore tell speculators to resist?

**A:** Excitement, flattery and temptation — all of which push traders to act at the wrong time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q377. How can brokers push speculators into badly timed trades?

**A:** Brokers earn commissions only when customers trade, so they often encourage overtrading. The uninformed speculator treats his broker as a friend and soon overtrades.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q378. Why must a speculator plan for abnormal market moves in advance?

**A:** Because extreme moves are rare but are exactly the ones that cause disaster if he has not guarded against them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q379. What does the plunger's final plea for "a little more time" show?

**A:** That a trader who has not exited in time ends up hoping for time he does not control. The broker's margin call decides the exit for him.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

## Part 2 · *How to Trade in Stocks* (1940) — Ch. V, "The Pivotal Point"

### Q380. What did Livermore say happened whenever he waited for a Pivotal Point?

**A:** Whenever he had the patience to wait for the market to reach a Pivotal Point before trading, he always made money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q381. What is a Pivotal Point in Livermore's method?

**A:** A price level that marks the psychological moment when a move begins or continues. Trading when the price reaches and carries through it puts the trader in at the start of a move.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q382. Why did trading at Pivotal Points free Livermore from worry?

**A:** He started at the psychological moment at the beginning of a move and acted promptly, so he never had a loss to worry about and could simply sit tight.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q383. Why does entering near the beginning of a move help a trader hold it?

**A:** An early entry provides a backlog of profit, which gives the courage and patience to sit through minor reactions until the move is complete.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q384. What did Livermore say the market gives a patient trader?

**A:** A positive tip-off when to get in and, just as surely, a tip-off when to get out — if he has the patience to wait for them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q385. What proverb did Livermore apply to the timing of market movements?

**A:** "Rome was not built in a day." No important movement ends in a day or a week.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q386. What did Livermore say about the final part of a big move?

**A:** That a large part of it often occurs in the final forty-eight hours, so leaving too early can mean missing much of the profit.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q387. Why did Livermore use "Upward Trend" and "Downward Trend" instead of bullish and bearish?

**A:** Because people hearing "bullish" or "bearish" imagine the market will go that way for a long time. The trend words describe only what is happening now.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q388. How does avoiding bullish and bearish labels help a trader time reversals?

**A:** Without a fixed conviction, it is much easier to accept a change in trend when the market turns.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q389. How did Livermore's records come to "talk" to him?

**A:** Through many attempts, each record improving on the last, until he merged the time element with price movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q390. What happened with Livermore's Anaconda trade at the 100 and 200 Pivotal Points?

**A:** At both levels the stock carried through and kept rising after crossing, which confirmed his observation that first crossings of round numbers led to further advances.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q391. What happened to Livermore's Anaconda trade at the 300 Pivotal Point?

**A:** Unlike at 100 and 200, the stock failed to follow through above 300. He read it as a danger signal, sold his 8,000 shares, and it soon fell sharply.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q392. What is the main thing to watch after a stock crosses a Pivotal Point?

**A:** The follow-through. If vitality is lacking after the stock crosses the line, it is easy to turn around and get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q393. How does a Pivotal Point give both an entry and an exit test?

**A:** Crossing it is the entry signal; failing to follow through after crossing is the exit signal. The same level tells the trader whether he is right.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q394. How long did Livermore wait before buying Bethlehem Steel in 1915, according to his book?

**A:** About three weeks. He bought as it neared the 100 Pivotal Point, and it rose rapidly — his example of the reward for patience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q395. What happened when Livermore lost patience before Pivotal Points?

**A:** Every time he lost patience and "fiddled around" for easy profits in the meantime, he lost money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q396. What did Livermore say every important movement repeats?

**A:** Similar past movements. Familiarity with past actions lets a trader anticipate and act correctly when the pattern returns.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q397. What two qualities did Livermore say made waiting for signals pay off?

**A:** Nerve and patience. Whenever he had both, the market gave him the signal to take his profits.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q398. What assurance does a correctly read Pivotal Point give?

**A:** The positive assurance of being right from the start of the commitment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q399. How did Livermore describe the study of Pivotal Points?

**A:** As fascinating almost beyond belief — a golden field for personal research.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q400. What does trading on your own Pivotal Point discoveries develop?

**A:** A proper trend of thinking, along with patience and attention to danger signals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q401. What did Livermore's dinner-party tip on Cerro de Pasco show about timing?

**A:** Pestered into a tip, he told a guest to buy. When he signalled her to sell after it rose, he learned she had never bought — she wanted to see first whether he was right, and missed the move.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q402. Did Livermore claim his Pivotal Point records were perfect?

**A:** No. He said they were not perfection except as they served him, though he believed a sound basis for anticipating moves was there.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q403. Why are round numbers like 100, 200 and 300 natural Pivotal Points?

**A:** Livermore observed that stocks crossing such levels for the first time tended to keep going. They mark points where a move either carries through or fails.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q404. What should a trader do if a stock crosses a Pivotal Point and then hesitates?

**A:** Treat the lack of follow-through as a warning. Livermore found it easy to turn around and get out when vitality was missing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q405. Why does the Pivotal Point make sitting tight easier?

**A:** Because entering at the start of a move gives an immediate profit. With a cushion in hand, minor reactions do not threaten the position.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q406. What is the difference between waiting for a Pivotal Point and trying to anticipate it?

**A:** Waiting means acting when the price actually reaches and carries through the level. Anticipating means buying before it, on a forecast — which Livermore said cost him money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q407. Why did Livermore treat the Pivotal Point as both an opportunity and a test?

**A:** Crossing it is the opportunity; follow-through afterward is the test. The trade is confirmed only if the stock keeps going.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q408. Why does dropping the words "bullish" and "bearish" help with timing exits?

**A:** Because a trader who thinks only in terms of the current trend has no long-term story to defend and can exit when the trend changes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q409. Why did Livermore say the market gives a tip-off to get out "just as surely" as to get in?

**A:** Because the same patient watching that reveals the entry also reveals the danger signal. A trader who waits for one can wait for the other.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

## Part 2 · *How to Trade in Stocks* (1940) — Ch. VI, "The Million Dollar Blunder"

### Q410. What did Livermore say about buying a whole line at one price?

**A:** Too many speculators buy or sell impulsively at almost one price, which he called wrong and dangerous.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q411. How did Livermore recommend building a position?

**A:** Buy part, and add only if the market advances, each purchase at a higher price than the last. Apply the reverse rule when selling short.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q412. What is the reverse of Livermore's scaling rule for short sales?

**A:** Sell part, and sell more only if the market declines, each sale at a lower price than the last.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q413. What did Livermore say consistency guarantees for a patient trader?

**A:** By re-entering whenever the Pivotal Point is reached, even after one or two small losses, you cannot help but be in when the real move occurs.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q414. What was Livermore's "million dollar blunder" in cotton?

**A:** Convinced cotton would rise, he bought before the market was ready, sold in disgust when it sagged, and repeated this five times in six weeks — losing nearly $200,000.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q415. How did Livermore try to stop himself after five failed cotton entries?

**A:** He had his manager remove the cotton ticker so he would not be tempted to look at a market he found too depressing for clear thinking.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q416. What happened after Livermore had the cotton ticker removed?

**A:** Two days later cotton started up and rose about 500 points with only one sizeable reaction — the move he had foreseen but was no longer in.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q417. What two reasons did Livermore give for missing the cotton profit?

**A:** First, he lacked the patience to wait for the psychological moment price-wise. Second, he let himself become angry and disgusted with the market because of his own bad judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q418. What role did willpower play in the cotton blunder?

**A:** Livermore said he knew the level at which cotton would be on its way, but lacked the willpower to wait, wanting to make a few extra dollars quickly first.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q419. At what price did Livermore sell his cotton in each failed attempt?

**A:** At the lowest price of the reaction — selling in disgust at exactly the worst moment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q420. Why did Livermore keep re-entering cotton after selling in disgust?

**A:** He could not dismiss it from his mind or revise his belief that a big move was coming, so a few days later it appealed to him again.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q421. How did waiting feel to Livermore during the cotton blunder?

**A:** He said waiting "irked" him, so he bought again rather than wait for the move to start.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q422. How did Livermore rate the cotton play he missed?

**A:** As one of the most attractive and soundest plays he had ever figured out — lost entirely through impatience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q423. What should a speculator do when he first realises he is wrong?

**A:** Clear out, take his loss, try to keep smiling, study the record to find the cause, and wait for the next big opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q424. How does the market tell a speculator his timing is wrong?

**A:** By making him lose money. Livermore said we all know when we are wrong, and that is the time to clear out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q425. What is a speculator really interested in, according to Livermore?

**A:** The net result over a period of time, not any single trade.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q426. What is Livermore's "subconscious tip-off"?

**A:** A highly developed sense of knowing you are wrong before the market tells you — an inner signal built from knowledge of past market behaviour.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q427. How did Livermore's uneasiness show up near turning points in the late 1920s?

**A:** After holding large positions calmly through normal reactions, he would suddenly become restless after the close, sleep badly and wake thinking about the market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q428. Why did Livermore stop laughing off his restless nights?

**A:** Because although the next day might look fine, the following day often brought a sudden turning point after a prolonged move. The uneasiness had been justified.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q429. Did Livermore fully trust his inner-mind tip-offs?

**A:** He said he was always suspicious of them and usually preferred the cold scientific formula, but admitted he had benefited greatly by heeding great uneasiness.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q430. What did ignoring his inner uneasiness cost Livermore near market tops?

**A:** The day before a sudden turn he could have sold his whole line within two points of the extreme. Once the turn came, rapid liquidation was far costlier.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q431. Why is it cheaper to sell a large line just before a turn than just after?

**A:** Before the turn the market is still strong and can absorb selling. After it, everyone is selling and a big line can only be liquidated at much lower prices.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q432. Who feels the market's "feeling of danger ahead," according to Livermore?

**A:** Mainly traders sensitive to market action whose thinking follows a scientific pattern. Most people's feelings come from something overheard or printed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q433. What did Livermore recommend writing in a trading notebook?

**A:** Interesting market information, ideas worth rereading and personal observations on price movements — along with a warning to beware of inside information.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q434. Why did Livermore sell cotton at the lows of each reaction?

**A:** Because disgust peaked when prices were lowest. Emotion timed his exits to the worst possible moments.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q435. Why is it dangerous to keep re-entering a market you are angry at?

**A:** Because anger and impatience make you buy before the market is ready and sell in disgust when it sags, repeating the same loss.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q436. How would waiting for cotton's Pivotal Point have changed Livermore's result?

**A:** He said he knew the level at which cotton would be on its way. Waiting for it would have put him in at the start of the 500-point rise instead of losing on early entries.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q437. Why did Livermore's uneasiness tend to appear after the close?

**A:** After a day of calm holding, the restlessness came in the evening and at night — a sign, he found, that a turn might be near even when the market looked fine.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

## Part 2 · *How to Trade in Stocks* (1940) — Ch. VII, "The Three Million Dollar Profit"

### Q438. What did Livermore set out to show with the "three million dollar profit" story?

**A:** The result of biding his time and waiting for the psychological moment — the opposite of the impatience that cost him the cotton profit.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q439. What premature exit did Livermore describe in his wheat campaign?

**A:** He sold his wheat at a profit of about 25 cents a bushel, fearing he would lose it, and then watched the market go much higher. He later asked himself why he had feared losing something he never really had.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q440. What did Livermore mean by fearing to lose "something he never really had"?

**A:** An unrealised profit. Fear of losing paper gains made him exit a correct position too early, giving up the larger move.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q441. How did Livermore get back into wheat after his premature exit?

**A:** He re-entered at a higher price but at first had the courage for only half his original position — then stayed with it until the danger signal came.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q442. How long did Livermore hold his wheat after re-entering?

**A:** Until the danger signal appeared, rather than taking a quick profit again.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q443. Why did the difficulty of buying his second five million bushels encourage Livermore?

**A:** It was much harder to accumulate than the first five million, showing the market was in a strong position with few sellers.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q444. What does it mean when a second purchase is harder to fill than the first?

**A:** That supply is drying up and demand is strong — confirmation that the timing of the position is right.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q445. Did Livermore foresee the full size of the wheat bull market?

**A:** No. He calculated a move lasting several months but admitted he did not realise the full possibilities ahead.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q446. What anomaly warned Livermore that the wheat market was in trouble?

**A:** Rye, which had always led wheat's advances, lagged badly in the recovery — something entirely new that struck him as a sign something was wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q447. Why did a lagging rye market matter for timing wheat?

**A:** Because rye normally led wheat. When the leader stopped leading, it signalled the move in the whole grain group might be ending.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q448. How did Livermore test the rye market before acting in wheat?

**A:** He sold rye in three separate 200,000-bushel orders, watching how the market absorbed each one, until the lack of buying support confirmed his view.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q449. What did weak absorption of Livermore's rye sales tell him?

**A:** That there was little buying support. A market that cannot absorb moderate selling is vulnerable to a decline.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q450. How did Livermore feel once his wheat short broke below the $2.00 Pivotal Point?

**A:** He felt sure of his position and said he never had any worries about that trade.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q451. What role did the $2.00 level play in Livermore's wheat short?

**A:** It was the Pivotal Point. A break below it confirmed the downward move, so his short was right from the start.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q452. How did a broken rule turn out on one of Livermore's wheat orders?

**A:** By chance it worked in his favour: his floor agent waited for the opening and filled the order far below his limit, saving about $350,000 — the first such execution he had ever received.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q453. What benefit did Livermore see in short sellers during panics?

**A:** Shorts become willing buyers when they cover, and those buyers stabilise a falling market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q454. Whom did Livermore expect to replace the old-style speculator?

**A:** The "semi-investor," who would make money more slowly but keep more of it, operating only at the psychological time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q455. What is a "semi-investor" in Livermore's 1940 book?

**A:** A trader who commits only at the psychological time and holds for larger moves, making money more slowly but keeping more of it than the active speculator.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q456. Why did Livermore contrast the wheat campaign with the cotton blunder?

**A:** To show the same trader with the same kind of conviction getting opposite results: impatience lost the cotton move, while biding his time won the wheat profit.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q457. Why did Livermore re-enter wheat with only half his original position?

**A:** Because his courage had not fully returned after the early exit. He started smaller and held until the danger signal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q458. How did Livermore time the turn from bull to bear in grain?

**A:** By watching for anomalies in the group's usual behaviour — rye lagging wheat — then testing support with sales before committing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

## Part 2 · *How to Trade in Stocks* (1940) — Ch. VIII, "The Livermore Market Key"

### Q459. What realisation took Livermore many years of speculation to reach?

**A:** That nothing new happens in the market. Price movements repeat with the same general pattern despite variations among stocks.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q460. Why were Livermore's first record-keeping efforts unfruitful?

**A:** Because he was trying to trade in and out constantly, catching small intermediate moves — which he came to recognise as wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q461. What did Livermore decide about minor intermediate swings?

**A:** That they were only confusing and were no longer to be his concern. His records were built to capture the larger moves.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q462. What is the Livermore Market Key?

**A:** His record-keeping method for timing: prices are entered in columns according to whether the stock is in a trend, a natural reaction or rally, or a secondary move, so that trend changes and Pivotal Points stand out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q463. What six columns does the Livermore Market Key use?

**A:** Secondary Rally, Natural Rally, Upward Trend, Downward Trend, Natural Reaction and Secondary Reaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q464. How did Livermore use ink colour in his Market Key records?

**A:** He recorded Upward Trend prices in black ink and Downward Trend prices in red, so the colours impressed the actual trend on his mind.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q465. How were the other four Market Key columns recorded?

**A:** In pencil. Only the two trend columns were inked — black for Upward Trend, red for Downward Trend.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q466. Why did Livermore want the trend to "talk" to him through colour?

**A:** A run of black or red entries made the prevailing trend obvious at a glance, so he would not argue with it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q467. Roughly how large a move did Livermore require before recording a natural reaction or rally?

**A:** About six points from the extreme. Smaller moves stayed in the current column and were not treated as a change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q468. How confident was Livermore that six points was the right threshold?

**A:** Not dogmatic. He said it would be presumptuous to claim he had found the exact figure — only that he had arrived somewhere near a usable basis.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q469. What is the "Key Price" in Livermore's method?

**A:** The combined price of two related stocks in the same group, recorded together so that both must confirm a move before it is treated as significant.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q470. Why did Livermore combine two stocks into a Key Price?

**A:** To avoid being misled by a false move in a single stock. When two related stocks move together, the signal is more reliable.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q471. Which pair of stocks did Livermore use to illustrate the Key Price?

**A:** Two steel stocks — U.S. Steel and Bethlehem Steel — combined into one Key Price.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q472. How strictly did Livermore follow his recording rules?

**A:** He said he never deviated, made no exceptions, and made no excuses when results were not what he anticipated.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q473. What mental quality does the Market Key depend on?

**A:** Courage to act, and act promptly, when the records say so. There is no room for vacillation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q474. Why did Livermore warn against waiting for explanations before acting on his records?

**A:** If you wait for someone else's explanations or reassurance, the time for action will have escaped.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q475. What did the 1939 steel stocks example prove to Livermore?

**A:** That waiting for a "good reason" is folly. The steels lagged for months before the public learned that British and Canadian sales explained it, by which time prices were much lower.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q476. When do traders usually learn the reason behind a stock's behaviour?

**A:** Later, when it is too late to act profitably. There is always a reason, but the price moves first.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q477. Why did Livermore stress that the prices in his records were "not my prices"?

**A:** To emphasise objectivity: the figures were actual market prices, not his opinions or wishes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q478. What kept Livermore recording when his early records were not useful?

**A:** Confidence that the records had a genuine value that only awaited his discovery.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q479. What does the Upward Trend column record?

**A:** Prices while the stock is in a confirmed upward trend, written in black ink.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q480. What does the Downward Trend column record?

**A:** Prices while the stock is in a confirmed downward trend, written in red ink.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q481. What does the Natural Reaction column record?

**A:** The first meaningful pullback — roughly six points — from a high reached in an upward trend or natural rally.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q482. What does the Natural Rally column record?

**A:** The first meaningful recovery — roughly six points — from a low reached in a downward trend or natural reaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q483. What are the Secondary Rally and Secondary Reaction columns for?

**A:** Moves that do not exceed the previous natural rally or reaction. Recording them separately keeps them from being mistaken for a change in trend.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q484. How do Pivotal Points appear in the Market Key records?

**A:** As the underlined prices marking the end of a trend move or natural move. Later prices are judged by whether they carry through or fail at those levels.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q485. Why did Livermore stop trying to trade intermediate swings with his records?

**A:** Because his early records, built for in-and-out trading, did not help. Once he focused on larger moves, the records became useful.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q486. Why did Livermore record two stocks together rather than one?

**A:** Because a single stock can give a false signal. When both members of a related pair confirm, the timing signal is more reliable.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q487. Why does the Market Key demand prompt action?

**A:** Because the records identify the moment to act; hesitation lets that moment pass. Livermore said there is no place for vacillation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q488. Why did Livermore separate secondary moves from natural moves?

**A:** So that rallies or reactions that fail to exceed earlier ones are not mistaken for trend changes — a key part of telling real turns from noise.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

## Part 2 · *How to Trade in Stocks* (1940) — Ch. IX, "Explanatory Rules"

### Q489. What does Livermore's rule say to do as a price approaches a marked Pivotal Point?

**A:** Watch closely and let the subsequent action decide whether to act.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q490. Why did Livermore require two related stocks to confirm a trend change?

**A:** To avoid being caught by a false move in a single stock. The combined Key Price gave reasonable assurance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q491. What indicates that an upward trend is over, according to Livermore's rules?

**A:** If, after a natural reaction, a stock fails to carry through its previous Pivotal Point and instead sells three or more points below it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q492. What indicates that a downward trend is over, by the mirror of Livermore's rule?

**A:** If, after a natural rally, a stock fails to carry through its previous low Pivotal Point and instead rises three or more points above it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q493. How far must a price carry beyond a Pivotal Point to count as a resumption of trend?

**A:** About three points, by Livermore's rules. A smaller penetration is not enough to confirm the trend.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q494. How do the Market Key thresholds change for the Key Price?

**A:** They roughly double: about twelve points instead of six for a natural reaction or rally, and about six instead of three for carrying through a Pivotal Point.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q495. When is a price moved from the Natural Rally column to the Upward Trend column?

**A:** When it exceeds the last Natural Rally Pivotal Point by about three points, or exceeds the last Upward Trend price.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q496. When is a price moved from the Natural Reaction column to the Downward Trend column?

**A:** When it falls about three points below the last Natural Reaction Pivotal Point, or below the last Downward Trend price.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q497. When does an Upward Trend become a Natural Reaction in the Market Key?

**A:** When the price declines about six points from the last price recorded in the Upward Trend column.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q498. When does a Downward Trend become a Natural Rally in the Market Key?

**A:** When the price rises about six points from the last price recorded in the Downward Trend column.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q499. What is the purpose of drawing lines under prices in the Market Key?

**A:** To mark Pivotal Points — the last price of a move before a change of column — so future prices can be compared with them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q500. What colour lines mark the end of an upward move in Livermore's records?

**A:** Red lines are drawn under the last price in the Upward Trend or Natural Rally column when recording begins in the reaction columns.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q501. What colour lines mark the end of a downward move in Livermore's records?

**A:** Black lines are drawn under the last price in the Downward Trend or Natural Reaction column when recording begins in the rally columns.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q502. What does a failure to exceed a previous rally high by three points warn?

**A:** That the advance may be losing force. Combined with a later break below the reaction low, it signals the upward trend is over.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q503. Why do Livermore's rules require waiting for the price to act at a Pivotal Point?

**A:** Because the Pivotal Point is a test, not a forecast. The action after the price reaches it decides whether to trade.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q504. How do the Market Key rules keep a trader out of minor swings?

**A:** Moves smaller than the thresholds stay in the same column, so small fluctuations do not trigger trades.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q505. Why does a failure to carry through a Pivotal Point matter so much in Livermore's rules?

**A:** Because a trend that cannot exceed its last high has lost force. If it then falls through the reaction low, the trend has likely ended.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q506. Why did Livermore use a three-point margin rather than any penetration of a Pivotal Point?

**A:** To filter out marginal moves. A small penetration may be noise; a move of about three points beyond the level shows real force.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

## Part 3 · Timing in Livermore's Career (biographical and period sources) — Bucket shops and the first New York years (1890s–1901)

### Q507. How did Livermore's bucket-shop trading shape his early sense of timing?

**A:** Bucket shops filled bets instantly at the printed price, rewarding quick reads of short-term fluctuations. His consistent winning got him banned across Boston, but the habit of trading small swings later failed him in real markets.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Early life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Big swings vs. minor fluctuations

### Q508. What choice did Paine, Webber put to the teenage Livermore, according to TIME?

**A:** Stay out of the bucket shops or quit his job. He quit, choosing to trade the short-term moves he had learned to read.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Big swings vs. minor fluctuations

### Q509. How quickly did Livermore make money after arriving in New York in 1900?

**A:** Arriving on September 14, 1900, at twenty-three, he traded the long side of a strong bull market and turned $10,000 into $50,000 in five days, according to Wikipedia.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Confirmation & entry signals

### Q510. How did Livermore rebuild after losing his stake in 1901?

**A:** He borrowed $2,000 from Edward Francis Hutton and moved to St. Louis, where he was not known, to bet at bucket shops again — returning to a game whose timing he understood.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Patience & waiting for the right moment

### Q511. What does Wikipedia say about Livermore's 1901 Northern Pacific trade?

**A:** That at twenty-four he bought Northern Pacific and turned $10,000 into $500,000. Reminiscences gives a much smaller figure — a balance of nearly $50,000 — so the accounts differ.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Sitting tight & letting the move run

### Q512. How long did it take Livermore to master the timing of the New York market, according to TIME?

**A:** TIME said Wall Street quickly relieved him of his bankroll and it took him eight years to catch on to the New York market.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Premature timing & timing mistakes

## Part 3 · Timing in Livermore's Career (biographical and period sources) — The 1906 earthquake short and the 1907 panic

### Q513. How did TIME describe the timing of Livermore's 1906 Union Pacific short?

**A:** As requiring "an act of God": a hunch at Atlantic City to short Union Pacific in a roaring bull market, followed two days later by the San Francisco earthquake.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Confirmation & entry signals

### Q514. What does Wikipedia say prompted the 1906 Union Pacific short?

**A:** Citing the New York Times, it says he acted at Thomas W. Lawson's direction while in Palm Beach — a different account from the hunch described in Reminiscences and TIME.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Confirmation & entry signals

### Q515. What timing lesson did TIME say Livermore drew from the 1906 windfall?

**A:** That big money could be made only on the big swings — and he now had enough capital to play that way.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Big swings vs. minor fluctuations

### Q516. How much did Livermore make in a single day during the Panic of 1907?

**A:** His huge short positions reportedly made him $1 million in one day.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Tops, bottoms & trend reversals

### Q517. How did Livermore change position when J. P. Morgan asked him to stop selling in 1907?

**A:** He agreed, switched to profiting from the rebound, and raised his net worth to about $3 million.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Tops, bottoms & trend reversals

### Q518. What did the 1907 panic do for Livermore's reputation, according to TIME?

**A:** While older traders were wiped out, he made about a million and a "reputation beyond price," and at thirty Wall Street again called him the Boy Plunger.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Tops, bottoms & trend reversals

## Part 3 · Timing in Livermore's Career (biographical and period sources) — Lean years and the 1915 comeback

### Q519. What happened when Livermore followed Theodore Price's cotton advice in 1908?

**A:** Price told him to buy cotton while secretly selling. Livermore lost most of his previous year's profits and, not fully recovered, filed for bankruptcy in 1915.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Premature timing & timing mistakes

### Q520. How did TIME describe the market from 1911 to 1914 for Livermore?

**A:** As directionless — a market that "couldn't make up its mind" — which for a trader who needed big swings meant starvation.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience & waiting for the right moment

### Q521. Why was a directionless market so damaging for a trader like Livermore?

**A:** His method needed a clear trend to sit with. With no line of least resistance, there was nothing to time, and he declared bankruptcy in 1915.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience & waiting for the right moment

### Q522. How long did Livermore watch Bethlehem Steel before buying in 1915, according to TIME?

**A:** Six weeks, until he judged it ripe. The day after he bought, it jumped 45 points.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Confirmation & entry signals

### Q523. How much did Livermore make in the two years after his 1915 comeback, according to TIME?

**A:** Roughly $5,000,000, trading both sides of the war markets.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Sitting tight & letting the move run

### Q524. What was Livermore's "60/40" theory, according to TIME?

**A:** He expected to be right about 60% of the time and wrong 40%, and to pyramid a fortune out of the difference.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Probing, scaling in & pyramiding

### Q525. What does the 60/40 theory imply about exits?

**A:** That losses must be cut small. If 40% of trades are wrong, they must cost little so the winning 60% — pyramided — can produce the profit.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Danger signals, stops & exits

## Part 3 · Timing in Livermore's Career (biographical and period sources) — The grain campaigns and the 1920s

### Q526. What does Wikipedia report about Livermore's grain trading in 1924–1925?

**A:** That he made $10 million trading wheat and corn in a battle with Arthur Cutten.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Sitting tight & letting the move run

### Q527. How did Livermore trade the 1925 wheat market, according to TIME?

**A:** He bought in 5,000,000-bushel lots while it rose, turned bear at the top and sold 50,000,000 bushels short, for roughly $10,000,000.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Probing, scaling in & pyramiding

### Q528. What does TIME's account of the 1925 wheat trade show about switching sides?

**A:** That Livermore turned from bull to bear at the top, profiting on both the advance and the decline rather than holding one side.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Tops, bottoms & trend reversals

### Q529. What did TIME report about Livermore's Piggly Wiggly campaign?

**A:** Hired to push the stock, he drove it up 52 points in a day and cornered it, forcing the Exchange to give the shorts five days to cover.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Execution, liquidity & timing of large orders

### Q530. How does Wikipedia describe Livermore's role in Piggly Wiggly?

**A:** It says he engineered a short squeeze in Piggly Wiggly stock in the mid-1920s.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Execution, liquidity & timing of large orders

### Q531. What did TIME report in 1925 about rumours that Livermore had stopped trading?

**A:** Rumours said he had removed all the tickers from his office and had not traded a share of stock for as much as a year.

*Source:* TIME, "Business: Nevermore?" (June 1, 1925). https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Patience & waiting for the right moment

### Q532. Why was Livermore rumoured in 1925 to be turning to grain?

**A:** Because commodities were considered statistically more of a known quantity than the stock market.

*Source:* TIME, "Business: Nevermore?" (June 1, 1925). https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* General conditions, cycles & market leaders

### Q533. What did Livermore do after pushing Mexican Petroleum up 75 points in 1927?

**A:** He suddenly went off on vacation "with another bull fortune in his pocket" — taking his profit and stepping away.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Sitting tight & letting the move run

### Q534. How did Livermore control interruptions during trading hours in the late 1920s?

**A:** He worked with about twenty staff in a Squibb Building suite with a nameless, guarded door. No one could leave while the market was open and only outgoing calls were allowed.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience & waiting for the right moment

## Part 3 · Timing in Livermore's Career (biographical and period sources) — 1929 and after

### Q535. How did Livermore hide the timing and size of his 1929 shorts?

**A:** He used more than 100 stockbrokers so no one could see how large his short positions were.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Sitting tight & letting the move run

### Q536. How far behind was Livermore on his shorts before the 1929 crash?

**A:** By spring 1929 he was down more than $6 million on paper, yet he held his short positions until the crash.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Sitting tight & letting the move run

### Q537. What does Livermore's 1929 short show about sitting tight on the bear side?

**A:** That he held a losing paper position for months because he believed the turn was coming — sitting tight applied to shorts as well as longs.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Sitting tight & letting the move run

### Q538. How much did Livermore reportedly make in the 1929 crash?

**A:** About $100 million, according to Wikipedia.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Tops, bottoms & trend reversals

### Q539. What did TIME claim about Livermore's 1929 outcome?

**A:** That the crash "smashed him," reporting that he was short 20,000 and long 80,000 shares. This conflicts with the usual account of a $100 million profit.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Tops, bottoms & trend reversals

### Q540. Why did TIME think Livermore could not come back after 1934?

**A:** It said the SEC had changed the rules, and by 1937 the market was too strictly regulated for operators of his type.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Big swings vs. minor fluctuations

### Q541. How did TIME interpret Livermore's decision to publish his timing system in 1940?

**A:** As a sign he was through, adding that no man who could make money for himself ever told the public how.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience & waiting for the right moment

### Q542. Who suggested that Livermore write How to Trade in Stocks?

**A:** His son Jesse Jr., in late 1939, according to Wikipedia.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Personal life. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Records & the Livermore Market Key

## Part 3 · Timing in Livermore's Career (biographical and period sources) — Wyckoff's interviews on timing habits

### Q543. What two essentials of market success did Livermore name to Wyckoff?

**A:** Knowledge and patience.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience & waiting for the right moment

### Q544. Why did Livermore tell Wyckoff so few people succeed in the market?

**A:** Because they have no patience. They want to get rich quickly and tend to buy when things are going up and near the top.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience & waiting for the right moment

### Q545. How did Livermore rank patience, according to Wyckoff?

**A:** He said that in the long run patience counts more than any other element except knowledge.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience & waiting for the right moment

### Q546. When does the impatient public tend to buy, according to Livermore's remarks to Wyckoff?

**A:** When prices are rising and near the top — the worst possible timing.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Tops, bottoms & trend reversals

### Q547. What did Wyckoff report Livermore did with a trade that did not act right?

**A:** He closed it, whatever its small profit or loss.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Danger signals, stops & exits

### Q548. What "appalling" habit of the public did Livermore point out to Wyckoff?

**A:** The public takes profits of two or three points but stands for losses of ten to thirty points or more — reversing the principle of cutting losses and letting profits run.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Danger signals, stops & exits

### Q549. What did Livermore tell Wyckoff about news in the headlines?

**A:** That the real news is not in the headlines — by the time it is published, the market has usually acted.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* News, reasons & speed of action

### Q550. Why did Livermore think insiders often mistime their own stocks?

**A:** Wyckoff reported his view that insiders know too much and stand too close to see weak spots, and are often ignorant of technical market considerations.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* News, reasons & speed of action

### Q551. What daily routine supported Livermore's timing decisions, according to Wyckoff?

**A:** He slept well, rose early and studied the market before breakfast with a rested mind.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience & waiting for the right moment

### Q552. Why did Livermore value silence and seclusion while trading?

**A:** Wyckoff reported he considered them essential to independent judgment — free of other people's opinions about when to act.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience & waiting for the right moment

## Part 3 · Timing in Livermore's Career (biographical and period sources) — Late career and legacy

### Q553. How is Livermore's timing legacy debated?

**A:** Some regard him as the greatest trader who ever lived; others see his life as a cautionary tale about using leverage to chase large gains instead of smaller, steadier returns.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Lead. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Big swings vs. minor fluctuations

### Q554. How did leverage and timing interact in Livermore's career, according to TIME's 60/40 description?

**A:** His plan was to be right somewhat more often than wrong and to pyramid the winners — which magnified gains when his timing was right and losses when it was not.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Probing, scaling in & pyramiding

### Q555. What happened to Livermore's trading status in 1934, according to Wikipedia?

**A:** He was bankrupt and suspended from the Chicago Board of Trade.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Danger signals, stops & exits

### Q556. What did TIME say about Livermore's situation in 1934?

**A:** That he was bankrupt again — TIME called it his fourth — and "at 56, he was back where he started at 16."

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience & waiting for the right moment

### Q557. How did TIME picture Livermore watching the market in the late 1920s?

**A:** Like a "grand croupier," with a bank of telephones at his elbow and his eyes on his private quotation board.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Sitting tight & letting the move run

### Q558. What did TIME say Livermore cared about in stocks?

**A:** Nothing about the stocks themselves — only their quotations, which fits a method built on timing price movements.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Big swings vs. minor fluctuations

## Part 4 · Cross-Source Synthesis (two or more sources compared)

### Q559. How does "sitting tight" in Reminiscences relate to the Pivotal Point in How to Trade in Stocks?

**A:** Both are about holding a correctly timed position. Reminiscences credits his big money to sitting tight; How to Trade in Stocks explains that entering at a Pivotal Point builds a profit cushion that makes sitting tight possible.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q560. How do Livermore's two books describe being right at the right time?

**A:** Reminiscences says big money comes from being right at exactly the right time; How to Trade in Stocks says entering at a Pivotal Point means starting at the psychological moment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q561. How consistent was Livermore's rule for scaling into a position?

**A:** Very. Reminiscences says to buy on a rising scale, never a falling one; How to Trade in Stocks says each purchase should be at a higher price than the last.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q562. What did timing lessons cost Livermore, according to his books?

**A:** Reminiscences says learning to begin at exactly the right time cost him hundreds of thousands of dollars; How to Trade in Stocks says impatience in cotton cost him a million-dollar profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q563. How does fear of losing a profit appear in both books?

**A:** Reminiscences says fear makes traders take profits too soon; How to Trade in Stocks recounts selling wheat at a 25-cent profit and asking why he had feared losing something he never really had.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q564. How did Livermore treat the "why" of price moves in both books?

**A:** As secondary. In Reminiscences the tape does not explain itself and "the reason can wait"; in How to Trade in Stocks waiting for a good reason means missing the moment to act.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q565. How do the two books describe the urge to trade constantly?

**A:** Reminiscences calls the constant trader the "Wall Street fool"; How to Trade in Stocks says perhaps four or five commitments a year are justified.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q566. How did Livermore guard against stubbornness about direction in both books?

**A:** Reminiscences says a man need not "marry" one side of the market; How to Trade in Stocks avoids the words bullish and bearish so that a reversal is easier to accept.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q567. How does the railroad-track image appear in both of Livermore's books?

**A:** In Reminiscences he says he would sidestep an oncoming train; in How to Trade in Stocks he quotes a speculator who stepped off the track for an express and got back on later. Both teach stepping aside at danger signals without argument.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q568. How does "it fails to respond" in Reminiscences echo "danger signals" in How to Trade in Stocks?

**A:** Both teach that when a stock stops behaving as expected, that behaviour alone is reason enough to get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q569. How do the two books treat confirmation before entry?

**A:** Reminiscences has him wait for wheat to cross $1.20 because he did not yet know it was going up; How to Trade in Stocks tells traders to wait until the market itself confirms their opinion.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q570. How do the two books describe Anaconda's round-number crossings?

**A:** Reminiscences notes that stocks crossing 100, 200 or 300 for the first time tended to keep going; How to Trade in Stocks uses Anaconda at 100, 200 and 300 to illustrate Pivotal Points, including the failure above 300.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q571. How long did Livermore wait before buying Bethlehem Steel in 1915?

**A:** Accounts differ: Reminiscences mentions two weeks while it rose thirty points, How to Trade in Stocks says about three weeks, and TIME says six weeks. All agree the waiting was deliberate and that he bought near 100.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Confirmation & entry signals

### Q572. How do the two books explain why Livermore bought Bethlehem Steel near 100?

**A:** Reminiscences says he waited for the confirmation of its crossing par because he had to win; How to Trade in Stocks presents 100 as the Pivotal Point that rewarded his patience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q573. Do the sources agree on what triggered the 1906 Union Pacific short?

**A:** No. Reminiscences and TIME describe an unexplained hunch during an Atlantic City vacation; Wikipedia, citing the New York Times, says he acted at Thomas W. Lawson's direction in Palm Beach.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/ ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Confirmation & entry signals

### Q574. Do the sources agree on Livermore's 1929 result?

**A:** No. Wikipedia reports about $100 million in profit from his shorts; TIME (1940) claimed the crash "smashed him," citing a net long position.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Tops, bottoms & trend reversals

### Q575. How did Livermore recognise market tops in Chapters XIV and XVII?

**A:** By leaders failing to come back after reactions (Ch. XIV) and by a huge market with great power to absorb selling at the end of a move (Ch. XVII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q576. How do Chapters VII and X describe Livermore's test positions?

**A:** Begin with part of the line and add only if it shows a profit (Ch. VII); buy one-fifth, and if it shows no profit you have begun wrong (Ch. X).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q577. Where do sources agree that the big money came from big swings?

**A:** Reminiscences says the money lies in main movements, not fluctuations; TIME says that after 1906 he had learned big money could be made only on the big swings.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Big swings vs. minor fluctuations

### Q578. How did Livermore view fortunate accidents in Chapters XI and XIV?

**A:** Wall Street suspects profitable accidents (Ch. XI); accidents tend to run along the line of least resistance, so a trader positioned with the trend gets help from "a kindly fate" (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q579. How did sitting tight play out in Livermore's 1915–1916 campaign?

**A:** He had said sitting tight made the big money (Ch. V); in 1915–16 he held through the bull market and changed sides only when the leaders stopped leading (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q580. How did Livermore's trading frequency change from youth to 1915?

**A:** As a youth he was the "Wall Street fool" who thinks he must always trade (Ch. II); in 1915 he waited weeks without trading for the right moment (Ch. XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q581. How consistent was Livermore's refusal to trade with price limits?

**A:** He avoided limits because he was beating the market, not a price (Ch. III), and the Anaconda sale confirmed it: when you want to get out, get out (Ch. IX).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q582. How do Livermore's comments on buying declines and stocks that "look cheap" connect?

**A:** He mocked semi-suckers who measure bargains by the drop from the top (Ch. V) and said millions are lost buying what looks cheap or selling what looks dear (Ch. X).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q583. How did Livermore's focus shift from the tape to general conditions?

**A:** He learned the big money lies in main movements (Ch. V), then stopped confining himself to daily fluctuations and studied general conditions (Ch. VIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q584. What did Livermore repeatedly call his strongest allies in timing?

**A:** Underlying conditions: his "strongest and truest" allies in the 1906–07 bear campaign (Ch. VIII), and "the strongest of all allies" against the Tropical Trading insiders (Ch. XVIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q585. How do the 1906–07 and late-1920s episodes show the same timing error?

**A:** In both he was right about direction but early: selling before the bear market was established in 1906–07 (Ch. VIII), and shorting utilities after other groups had topped in the late 1920s (Ch. III of the 1940 book).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q586. How do the coffee and cotton episodes compare as timing mistakes?

**A:** In coffee he concluded he was right but early and moved to later contracts (Reminiscences, Ch. XV); in cotton he kept re-entering before the move started and missed it (How to Trade in Stocks, Ch. VI). Both were sound views with poor timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q587. How do the 1923 and 1940 books describe an inner sense of a coming turn?

**A:** Reminiscences describes his subconscious working overnight before he sold into a huge market (Ch. XVII); How to Trade in Stocks describes restless nights before sudden turning points (Ch. VI). Both explain it as experience, not magic.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q588. How do both books show that selling before the turn is cheaper?

**A:** Reminiscences says the chance to make profits real usually comes at the end of the move, when the market can absorb selling; How to Trade in Stocks says he could have sold within two points of the extreme the day before a sudden turn.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q589. How did Livermore's record-keeping evolve for timing?

**A:** From a boyhood notebook of predictions checked against the tape (Reminiscences) to a six-column record of trends and Pivotal Points kept in coloured ink (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q590. Where does Livermore say "nothing new" happens, and why does it matter for timing?

**A:** Reminiscences presents it as a lesson learned young; How to Trade in Stocks says forty years of records proved it. Because patterns repeat, past timing can guide present action.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q591. How do both books justify using past price behaviour to time trades?

**A:** Reminiscences says history repeats itself all the time in Wall Street; How to Trade in Stocks says every important movement repeats similar past movements.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q592. How do both books describe the timing of public explanations?

**A:** Reminiscences says only a few know why a stock falls and the public learns too late; How to Trade in Stocks uses the 1939 steels, explained only after prices were much lower.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q593. How do both books use market leaders to time the turn?

**A:** Reminiscences says the 1916 bull market ended when leaders stopped coming back after reactions; How to Trade in Stocks says to follow the leaders and wait for each group to signal on its own.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q594. How do both books treat group behaviour?

**A:** Reminiscences shows Chester Motors lagging its group as a short signal; How to Trade in Stocks says stocks in a group move together and a signal in one group should wait for confirmation in others.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q595. How do both books use the difficulty of filling orders as a timing signal?

**A:** Reminiscences says having to pay up to build a line confirmed he was right; How to Trade in Stocks says the second five million bushels of wheat were harder to buy than the first, showing a strong market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q596. How do both books test the market's ability to absorb orders?

**A:** Reminiscences describes manipulators watching how stock is absorbed on the way up and down; How to Trade in Stocks shows Livermore selling rye in three 200,000-bushel orders to test buying support.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q597. How do both books reject price level as a timing signal?

**A:** Reminiscences says stocks are never too high to buy or too low to sell; How to Trade in Stocks tells traders to forget a stock's old high and judge it by its current action.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q598. How do both books handle buying on new highs?

**A:** Reminiscences has him waiting for wheat to cross $1.20 before buying; How to Trade in Stocks says he bought as soon as a stock made a new high on its movement after a normal reaction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q599. How do Reminiscences and the Market Key rules describe the end of an uptrend?

**A:** Reminiscences says to sell after a reaction if there is no rally; the Market Key rules say an uptrend is over when a stock fails to carry through its previous Pivotal Point and falls three points below it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q600. How do both books describe a trend turning down?

**A:** Reminiscences says a stock that gradually falls with only small rallies after a long rise has changed its line of least resistance; the Market Key formalises this with Pivotal Points and the three-point rule.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q601. How do both books describe holding through reactions?

**A:** Reminiscences says he could see a setback without being shaken, knowing it was temporary; How to Trade in Stocks says never to fear a normal reaction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q602. How do both books warn against catching every fluctuation?

**A:** Reminiscences says nobody can catch all the fluctuations and trying was fatal to him; How to Trade in Stocks says most speculators are so absorbed in minor swings they miss the big movements.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q603. How do the patient traders Partridge and the "man from the mountains" compare?

**A:** Both held through the whole move. Partridge refused to sell for a reaction because it was a bull market (Reminiscences); the man from the mountains traded rarely on old quotations and let moves complete (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q604. How do bucket-shop margin wipeouts relate to Livermore's later danger signals?

**A:** He saw the bucket shop's automatic closing as an ideal stop-loss (Reminiscences); in 1940 his danger signals served the same purpose — prompt exits before losses grew.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q605. How consistent was Livermore's rule against averaging losses?

**A:** Very. Reminiscences calls averaging a losing game one of the greatest blunders; How to Trade in Stocks says to take the first small loss and never average losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q606. How did Livermore's exit errors in Reminiscences become rules in 1940?

**A:** In Reminiscences he admits selling profitable wheat while keeping losing cotton; by 1940 he states flatly that a small loss should be taken at once.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q607. How do both books treat a first purchase that shows no profit?

**A:** Reminiscences says not to add and to take it as a sign the time is not ripe; How to Trade in Stocks says to conclude the time was not ripe, close out, and re-enter later.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q608. How do both books size the first part of a position?

**A:** Reminiscences suggests starting with one-fifth of the full line; How to Trade in Stocks says to buy part and add only as the market advances.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q609. How do both books describe being right too early?

**A:** Reminiscences says early selling in the 1906–07 bear market cost him on rallies; How to Trade in Stocks says acting on an opinion too soon wears a trader down until he is out when the real move comes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q610. How do both books describe the market anticipating events?

**A:** Reminiscences says the market moves six to nine months ahead of conditions; How to Trade in Stocks defines speculation as anticipating coming movements.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q611. How do Reminiscences and Wyckoff agree on why traders fail?

**A:** Reminiscences says intelligent men lose because they cannot sit tight; Wyckoff quotes Livermore that most people fail because they have no patience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience & waiting for the right moment

### Q612. How do Reminiscences and Wyckoff agree on stocks that "do not act right"?

**A:** Reminiscences says to get out when the tape signals danger; Wyckoff reports he closed any trade that did not act right regardless of its small profit or loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Danger signals, stops & exits

### Q613. How does Wyckoff's observation about the public's profits and losses echo Reminiscences?

**A:** Wyckoff reports the public takes small profits and big losses; Reminiscences explains why — fear makes people sell winners too soon and hope makes them hold losers.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Danger signals, stops & exits

### Q614. How do How to Trade in Stocks and Wyckoff agree on news?

**A:** The 1940 book says the reasons for price moves usually become public too late; Wyckoff quoted him that the real news is not in the headlines.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* News, reasons & speed of action

### Q615. How do How to Trade in Stocks and Wyckoff agree on what success requires?

**A:** Both stress study and patience: the 1940 book says speculation is no game for the get-rich-quick, and Wyckoff quotes him naming knowledge and patience as the essentials.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W ; Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience & waiting for the right moment

### Q616. How do Reminiscences and Wikipedia describe Livermore's turn in the 1907 panic?

**A:** Reminiscences describes his first planned campaign ending in a turn from bear to bull at the panic's height; Wikipedia says he stopped selling at Morgan's request and profited from the rebound.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Tops, bottoms & trend reversals

### Q617. How do Reminiscences and TIME describe Livermore's 1915–1917 results?

**A:** Reminiscences says after starting right he did so well you would not believe it was the same man; TIME puts his two-year profit at roughly $5,000,000.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Sitting tight & letting the move run

### Q618. How do Reminiscences and TIME describe the lean years before 1915?

**A:** Reminiscences describes waiting for a market to come back on; TIME says the 1911–14 market could not make up its mind, which meant starvation for him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience & waiting for the right moment

### Q619. How do How to Trade in Stocks and TIME describe the 1925 grain campaign?

**A:** The 1940 book tells of buying wheat in five-million-bushel lots, the lagging rye warning and the short below $2.00; TIME summarises buying in 5,000,000-bushel lots, turning bear at the top and shorting 50,000,000 bushels.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W ; TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Tops, bottoms & trend reversals

### Q620. How does a 1925 rumour echo Livermore's 1940 account of removing a ticker?

**A:** TIME reported in 1925 that he had removed all tickers from his office; in How to Trade in Stocks he describes removing the cotton ticker to stop himself trading.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W ; TIME, "Business: Nevermore?" (June 1, 1925). https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Patience & waiting for the right moment

### Q621. How did Livermore use distance from the market to protect his timing?

**A:** In 1915 he stayed away from his broker's office for six weeks (Reminiscences); in 1940 he held up the man from the mountains, who traded on three-day-old quotations, as a model.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q622. How do both books describe studying mistakes for their timing?

**A:** Reminiscences says he could spot the exact time and place of his 1908 error; How to Trade in Stocks says to study the record after a loss to find the cause.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q623. How do the 1907 and 1924–25 campaigns compare as planned timing?

**A:** Both were deliberately planned: 1907 was his first campaign built on a clear-cut plan (Reminiscences), and the wheat campaign was his example of biding his time for the psychological moment (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q624. How do both books describe using leaders to spot a reversal?

**A:** In 1916, leaders failing to recover signalled the end (Reminiscences); in 1925, rye failing to lead wheat signalled trouble (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q625. How does the line of least resistance relate to the Market Key?

**A:** The line of least resistance is the idea that prices move where it is easiest; the Market Key is a record that shows, through trend columns and Pivotal Points, which way that line currently runs.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q626. How does Livermore's test order relate to the Pivotal Point?

**A:** Both test the market before full commitment: the test order checks whether the first purchase shows a profit; the Pivotal Point checks whether price follows through after crossing a key level.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q627. How do both books compare reading the market to medicine?

**A:** Reminiscences likens market behaviour to a patient's pulse and temperature; How to Trade in Stocks says stocks have characters whose normal and abnormal behaviour a trader learns to read.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q628. How did Livermore's view of Keene match his own 1940 rule?

**A:** He admired Keene for not arguing with the tape (Reminiscences), and in 1940 he wrote that markets are never wrong while opinions often are.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q629. How do the two books describe acting on the tape's warning?

**A:** Reminiscences says listen for the tape to say "Get out!" rather than wait for a legal brief; How to Trade in Stocks says honour the danger signal and step aside.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q630. How do both books treat the end of a move?

**A:** Reminiscences warns against trying to catch the last eighth; How to Trade in Stocks notes that a large part of a move often comes in the final forty-eight hours. Together they say stay for the move but don't try to sell the exact top.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q631. How does the Rothschild recipe relate to "the most expensive eighths"?

**A:** Both reject chasing extremes: Rothschild never bought at the bottom and always sold too soon (Ch. XVI), and Livermore said the first and last eighths are the most expensive in the world (Ch. V).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q632. How does boom psychology in Chapter XXI relate to the plain sucker of Chapter V?

**A:** The plain sucker buys blindly because he hopes blindly (Ch. V); in booms the top is never in sight when vision is clouded by hope (Ch. XXI). Both miss the top because hope blinds timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q633. How did premature bearishness recur in Livermore's career?

**A:** In 1901 he sold short before the boom ended and lost each time (Ch. III); in 1906–07 he sold too early and was cleaned out before the decline came (Ch. VIII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q634. How do the 1908 cotton exit and Keene's methods both show selling into demand?

**A:** Livermore unloaded July cotton into a buying rush set off by a newspaper article (Ch. XI); Keene distributed stock by creating activity that drew buyers (Ch. XX).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q635. How do Chapters XIV and XXII describe selling large lines?

**A:** A huge short line can't be covered without moving the price (Ch. XIV); a big long line can be sold on the way down to buyers anchored to the old high (Ch. XXII).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q636. How did Livermore's testing of his timing change from youth to 1940?

**A:** As a boy he tested predictions in a notebook against the tape (Reminiscences); in 1940 he said he first recorded fictitious trades in a little book before trading real money (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q637. How do "out of season" trading and the 1940 call for entry rules relate?

**A:** In Reminiscences he lost by trading when his system gave no signal; in How to Trade in Stocks he insists on rules that say when to make the first commitment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q638. How do the elder-statesmen story and the wheat exit show the same error?

**A:** In both he took an early profit for fear of losing it and watched the market go much higher — in a bull market of the 1900s (Reminiscences) and in wheat in the 1920s (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q639. How do Livermore's 1915 self-exile and the man from the mountains compare?

**A:** Both used distance to protect timing: Livermore stayed away from his broker's office (Reminiscences), and the man from the mountains used three-day-old quotations (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q640. How do "acting right" and "showing a profit from the start" relate?

**A:** Reminiscences says he committed heavily when a stock did act right; How to Trade in Stocks says the real money comes from commitments that show a profit right from the start. Both make the market's response the test.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q641. How do both books treat holding a falling stock?

**A:** Reminiscences says a persistent decline means something is wrong; How to Trade in Stocks warns against letting a losing speculation become an investment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q642. How do both books explain why traders hesitate to exit?

**A:** Reminiscences says hope keeps traders in losing positions; How to Trade in Stocks says something inside them stops them mustering the courage to close out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q643. How did Livermore treat being "right but early" in both books?

**A:** In coffee he believed he was right but early and gave the trade more time with later contracts (Reminiscences); in 1940 he said a trade that does not act as expected means the time is not ripe — close out and re-enter later.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q644. How do the Anaconda false rally and the 1940 advice on being wrong compare?

**A:** In Reminiscences he sold Anaconda at a pre-set level without argument; in How to Trade in Stocks he says to clear out the moment you know you are wrong and wait for the next opportunity.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q645. How do both books warn about anchoring to a past high?

**A:** Reminiscences notes buyers who think a stock is cheap well below its recent top; How to Trade in Stocks tells traders to forget the old high.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q646. How do both books explain why news can fail to move prices?

**A:** Reminiscences says the public's response depends on the prevailing state of the market; How to Trade in Stocks says news may be ignored if the market is overbought or oversold.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q647. How do the books agree on how many good opportunities exist?

**A:** Reminiscences says no one can have adequate reasons to trade every day; How to Trade in Stocks suggests four or five commitments a year.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q648. How do Livermore's two descriptions of overnight thinking before a turn compare?

**A:** Reminiscences says his subconscious worked overnight before he sold near a top; How to Trade in Stocks describes waking at night thinking about the market before sudden turns.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q649. How do the 1916 and 1929 campaigns compare in Livermore's handling of shorts?

**A:** In 1916 he built a moderate short over a month as the turn developed (Reminiscences); in 1929 Wikipedia says he held shorts through more than $6 million in paper losses until the crash.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Sitting tight & letting the move run

### Q650. How does Keene's refusal to argue with the tape relate to the Market Key?

**A:** Livermore admired Keene for not arguing with the tape (Reminiscences); the Market Key is a way of recording the tape's verdict so it cannot be argued with (How to Trade in Stocks).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Waiting and entry

### Q651. A stock you are bullish on has traded in a narrow range for weeks. What would Livermore do?

**A:** Wait. In a narrow market he did not try to anticipate which way it would break; he waited until the price showed by its action which way the line of least resistance ran.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q652. You have a strong opinion that a stock will rise, but it has not started moving. Should you buy now, by Livermore's rules?

**A:** No. He advised not being too anxious to get in — wait and watch until the market's own action confirms the opinion.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q653. A stock breaks out above the top of its trading range on strong activity. How would Livermore read it?

**A:** As the line of least resistance declaring itself upward. The breakout, not the earlier forecast, is the signal to begin buying.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q654. A friend says a stock at 114 is a better buy than waiting for it to clear 120. What would Livermore answer?

**A:** That at 114 you don't yet know it is going up. He told a friend the same about wheat — confirmation first, commitment second, even at a higher price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q655. A stock in an uptrend has had a normal reaction and just made a new high for the move. What did Livermore do in that situation?

**A:** Buy. His 1940 rule was to buy as soon as a stock made a new high on its movement after a normal reaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q656. A stock in an uptrend has pulled back several points. Would Livermore buy the dip?

**A:** No. He did not buy on reactions; he waited for the stock to resume the trend with a new high before buying.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q657. A stock in a downtrend has rallied a few points. Would Livermore short the rally?

**A:** No. He did not sell short on rallies; he waited for the stock to resume its decline with a new low.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q658. A stock is approaching 100 for the first time ever. How would Livermore approach it?

**A:** As a likely Pivotal Point. He would watch closely and act when the price crossed and followed through, as he did with Anaconda at 100 and 200 and Bethlehem Steel near 100.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q659. A stock crosses a Pivotal Point and keeps climbing quickly. What does that tell a Livermore trader?

**A:** That the move has vitality and the commitment is right from the start. The profit cushion lets him sit through later reactions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q660. A stock crosses a Pivotal Point but then stalls and drifts back. What would Livermore do?

**A:** Get out. Lack of follow-through after crossing was his warning, as at Anaconda above 300, and he found it easy to turn around and exit.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q661. You missed the entry because you waited for confirmation and the stock is now several points higher. Should you be upset, by Livermore's view?

**A:** No. He said not to be aggravated at missing the lower price, because buying earlier might have meant tiring of the wait and being out when the real move began.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q662. You have just come back from a string of losses and need your next trade to work. How would Livermore time it?

**A:** With extra patience. In 1915, needing to win his first trade, he stayed away from his broker and waited for Bethlehem Steel to confirm by crossing 100.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q663. You feel tempted to trade just because you have money available. What did Livermore do about that temptation?

**A:** He removed it. In 1915 he stayed away from his broker's office for six weeks so he would not trade at the wrong time or in the wrong stock.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q664. You have made a dozen trades this month. How does that compare with Livermore's timing ideal?

**A:** It is far more than he thought justified. He believed a trader should commit only a few times a year — possibly four or five.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q665. You feel you should always have a position open. What would Livermore call that attitude?

**A:** The mark of the "Wall Street fool," who thinks he must trade all the time even though no one has good reasons to trade every day.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q666. The market has been quiet and nothing in your records signals a trade. What would Livermore do?

**A:** Nothing. He saw quiet periods as the market shaping itself for the next big movement — a time to wait, not to force trades.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q667. Your method gives no signal today, but you feel like trading anyway. What did Livermore call this?

**A:** Trading "out of season" — playing when the system gives no reason, hoping to win instead of knowing you should. He blamed it for his first big losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q668. You have an unexplained but strong feeling to sell a stock short in a bull market. How did Livermore handle a similar feeling in 1906?

**A:** He acted on it in Union Pacific and kept selling despite a friend's doubts. He later treated such feelings as experience working beneath the surface, though he preferred clear signals.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q669. You keep sleeping badly while holding a large winning position after a long advance. What did Livermore learn from similar nights?

**A:** That such uneasiness often came just before a sudden turn. He admitted he benefited greatly when he heeded it and lightened his position.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q670. A stock has just made a new all-time high and many people say it is too expensive. How would Livermore view it?

**A:** As a possible buy, not a reason for caution. He said timid people don't like buying at a record price, while his experience showed stocks crossing new levels tended to keep going.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q671. A stock looks cheap because it has fallen a long way. Is that a reason to buy, by Livermore's rules?

**A:** No. He said buying because a stock looks cheap has cost speculators millions. Price alone does not set the line of least resistance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q672. A stock looks expensive after a big rise. Is that a reason to sell it short, by Livermore's rules?

**A:** No. He said stocks are never too high to buy or too low to sell; selling because something looks dear is as costly as buying because it looks cheap.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q673. Two stocks rally on the first day of a bull move, but only one is acting strongly. Where would Livermore commit?

**A:** In the strong one. He bought 20,000 shares of U.S. Steel because it "did act right," while Utah Copper's poor action made him cautious.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q674. A stock meets heavy selling but recovers almost at once to a new high. What did that signal to Livermore?

**A:** Genuine underlying demand. He read a brief reaction followed by an instant new high as strength.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q675. One stock in a strong group is falling behind the others. What would Livermore suspect?

**A:** That something may be wrong with it. Stocks in a group tend to move together, and when Chester Motors lagged its group he sold it short.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q676. You are convinced a bear market is beginning, but prices are still rallying. Should you sell in bulk now?

**A:** Not yet, by Livermore's lesson. Even when correctly bearish early, he found it wise not to sell in bulk until there was no danger of "the engine back-firing."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q677. You see the first signs that a bull market is ending. How much should you commit to the short side?

**A:** Only a moderate amount at first. In 1916 he built his short gradually over about a month, because the tape showed only patrols of the bear army.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q678. One industry group has clearly topped, but others are still rising. Should you short the whole market?

**A:** No. Livermore lost money in the late 1920s doing exactly that. He advised acting on the group that has signalled and waiting for the others to give their own signals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q679. It is spring and the public is buying enthusiastically. Is it a good time to start selling short?

**A:** Livermore would recall Cammack's warning: "Don't sell stocks when the sap is running up the trees." Selling into seasonal public optimism is fighting the current.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q680. Business news is still good, but the stock market has been falling for months. How would Livermore interpret that?

**A:** That the market may be looking ahead. He said the market moves six to nine months ahead of actual conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q681. Bullish news is released but the stock barely moves. What would Livermore make of that?

**A:** That the market may be overbought and the news already discounted. He warned that after a long trend, news can be ignored, so the market's reaction matters more than the news itself.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q682. Important news comes out overnight. How likely is it to help a position traded along the line of least resistance?

**A:** Likely. Livermore noticed that overnight news is usually in harmony with the line of least resistance when you are trading with it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q683. A stock is weak and nobody can explain why. Should you wait for an explanation before acting?

**A:** No. Livermore said that waiting for a good reason lets the time for action escape. The 1939 steels fell for months before the reason became public.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q684. You want to understand why a stock is rising before you buy it. What did Livermore say about that?

**A:** That the reason can wait. The tape does not explain itself, and by the time the cause is known the best timing may have passed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q685. You need money for a bill due next month and plan to trade to pay it. How would Livermore view this?

**A:** As one of the most prolific sources of loss. A trader with a deadline cannot wait for the market and ends up gambling instead of timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q686. A charismatic expert urges you to take the opposite side from your own reading. What did Livermore learn from Percy Thomas?

**A:** That following a magnetic personality against your own judgment can put you in at the wrong time. His own bearish reading had been right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q687. Someone gives you a tip to buy a stock today. How does that fit Livermore's timing ideas?

**A:** Poorly. A tip makes you depend on someone else for the entry and the exit. He showed how a tip put Mrs. Livingston into Borneo Tin while he was selling it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q688. You buy on a friend's tip. Who will tell you when to sell?

**A:** That is Livermore's objection: if you buy on Smith's tip, you must sell on Smith's tip, and if Smith is away when it is time to sell, you are stranded.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q689. You have been waiting days for a setup and feel the urge to "do something." What did Livermore admit about that urge?

**A:** That even he sometimes let impatience outmanoeuvre his judgment, and that it was always costly. The answer is to keep waiting for the signal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q690. While waiting for a Pivotal Point, you are tempted to take small trades in the meantime. What happened when Livermore did that?

**A:** He lost money. He said every time he lost patience and "fiddled around" for easy profits before a Pivotal Point, he lost.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Building and adding to a position

### Q691. You want to own 1,000 shares eventually. How would Livermore start?

**A:** With about one-fifth of the line, and only add if that first part shows a profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q692. Your first purchase is showing a small loss. Should you buy more to lower your average price?

**A:** No. Livermore would not add unless the first purchase showed a profit, and he never bought long stock on a scale down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q693. Your first purchase is showing a profit and the stock is still acting right. What is the next step under Livermore's method?

**A:** Add, at a higher price than the first purchase, continuing to build on a rising scale as the market confirms you.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q694. You are tempted to buy your entire position at one price because you are sure. What did Livermore say about that?

**A:** That buying a whole line at almost one price is wrong and dangerous. Buy part, and add only as the market advances.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q695. You are building a short position. In what order should the sales be made under Livermore's rule?

**A:** Sell part, then sell more only if the price declines, each sale lower than the last — the reverse of buying on a rising scale.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q696. Your second purchase was much harder to fill than the first and you had to pay up. Is that bad news?

**A:** No. Livermore took it as confirmation. Having to pay up as a stock rose showed real demand, and he never wanted to buy too cheaply or too easily.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q697. After exiting too early, the stock has run higher and you want back in. How did Livermore handle the same problem in wheat?

**A:** He re-entered at a higher price, at first with only half his original position, and then stayed with it until the danger signal came.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q698. You want to pyramid a winning position aggressively. What caution did Livermore give?

**A:** That pyramiding can make big money but is dangerous without judgment and confirmation. Each addition should follow proof that the trade is right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q699. A partial position has not moved for a while and shows no profit. What does Livermore's rule say?

**A:** Do not add. A first part that shows no profit means you have begun wrong, and there is no profit in being wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q700. You are only moderately confident a trend has turned. How should that affect position size?

**A:** Keep it moderate. Livermore carried a modest short line in 1916 because the market was not yet definitely bearish, increasing only as the turn was confirmed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q701. You are moderately bearish but not certain. What size did Livermore take in a similar spot at Williamson's?

**A:** A moderate short line. He was bearish "but not violently or insanely bearish," so he did not commit fully.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q702. You took small losses on two attempts at a Pivotal Point. Should you try again the next time the price reaches it?

**A:** Yes, by Livermore's rule. Re-entering whenever the Pivotal Point is reached, even after one or two small losses, ensures you are in when the real move comes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q703. Your account is too small to absorb even a couple of test losses. How would that affect your timing, by Livermore's view?

**A:** Badly. He said adequate capital matters because it allows a dispassionate attitude — being able to afford a few small losses while testing the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q704. You expect a very large move. What did Livermore say is needed to profit fully from a big swing?

**A:** A big line — and to carry a big line, a big balance at the broker's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Holding the position

### Q705. Your stock is up nicely and then has a normal pullback of a couple of points. What would Livermore do?

**A:** Hold. He said never to fear a normal reaction, which is part of how a trending stock moves.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q706. You are sitting on a good profit in a bull market and are tempted to sell and buy back on a reaction. What did Livermore learn from doing this?

**A:** That the reaction may never come. He did it on the "elder statesmen's" advice and watched the stock rise ten more points while he held only a four-point profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q707. You want to lock in a small profit because the market might take it back. What would old Partridge say?

**A:** "You know, it's a bull market!" — selling would mean losing your position, and the big swing is where the big money is.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q708. Your position shows a profit and keeps acting right. Should you hurry to take it?

**A:** No. Livermore said a profit proves you are right; there is no reason to hurry to take it while the trade is acting right.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q709. You feel afraid that tomorrow will wipe out today's profit. What did Livermore say that fear does?

**A:** It makes you get out too soon. He said the trader must reverse his instincts and hope that a profit will become a big profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q710. You were right about the market but sold early and made little. How did Livermore explain the same experience?

**A:** He said being right is no trick; many early bulls and bears are right. The money comes only to those who can be right and sit tight.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q711. A big move has run for weeks and you are tempted to sell because it has gone "far enough." What did Livermore note about the final stage of moves?

**A:** That a large part of an important move often occurs in the final forty-eight hours. Selling on a feeling that it has gone far enough can miss much of the profit.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q712. You are holding a winning position calmly but have stopped watching it closely. What would Livermore warn?

**A:** Don't let the stock go stale on you. Patience must not become complacency; stay alert for the danger signal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q713. You want to hold a position for the whole move without being shaken out by daily noise. What model did Livermore offer?

**A:** The man from the mountains, who traded on three-day-old quotations and gave real movements the time they needed to complete.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q714. Insiders are pushing a stock up against your short position. What did Livermore do in Tropical Trading?

**A:** He stood pat because he knew his position was sound, and the stock declined after the insiders' rally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q715. Your short position is showing a big paper loss but conditions still point down. What did Livermore do in 1929?

**A:** He held. By spring 1929 he was down more than $6 million on paper but kept his shorts until the crash, according to Wikipedia.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Sitting tight & letting the move run

### Q716. How should you feel during reactions in a position you have correctly timed, according to Livermore?

**A:** Calm. Once he learned to sit tight he could wait without a twinge of impatience and see a setback without being shaken.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q717. The market has been generous to you on the long side for months. Is that a reason to stay long?

**A:** No. Livermore said past generosity from one side is no reason to stay there once you receive the warning to get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q718. You have been right on the trend for a year but your profits are small. What would Livermore check first?

**A:** Whether you have been staying in long enough. He found he was often 100 per cent right on the trend but not making the money his rightness entitled him to.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Exits and danger signals

### Q719. A stock that has been rising steadily drops six points in one day, something it has never done before. What would Livermore do?

**A:** Treat it as a danger signal and step aside. An abnormal move the stock had not made before was, in his view, a warning that must not be ignored.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q720. You see a danger signal but the stock bounces the next morning. Should you cancel your plan to sell?

**A:** Livermore warned against exactly this: traders promise to sell on the next rally, then forget when the market seems fine again, and get caught in the real decline.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q721. You exited on a danger signal and the stock later resumed its uptrend. Was the exit a mistake by Livermore's standards?

**A:** Not necessarily. His express-train image says step off the track when danger comes and get back on after it passes. No signal is 100% right, but heeding them pays over time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q722. A new purchase shows a small loss and you think it is just a temporary dip. What would Livermore advise?

**A:** Fear the loss, not hope it away. He said traders dismiss small losses as temporary exactly when they should protect themselves by selling.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q723. You realise your trade is wrong. What is the sequence Livermore recommended?

**A:** Clear out, take the loss, try to keep smiling, study the record to find the cause, and wait for the next big opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q724. You hold one winning and one losing position and need to cut one. Which would Livermore cut?

**A:** The loser. He admitted the error of selling his profitable wheat while keeping his losing cotton — the reverse of correct timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q725. Your stock is falling and you are thinking of buying more to average down. What did Livermore call that?

**A:** One of the greatest speculative blunders — averaging a losing game.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q726. You want to sell but are waiting for a slightly better price with a limit order. What would Livermore say?

**A:** When you want to get out, get out. Had he used a limit on Anaconda, he said, he would never have got out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q727. Before buying, you want a rule for when the trade is wrong. How did Livermore set one for Anaconda?

**A:** He fixed a price in advance: if the stock fell back to it, the rally was false. When it did, he sold everything without arguing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q728. The tape shows a warning but gives no explanation. Should you wait for more evidence?

**A:** No. Livermore said the tape owes you only a signal; listen for it to say "Get out!" and don't wait for a legal brief.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q729. You are buying a stock but it fails to respond to the buying. What did Livermore treat that as?

**A:** A signal to sell. He said when a stock fails to respond adequately to buying, you need no better tip.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q730. A stock that insiders usually support is falling and no support appears. What did Livermore make of that?

**A:** He said the absence of inside support is generally a pretty good bear tip.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q731. You hold a stock that keeps falling and people blame "bear raids." How would Livermore read it?

**A:** As a sign something is genuinely wrong. He said an unjustified decline cannot last, so a persistent decline signals a real problem.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q732. You want a simple trailing stop for a position you are adding to. What did Livermore describe one trader doing?

**A:** Placing a stop one point below the price of his last purchase and moving it up as the price rose.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q733. Your trade is not acting the way you expected but is close to breakeven. What did Wyckoff report Livermore did in that case?

**A:** Closed it, regardless of its small profit or loss.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Danger signals, stops & exits

### Q734. A stock you bought as a trade has gone against you and you are tempted to call it a long-term investment. What did Livermore say?

**A:** Never let a speculation turn into an investment. That is how investors end up taking tremendous losses.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q735. You see clear danger ahead but feel foolish selling. What image did Livermore use?

**A:** A train coming at sixty miles an hour: he would simply sidestep it, without patting himself on the back for being wise.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q736. You know you should close a losing trade but keep hesitating. What did Livermore say happens during hesitation?

**A:** The market moves many points against you. Something inside keeps people from mustering the courage to act.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q737. You want a stop-loss that removes all chance of hesitation. What did Livermore admire about bucket-shop margins?

**A:** That they closed the trade automatically when the margin ran out — you could not lose more than you put up and there was no delay.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q738. You want to prepare for a rare, extreme move against your position. Is that worth the effort, according to Livermore?

**A:** Yes. Extreme moves are rare, but they are exactly the ones that cause disaster if you have not guarded against them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Tops, bottoms and reversals

### Q739. A stock has made a big run and you want to sell exactly at the top. What did Livermore advise?

**A:** Don't try. Never try to sell at the top; sell after a reaction if there is no rally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q740. A stock has pulled back from its high and its rally attempt fails. What would Livermore do?

**A:** Sell. A reaction from the top followed by failure to rally was his signal, better than any guess at the top itself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q741. One after another, the leading stocks drop several points from their highs and don't come back. How did Livermore read this in 1916?

**A:** As the end of the bull market. Leaders failing to recover after reactions, for the first time in months, was his warning sign.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q742. The market looks strong overall but some leaders have stopped advancing. What did Livermore do in a similar spot?

**A:** He shorted the stocks that had stopped advancing while keeping longs in those still strong, and turned fully bearish only when the whole market turned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q743. Prices are still high but the market feels different. Can a bull market be over before prices break?

**A:** Yes. Livermore said a market often ceases to be a bull market long before prices generally begin to break.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q744. You are short in a falling market and suddenly there is complete panic and demoralisation. What did Livermore say to do?

**A:** Cover. He said it is wise to cover shorts whenever complete demoralization suddenly develops.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q745. You are short during a severe panic that may be at its peak. What did Livermore do in 1907?

**A:** He covered his shorts and bought at the height of the money panic, profiting from the rebound.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q746. After a long, steady rise, a stock begins to drift lower with only small, short rallies. What does Livermore say has happened?

**A:** The line of least resistance has changed from upward to downward.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q747. You want to buy at the very bottom of a decline. What recipe did Livermore endorse instead?

**A:** Baron Rothschild's: never buy at the bottom and always sell too soon. Livermore said it applied with even greater force to speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q748. You are trying to catch the last fraction of a move before selling. What did Livermore call those fractions?

**A:** "The most expensive eighths in the world." He said giving up the first and last eighth is one of the most helpful things a trader can learn.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q749. A stock is far below its old high and you think it must eventually get back there. How would Livermore view that?

**A:** He would tell you to forget the old high. Nobody can tell how far a falling stock will go; judge it by its current action.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q750. In a boom you keep raising your estimate of how high a stock can go. What did Livermore say about this pattern?

**A:** That the average man thinks 30 is the top, then 50, then 75, and finally stops believing there is a limit. The top is never in sight when hope clouds the view.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q751. The stock that usually leads a group's advance is lagging while the others recover. What did that mean to Livermore in grain?

**A:** That something was wrong. When rye, which always led wheat, lagged badly, he took it as a warning of trouble.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q752. After a natural reaction, a stock rallies but cannot exceed its previous high, then falls three points below its reaction low. What do Livermore's rules say?

**A:** That the upward trend is indicated to be over.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q753. After a natural rally in a downtrend, a stock cannot get below its previous low and then rises three points above its rally high. What do Livermore's rules imply?

**A:** That the downward trend is indicated to be over — the mirror of his rule for the end of an uptrend.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q754. You have been "bullish" for a year and find it hard to accept the market has turned. What did Livermore do to avoid that trap?

**A:** He stopped using bullish and bearish and spoke only of Upward and Downward Trend, which made it easier to accept a reversal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q755. A turn seems to be starting, but only a few stocks show it. How did Livermore describe this stage?

**A:** As seeing only patrols of the bear army — time to get ready, not to plunge.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q756. You profited on the short side in a stock, and now buying in it seems to be changing. Would Livermore stay short on principle?

**A:** No. In Tropical Trading he went long when he saw a shift in buying behaviour, profiting on the rise.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q757. The market looks perfect after a long advance, yet you feel uneasy. What did Livermore's experience suggest?

**A:** That the following day often brought a sudden turn. He learned to stop laughing off such uneasiness near the end of prolonged moves.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

## Part 5 · Applied Timing Scenarios (rules applied to situations) — The Market Key in practice

### Q758. You want to record a stock's price action the way Livermore did. Which columns would you set up?

**A:** Secondary Rally, Natural Rally, Upward Trend, Downward Trend, Natural Reaction and Secondary Reaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q759. A stock in your Upward Trend column falls about six points from its last recorded high. Where does the next price go?

**A:** Into the Natural Reaction column — about six points was Livermore's threshold for recording a natural reaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q760. A stock in your Downward Trend column rises about six points from its last low. Where does the next price go?

**A:** Into the Natural Rally column.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q761. A stock in a Natural Rally exceeds the previous rally Pivotal Point by three points. Where is it recorded?

**A:** In the Upward Trend column, in black ink — the rally has carried through and the uptrend is resumed or confirmed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q762. A stock in a Natural Reaction falls three points below the previous reaction Pivotal Point. Where is it recorded?

**A:** In the Downward Trend column, in red ink — the reaction has carried through and the downtrend is confirmed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q763. A rally starts but does not get above the last Natural Rally price. Which column holds it?

**A:** The Secondary Rally column, so it is not mistaken for a renewed trend.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q764. A reaction occurs but does not fall below the last Natural Reaction price. Which column holds it?

**A:** The Secondary Reaction column.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q765. You are tracking two steel stocks together as a Key Price. How large a move starts a natural reaction?

**A:** About twelve points on the combined price, double the six points used for a single stock.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q766. With a Key Price, how far must the combined price carry beyond a Pivotal Point to confirm a trend?

**A:** About six points, double the three points used for a single stock.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q767. One steel stock breaks out but its sister stock does not. How would Livermore's Key Price treat that?

**A:** With caution. He required two related stocks to confirm, to avoid being caught by a false move in one.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q768. Your records show a run of red entries. What is the market telling you, in Livermore's colour scheme?

**A:** That the stock is in a Downward Trend — red ink was for the Downward Trend column.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q769. Your records show a run of black entries. What does that mean?

**A:** That the stock is in an Upward Trend — black ink was for the Upward Trend column.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q770. Your records signal a trade but you want to hear a reason first. What did Livermore say about that delay?

**A:** That waiting for explanations lets the time for action escape. His method required courage to act promptly when the records say so.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q771. You are tempted to make an exception to your recording rules this once. What did Livermore do?

**A:** He said he never deviated, made no exceptions and made no excuses when results disappointed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q772. Someone offers to keep your price records for you. What would Livermore say?

**A:** Do it yourself. Writing your own figures generates ideas no one else can give you, just as you cannot delegate exercise.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q773. The price is approaching an underlined Pivotal Point in your records. What should you do?

**A:** Watch closely and let the price action at that level decide whether to act.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Large orders and execution

### Q774. You hold a large position and want to sell all of it today. What did Livermore say about the timing of large sales?

**A:** That a big operator cannot sell at will. He must sell when he can, not when he wants to, judging the time by watching and testing the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q775. You have a large long line near the end of a big advance. When is the best moment to sell it?

**A:** When the market is broad and eager enough to absorb it — usually at the end of the move. Livermore sold into a huge market with great power to absorb his selling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q776. You are short a very large position and want to cover. What difficulty did Livermore warn about?

**A:** That even in a bear market a huge line — such as 120,000 shares — cannot always be covered without putting the price up on yourself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q777. An unexpected event suddenly breaks the market while you are short. What did Livermore do?

**A:** He covered at once. A big break brings a big market, letting a large short be turned into real money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q778. A sudden wave of public buying hits a commodity you hold in size. What did Livermore do with July cotton in 1908?

**A:** He unloaded his whole line into the buying rush, which had been set off by a newspaper report.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q779. You need to buy back a short in a market where buying would push the price up. What did Livermore do in the Stratton corn episode?

**A:** He sold oats to create weakness that led other traders to sell corn, then bought the corn they sold to cover his short.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q780. You are unsure whether a market has enough buyers to support it. How did Livermore test this in rye?

**A:** He sold in three separate 200,000-bushel orders and watched how each was absorbed. Poor absorption confirmed weak support.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q781. The market is moving so fast that the ticker is running far behind. What did Livermore learn about trading in that situation?

**A:** That orders based on the printed price can fill at very different prices. On May 9, 1901, he was right about the panic and still lost because of the lagging tape.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q782. You must sell a large block of stock that has already fallen from its high. Who will buy it?

**A:** Livermore found buyers on the way down among people who argue a stock is cheap when it sells well below a recent top — people anchored to the old high.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q783. You are short-term trading during a decline. Why can large sellers find buyers on the way down?

**A:** Because the public is always looking for a rally during a decline, and short covering adds buying. That is how a skilled operator sells size on the way down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q784. You want to trade very large positions in a thin market. What risk did Livermore warn about in 1940?

**A:** That if you are wrong, getting out of a large position in a narrow market can cause a devastating loss.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q785. You are considering trying to corner a stock. What did history teach Livermore about the exit?

**A:** That even legendary operators found it hard to get out of a corner at a profit, and vanity often drove them into such campaigns.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

## Part 5 · Applied Timing Scenarios (rules applied to situations) — News, reasons and conditions

### Q786. A major news event hits the market. Will the public's reaction depend only on the news?

**A:** No. Livermore said the public is never independently responsive to news; its reaction depends on the prevailing state of the market and of other people's minds.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q787. In a bull market a piece of bearish news appears. How did Livermore say the public treats it?

**A:** It is ignored, while bullish news is exaggerated. The prevailing mood filters what people notice.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q788. Reports say crops have been damaged and bulls are excited. What did Livermore observe in such cases?

**A:** That bulls tend to exaggerate local damage. When the full harvest arrives and the damage proves small, they have merely helped the bears.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q789. A newspaper article quotes an unnamed director saying a stock is undervalued. How did Livermore view such statements?

**A:** With suspicion. He believed most anonymous bullish statements conveyed misleading impressions and led the public in at the wrong time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q790. You trade only on what you read in the headlines. What did Livermore tell Wyckoff about that?

**A:** That the real news is not in the headlines — by then the market has usually acted.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* News, reasons & speed of action

### Q791. A stock group is lagging and the reason will only come out later. What happened in Livermore's 1939 steel example?

**A:** The steels lagged for months before the public learned of British and Canadian sales, by which time prices were much lower.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q792. An unexpected event helps your position. Is that pure luck, in Livermore's view?

**A:** Not entirely. He found over thirty years that such accidents usually run along the line of least resistance on which a well-timed position is based.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q793. You bet on a specific outside event, such as a peace announcement, to move a market. What happened when Livermore did this in cotton?

**A:** The bet failed. His positions aligned with the line of least resistance benefited from the surprise, but the cotton bet on President Wilson's peace efforts did not.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q794. An unforeseeable event ruins a well-planned trade. How did Livermore say to take it?

**A:** Without bitterness — no more vindictively than an inconveniently timed storm. What one cannot foresee one can bear undisturbed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q795. A major war breaks out. Does that override the market's trend, according to Livermore?

**A:** Not if conditions say otherwise. He argued even a world war cannot stop a bull market when conditions are bullish, or a bear market when they are bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q796. A favourite stock keeps rising while general conditions point down. What did Livermore do with Reading?

**A:** He treated its strength as an insult to his "allies," general conditions, and concluded the answer was to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q797. Companies are advertising heavily to sell new securities. What did Livermore read into similar advertising in 1906–07?

**A:** Money scarcity and financial strain — a harbinger of decline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q798. How should you decide whether to be long or short overall, in Livermore's simplest terms?

**A:** Be bullish in a bull market and bearish in a bear market — which first requires knowing which kind of market you are in.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q799. People blame a falling market on a bear raid. Will the decline reverse once the raid stops?

**A:** Livermore did not think so. No manipulation can put stocks down and keep them down; declines last because of real conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q800. A sound stock is being sold heavily by a bear. What did Livermore say will happen if the stock is undervalued?

**A:** It will attract buying that checks the fall. A bear can make big money only when a stock is too high.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q801. You notice a powerful force pushing a stock higher but cannot identify the cause. Does it matter, according to Livermore?

**A:** No. He said there is an irresistible force behind major moves, and that is all one needs to know. Curiosity about causes can cloud the mind.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Psychology of timing

### Q802. You have entered and exited the same trade several times in frustration. What did Livermore's cotton blunder show about this pattern?

**A:** That repeated early entries, each sold in disgust at the low of a reaction, can lose money on a move you correctly foresaw. He lost nearly $200,000 that way in six weeks.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q803. You are angry at the market after a string of losses. What did Livermore say about that anger?

**A:** That becoming angry and disgusted with the market over your own bad judgment is inconsistent with good speculation. The fault was impatience, not the market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q804. You have just removed a market from your screen in disgust. What lesson did Livermore draw from removing the cotton ticker?

**A:** That doing so in anger can take you out of the move just before it starts. Cotton began rising two days later.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q805. You want to double your account in a few weeks. What did Livermore call that urge?

**A:** A major mistake of all speculators — trying to get rich too fast, aiming for 500% in months instead of years.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q806. You have just closed a big winning trade. What did Livermore advise doing with the profit?

**A:** Withdraw half and put it in a safe deposit box, because the only money speculators ever take out of Wall Street is what they withdraw after winning.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q807. Your broker calls often with trade ideas. Why might that hurt your timing, in Livermore's view?

**A:** Because brokers earn commissions only when you trade and often encourage overtrading, pulling you into the market at the wrong times.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q808. After a major loss you are tempted to trade large immediately to win it back. What did Livermore's experience suggest?

**A:** That rebuilding takes time and judgment. He feared he had lost his sense of proportion after 1908, and his recovery took years.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q809. You find yourself checking prices constantly. What did Livermore say about that habit?

**A:** That speculation is far too exciting for most people, who haunt brokerage offices and talk markets everywhere, and so miss the big moves while watching small ones.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q810. You keep having opinions about where the market will go next week. How much weight did Livermore give opinions?

**A:** Little, until the market confirms them. He said markets are never wrong but opinions often are.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q811. Who is the main obstacle to good timing, according to Livermore?

**A:** The trader himself. He said the speculator's chief enemies are always boring from within — hope, fear and impatience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q812. You lack confidence to hold a winning trade. What did Livermore say gives that confidence?

**A:** An early entry at the Pivotal Point. The resulting profit cushion supplies the courage and patience to sit through minor reactions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q813. You are bored waiting for a long move to develop. What did Livermore say happens to traders who lose patience?

**A:** They beat themselves. They see clearly but become impatient or doubtful when the market takes its time, and get out before the move pays.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q814. What did Livermore tell Wyckoff matters most after knowledge?

**A:** Patience — which in the long run counts more than any other element except knowledge.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience & waiting for the right moment

### Q815. You keep trading the same market after a series of losses because you are sure you are right. What would Livermore suggest?

**A:** Step back and wait for the psychological moment price-wise. Being sure of the direction is not enough; you must also wait for the market to start the move.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Frequently asked timing questions

### Q816. Did Livermore buy the dips?

**A:** No. In his 1940 book he said he never bought on reactions; he bought when a stock made a new high on its movement after a normal reaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q817. Did Livermore sell short into rallies?

**A:** No. He said he never sold short on rallies; he followed the trend his records signalled.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q818. Did Livermore day-trade?

**A:** Not in his mature method. He came to believe a trader should commit only a few times a year and that daily traders miss the big moves; his bucket-shop youth had been the opposite.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q819. How long did Livermore typically hold a winning position?

**A:** Until the move was complete or a danger signal appeared. He said real movements do not end the day they start and take time to complete.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q820. Did Livermore buy his whole position at once?

**A:** No. He bought part first and added only if it showed a profit, building on a rising scale.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q821. Did Livermore average down?

**A:** No. He never bought long stock on a scale down and called averaging a losing game one of the greatest blunders.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q822. Did Livermore use stop-losses?

**A:** He relied on prompt exits when a trade went wrong and described a speculator who kept a stop one point below his last purchase. In 1940 he stressed taking the first small loss and honouring danger signals.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q823. How large a loss was Livermore willing to accept?

**A:** A small one. He said to take the first small loss rather than hope it recovers, and to close out when a stock failed to act as anticipated.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q824. Did Livermore use limit orders to get out?

**A:** No. He said that had he limited his selling price on Anaconda he would never have got out: when you want to get out, get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q825. Did Livermore try to pick tops and bottoms?

**A:** No. He called the first and last eighths the most expensive in the world and advised selling after a reaction fails to rally rather than at the top.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q826. Did Livermore buy stocks at all-time highs?

**A:** Yes. He bought new highs after normal reactions and noted that stocks crossing 100, 200 or 300 for the first time tended to keep going.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q827. Did Livermore use charts?

**A:** Not by preference. Charts never appealed to him; he kept written price records with the time element instead.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q828. What was Livermore's main entry signal in 1940?

**A:** The Pivotal Point: he waited for the market to reach it, acted when price carried through, and watched for follow-through.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q829. What was Livermore's main exit signal?

**A:** The danger signal — abnormal behaviour such as an unusually large one-day drop — along with failure to follow through at a Pivotal Point.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q830. How often did Livermore think a trader should trade?

**A:** Only a few times a year — possibly four or five commitments.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q831. What did Livermore do when the market had no clear direction?

**A:** He waited. In a narrow market he did not anticipate; he let the market show the line of least resistance first.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q832. Did Livermore trade against the main trend?

**A:** He learned not to. He concluded the obvious thing was to be bullish in a bull market and bearish in a bear market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q833. Did Livermore switch from long to short?

**A:** Yes. He said a man need not marry one side, and in 1916 and 1925 he turned from bull to bear when the market turned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q834. Did Livermore prefer fast or slow markets?

**A:** Fast. He said whatever moves fast appeals to him, though he had learned patience and how to sit tight.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q835. Did Livermore ever buy too early?

**A:** Yes, often. His cotton blunder — five early entries in six weeks — is his own example, and he said learning to begin at the right time cost him hundreds of thousands.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q836. Did Livermore ever sell short too early?

**A:** Yes. In 1901 and again in 1906–07 he sold before the bear market was established and lost on rallies before the decline came.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q837. Did Livermore ever exit too early?

**A:** Yes. He sold wheat at about a 25-cent profit and watched it go much higher, then had to re-enter at a higher price.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q838. Did Livermore rely on intuition to time exits?

**A:** Partly, but he insisted it was experience, not instinct — like a physician's diagnosis. In 1940 he said he preferred the cold formula but benefited from heeding strong uneasiness.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q839. How did Livermore know a bull market was ending?

**A:** Leaders reacted several points from their tops and did not come back; the market stopped being a bull market before prices broke generally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q840. Did Livermore think current economic news was a good timing guide?

**A:** No. He said the market moves six to nine months ahead of actual conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q841. What did Livermore think was the basis of timing?

**A:** A definite basis for anticipating coming movements: his records of price combined with the time element, and the market's own confirmation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q842. What did Livermore do after a big winning trade?

**A:** He advised withdrawing half the profit; TIME also reports he went on vacation after pushing Mexican Petroleum up 75 points.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q843. What did Livermore consider the key ingredients of good timing?

**A:** Knowledge and patience, according to his remarks to Wyckoff.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based series first published in The Magazine of Wall Street, 1920s; read in the e-book edition *Reminiscences of a Stock Operator: and The Investment Strategies of Jesse Livermore*). https://www.goodreads.com/book/show/15895233  
*Theme:* Patience & waiting for the right moment

### Q844. What did Livermore say made him the most money?

**A:** Sitting tight — not his thinking.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q845. Did Livermore trade many stocks at once?

**A:** He advised following the leaders and acting group by group, and admitted losing money when he tried to be active across the whole market at once.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q846. What price threshold did Livermore use to separate minor swings from meaningful reactions?

**A:** About six points for a single stock in his Market Key, with about three points to confirm a trend through a Pivotal Point.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q847. Did Livermore ever test the market before committing?

**A:** Yes. He sold rye in three 200,000-bushel orders to test support before acting in wheat, and in Reminiscences he used small first purchases as tests.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q848. What did Livermore do while waiting for a setup?

**A:** He watched without trading. In 1915 he stayed away from his broker's office for six weeks and simply read the tape.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q849. What happened when Livermore was patient enough to wait for Pivotal Points?

**A:** He said he always made money whenever he had the patience to wait.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q850. How did Livermore time covering his shorts?

**A:** When complete demoralisation suddenly developed, or when an unexpected break gave a big market in which to cover.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q851. What did Livermore admire most about James R. Keene's timing?

**A:** That he did not argue with the tape and could turn around in a twinkling when he found he was wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q852. Why did Livermore think timing matters more than direction?

**A:** Because a correct opinion acted on too soon wears a trader down until he is out when the real move comes. Being right is not enough without the right moment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q853. What single sentence sums up Livermore's view of timing?

**A:** Big money comes from being right at exactly the right time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Lessons from Livermore's trades

### Q854. What timing lesson does the bucket-shop Sugar episode teach?

**A:** That when something feels wrong, getting out quickly can matter more than understanding why. Livermore closed at 103 just before Sugar jumped to 108.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q855. What timing lesson does the Hoboken Saturday trade teach?

**A:** That predictable market habits — selling after a weak bank statement, a late rally before the close — can be timed in advance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q856. What timing lesson does May 9, 1901 teach?

**A:** That in a panic the printed price can be badly out of date, so a correct forecast can still produce a loss if orders fill at unexpected prices.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q857. What timing lesson does Livermore's premature 1901 bearishness teach?

**A:** That knowing a boom must end does not tell you when. Shorting too early in a strong market produced repeated losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q858. What timing lesson does the Climax Motors story teach?

**A:** That in a bull market, selling to buy back on a reaction risks losing the position — and the big profit — altogether.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q859. What timing lesson does the "elder statesmen" episode teach?

**A:** That taking small profits and waiting for reactions in a strong market leaves money on the table; his $2,000 should have been $20,000.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q860. What timing lesson does the 1906 earthquake short teach?

**A:** That some of the biggest wins come from events nobody can time. Livermore's reading put him short before an unforeseeable disaster.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q861. What timing lesson do Livermore's test positions teach?

**A:** That a small first commitment tells you whether the time is ripe. If it does not show a profit, you wait instead of adding.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q862. What timing lesson does the 1906–07 bear campaign teach?

**A:** That being right on conditions does not protect an early short from rallies. Livermore was cleaned out once before the decline paid him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q863. What timing lesson does the Anaconda false rally teach?

**A:** That deciding the exit price before entering removes argument. When Anaconda fell back to his level, he sold at once.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q864. What timing lesson does the 1907 panic teach?

**A:** That the moment of greatest fear can be the time to cover and buy. Livermore turned from bear to bull at the panic's height.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q865. What timing lesson does the 1908 July cotton sale teach?

**A:** That a large position can be sold only when demand appears, and a sudden buying rush is the moment to use it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q866. In the Percy Thomas cotton episode, was Livermore's own reading of the market wrong?

**A:** No. His own bearish reading was right; letting Thomas set his timing put him on the wrong side.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q867. What timing lesson does the Williamson & Brown episode teach?

**A:** That giving up a correctly timed position because someone claims special knowledge can cost years. Williamson covered Livermore's short and went long.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q868. What timing lesson does the 1915 Bethlehem Steel trade teach?

**A:** That waiting for a Pivotal Point — here 100 — can make the first trade after a setback both safe and profitable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q869. What timing lesson does the end of the 1915–16 bull market teach?

**A:** That leaders failing to recover after reactions mark a turn long before prices collapse, and positions can be shifted stock by stock.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q870. What timing lesson does the coffee campaign teach?

**A:** That a view can be right yet premature. Livermore lost for nine months before moving to longer-dated contracts to give the move time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q871. What timing lesson does selling into a huge market in Chapter XVII teach?

**A:** That the best moment to sell a large line is when the market is strong enough to absorb it, usually near the end of the move.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q872. What timing lesson does the Tropical Trading short teach?

**A:** That a sound position can be held through insiders' attempts to squeeze it, and that one should still switch sides when buying genuinely changes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q873. What timing lesson does the Consolidated Stove sale teach?

**A:** That stock must be sold before a bull market breathes its last, and that buyers anchored to an old high can absorb selling on the way down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q874. What timing lesson does Anaconda at 300 teach?

**A:** That a Pivotal Point which worked twice can fail the third time. Watching follow-through, not past success, decides the trade.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q875. What timing lesson does the million dollar cotton blunder teach?

**A:** That a correct forecast can be lost entirely through impatience — buying before the market is ready and selling in disgust at the lows.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q876. What timing lesson does the three million dollar wheat campaign teach?

**A:** That waiting for the psychological moment and then holding until the danger signal produces the big profit, even after an early exit and a re-entry.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q877. What timing lesson does the lagging rye market teach?

**A:** That when the usual leader of a group stops leading, the group's move may be ending.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q878. What timing lesson do Livermore's late-1920s utility shorts teach?

**A:** That different groups top at different times. Shorting a group before it signals, because others have topped, is premature.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q879. What timing lesson do the 1939 steel stocks teach?

**A:** That price action comes before the explanation. By the time the reason for the steels' weakness was public, prices were much lower.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q880. What timing lesson does Livermore's 1929 short campaign teach?

**A:** That holding a correctly reasoned short through a large paper loss is a form of sitting tight — Wikipedia says he held through more than $6 million in paper losses before the crash.

*Source:* Wikipedia, "Jesse Livermore" (accessed Dec. 2026), Investment career. https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Sitting tight & letting the move run

### Q881. What timing lesson does the 1911–1914 period teach?

**A:** That a trend-following trader can starve in a directionless market. TIME described it as a market that could not make up its mind.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience & waiting for the right moment

### Q882. What timing lesson does TIME's account of the 1925 wheat trade teach?

**A:** That the biggest profits can come from riding the advance and then turning bear at the top, rather than staying loyal to one side.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Tops, bottoms & trend reversals

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Putting the rules together

### Q883. Walk through how Livermore would enter a trade from start to finish.

**A:** Wait while the market is directionless; watch as price approaches a Pivotal Point; buy part of the line when it carries through; add only if that part shows a profit; then sit tight through normal reactions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q884. Walk through how Livermore would exit a winning trade.

**A:** Hold through normal reactions, stay alert for a danger signal or a failure to follow through, and when it appears, step aside promptly without arguing — selling into a market strong enough to absorb the position.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q885. Walk through how Livermore would handle a trade that goes wrong at once.

**A:** Treat the first loss as a sign the time is not ripe, close out without adding, keep the loss small, study what happened and be ready to re-enter when the market signals again.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q886. Walk through how Livermore would recognise and trade a market top.

**A:** Watch leaders for failure to recover after reactions; note when a stock fails to carry through its previous Pivotal Point; sell after the reaction if there is no rally; build a short gradually as the turn is confirmed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q887. Walk through how Livermore would handle a panic while short.

**A:** Hold while the decline runs, then cover when complete demoralisation develops — using the big market a panic creates to turn paper profits into cash, and even turning long as he did in 1907.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q888. Walk through how Livermore decided which side of the market to be on.

**A:** Study general conditions to judge whether it is a bull or a bear market; be bullish in a bull market and bearish in a bear market; stay on that side until conditions and the leaders signal a turn.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q889. Walk through how Livermore would use stock groups to time a trade.

**A:** Identify the leading group, act on clear signals there, watch whether sister stocks confirm, treat a laggard as a possible short, and wait for each other group to give its own signal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q890. Walk through how a price move is recorded in Livermore's Market Key.

**A:** Enter prices in the trend column while the trend continues; when price moves about six points against it, switch to the natural reaction or rally column and underline the last trend price as a Pivotal Point; return to the trend column when price carries through by about three points.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q891. Walk through how Livermore would scale into a short position.

**A:** Sell an initial part when the line of least resistance turns down; sell more only if the price declines, each sale lower than the last; keep the line moderate until the bear market is confirmed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q892. You have been out of the market for months after losses. How would Livermore time your return?

**A:** Wait for a stock to reach a clear Pivotal Point, avoid trading in the meantime, and make the first trade one that cannot easily fail — as he did by waiting for Bethlehem Steel to cross 100.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q893. You have caught a big move and are deciding what to do next. What did Livermore advise?

**A:** Hold until the danger signal rather than taking a small profit, then withdraw half of the realised profit and wait for the next good opportunity instead of trading immediately.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q894. How many decisions per year does Livermore's approach really require?

**A:** Few. A handful of well-timed commitments a year, each entered at a Pivotal Point and held until a danger signal, with patient waiting in between.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q895. Is the line of least resistance the same thing as the 1940 new-high rule?

**A:** They express the same idea at different levels of detail. The line of least resistance is the principle; buying a new high after a normal reaction is a concrete way of acting on it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q896. How did Livermore decide whether a market could absorb his large position?

**A:** By testing it with orders and watching the response — paying up to buy showed demand; weak absorption of sales, as in rye, showed lack of support.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q897. Why did Livermore treat Bethlehem Steel at 100 as safer than Bethlehem at 90?

**A:** Because at 100 the stock had proved itself by crossing a Pivotal Point. At 90 the move was only a forecast.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q898. What common thread links Livermore's premature shorts across his career?

**A:** Correct analysis with impatient timing: he saw the end of a boom or a group's top coming and acted before the market itself turned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 ; Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

## Part 5 · Applied Timing Scenarios (rules applied to situations) — Conditions and context

### Q899. The economy looks strong today but stocks have stopped rising. What does Livermore's six-to-nine-month rule suggest?

**A:** That the market may be anticipating weaker conditions ahead. Prices often turn before business news changes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q900. Prices are rallying but money is getting scarce and companies are struggling to raise capital. How would Livermore weigh this?

**A:** He would give weight to the conditions. In 1906–07 he read heavy advertising of new railroad securities as a sign of money strain and stayed bearish through rallies.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q901. You believe a sharp decline was caused by a group of short sellers. Should you buy expecting a rebound?

**A:** Livermore would doubt the premise. He said declines that last come from real conditions, not bear raids.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q902. Markets in your era are less manipulated than in the past. What did Livermore think that meant for patient traders?

**A:** He thought fewer artificial movements gave the patient trader, who waits for the proper time, a better chance of cashing good profits.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q903. You trade in a market where large positions are hard to exit. What did Livermore say about the old style of big plunging in 1940?

**A:** That narrower markets made it dangerous — a large wrong position could produce a devastating loss on the way out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q904. Everyone you know is making money in a booming market. What would Livermore watch for?

**A:** Signs the boom is ending, since hope hides the top. He noted that even cautious outsiders lose in booms by not taking profits.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q905. A bull market has run for a long time. How would Livermore decide whether to stay in?

**A:** By watching general conditions and the market's behaviour for the turn — not by the length of the advance alone.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q906. What happens to a method like Livermore's in a sideways market?

**A:** It has little to work with. TIME described 1911–14 as a market that could not make up its mind, which meant starvation for him.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Patience & waiting for the right moment

## Part 5 · Applied Timing Scenarios (rules applied to situations) — What would Livermore say to…

### Q907. What would Livermore say to a trader who checks prices every few minutes?

**A:** That speculation is far too exciting for most people, and that constant attention to minor swings keeps traders on the wrong side when the big moves begin.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q908. What would Livermore say to someone who wants a trade today because they are bored?

**A:** That the urge to play every hand is the speculator's greatest enemy. A few commitments a year, at the right moments, are enough.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q909. What would Livermore say to someone who buys a stock because it "has to bounce"?

**A:** That price alone does not set the line of least resistance, and buying because something looks cheap has cost speculators millions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q910. What would Livermore say to someone who always sells after a 10% gain?

**A:** That you never grow poor taking profits, but neither do you grow rich. The big money comes from sitting tight through the main move.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q911. What would Livermore say to someone holding a losing trade "until it comes back"?

**A:** To fear the loss rather than hope it away, take it while it is small, and never let a speculation become an investment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q912. What would Livermore say to someone who is sure a stock will rise but it hasn't moved yet?

**A:** To wait until the market confirms the opinion. Markets are never wrong; opinions often are.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q913. What would Livermore say to someone trying to short the exact top?

**A:** Never try to sell at the top. Sell after a reaction if there is no rally.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q914. What would Livermore say to someone who wants to buy before a breakout to get a better price?

**A:** That every time he lost patience and traded before the Pivotal Point he lost money, and every time he waited for it he made money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q915. What would Livermore say to someone following a famous trader's calls instead of their own reading?

**A:** That his own losses following Percy Thomas showed the danger. Your timing should come from your own observation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q916. What would Livermore say to someone who gives up on a market in disgust after several losses?

**A:** That he did the same with cotton, had the ticker removed, and missed a 500-point move two days later. The fault was impatience, not the market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q917. What would Livermore say to someone trying to turn a small account into a fortune in a few months?

**A:** That trying to make 500% in two or three months instead of two or three years is a major mistake, and usually ends in a margin call.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q918. What would Livermore say to someone who stays bullish because the bull market made them rich?

**A:** That a market's past generosity is no reason to stay on that side once the warning to get out appears.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q919. What would Livermore say to someone waiting for an analyst to explain a move before acting?

**A:** That by the time explanations arrive, the time for action has escaped.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, reasons & speed of action

### Q920. What would Livermore say to someone ignoring a sharp, unusual drop because "it's just noise"?

**A:** That a move the stock has never made before is a danger signal and must not be ignored, even after a long, patient hold.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q921. What would Livermore say to someone shorting heavily at the first hint of a bear market?

**A:** That even when bearish early, it is wise not to sell in bulk until there is no danger of the engine back-firing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q922. What would Livermore say to someone who can't stop trading while waiting for a setup?

**A:** Remove the temptation. He stayed away from his broker's office for six weeks in 1915 so he would not trade at the wrong time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q923. What would Livermore say to someone who never withdraws trading profits?

**A:** To take half of each winning trade's profit out of the market, because the only money speculators ever keep is what they withdraw.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q924. What would Livermore say to someone waiting for a better price before selling a losing position?

**A:** When you want to get out, get out. A limit can keep you in a position you need to leave.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q925. What would Livermore say to someone shorting every sector because one sector has peaked?

**A:** That he lost money doing that in the late 1920s. Act on the group that has signalled and wait for the others.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Premature timing & timing mistakes

### Q926. What would Livermore say to someone who adds to a position every time it drops?

**A:** That he never bought long stock on a scale down. Add only when the earlier purchase shows a profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

## Part 5 · Applied Timing Scenarios (rules applied to situations) — More applied scenarios

### Q927. A stock has crossed two round-number Pivotal Points successfully and is now approaching a third. What did Livermore's Anaconda experience teach?

**A:** Don't assume the third will work. Anaconda carried through 100 and 200 but failed above 300, and he sold when it lacked follow-through.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q928. A stock in a steady uptrend dips one or two points every few days. Should a Livermore trader worry?

**A:** No. Those are normal reactions. He said never to fear a normal reaction, only abnormal moves.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q929. A strong stock suddenly reverses sharply from its intraday high by far more than usual. What would Livermore do?

**A:** Treat it as a likely danger signal — an abnormal move the stock had not made before — and step aside.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q930. Your first purchase was easy to fill at a low price and the stock is not moving. What would Livermore conclude?

**A:** That demand may not be strong. He distrusted getting stock too easily or too cheaply and would not add until the stock showed a profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q931. You have recovered from losses and the market is strongly favourable. How did Livermore use such a market in 1916?

**A:** He kept trading as big as possible while it was favourable, aiming to repay all his creditors in full at once.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q932. A stock you shorted keeps rising on what looks like an insider push. How would Livermore decide whether to cover?

**A:** By the character of the advance and by conditions. In Tropical Trading he stood pat because his position was sound, but he went long later when buying genuinely changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q933. You need much more effort to buy the second half of your position than the first. How should you read that?

**A:** As strength. Livermore found his second five million bushels of wheat much harder to accumulate and took it as a sign of a strong market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q934. You feel you must take profits because the trade "can't go higher." What did Livermore say about predicting tops?

**A:** That nobody can guess the ultimate top of a stock in a broad advance. Stay with the trend until the market signals otherwise.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q935. You've taken one small loss at a Pivotal Point. Should you avoid that stock now?

**A:** No. Livermore said that re-entering whenever the Pivotal Point is reached, even after one or two small losses, ensures you are in when the real move comes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Probing, scaling in & pyramiding

### Q936. After big losses, small trades feel pointless. What risk did Livermore see in that feeling?

**A:** That he would lose his sense of proportion and judgment. After 1908 he feared that being right with a hundred shares would hardly seem worthwhile.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q937. Your records show a rally that stops below the previous rally high. Is it a new uptrend?

**A:** Not by Livermore's method. A rally that fails to exceed the last natural rally is recorded as a secondary rally, not a trend change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q938. Your stock fails to exceed its last rally high and then breaks three points below its last reaction low. What do Livermore's rules say?

**A:** The upward trend is indicated to be over — a signal to exit or reverse.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q939. A stock is rising with its group, but one sister stock is falling behind. How might Livermore trade the laggard?

**A:** As a possible short. He sold Chester Motors short when it lagged its group in a bull market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q940. Traders who shorted because a stock "looked weak" are now losing as it rises. What does that mean for the move?

**A:** More fuel. They must cover, which adds to the buying and confirms the line of least resistance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q941. A stock keeps rising and no one can explain it. Is that a reason to stay out?

**A:** No. Livermore said continuous buying is reason enough; the explanation is not needed to act.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q942. A stock keeps falling while its insiders say it is undervalued. How would Livermore weigh their words?

**A:** Against the price action. He believed anonymous bullish statements misled the public, and that a persistent decline signals something wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q943. You are short a commodity before going away on a trip. What did Livermore do in a similar spot?

**A:** He found a way to cover before leaving, because he did not want an open danger hanging over him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q944. You are convinced you are right about a commodity but the near-term contract keeps losing. What did Livermore do in coffee?

**A:** He sold out at a loss and bought more in longer-dated contracts, judging his view sound but his timing early.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q945. A panic hits a market where many traders are short. What stabilising effect did Livermore point out?

**A:** Short sellers become buyers when they cover, which helps steady the market in a panic.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q946. A stock you want to sell is falling and the public expects a rally. How can that help a large seller?

**A:** The expectation of a rally brings buyers on the way down, which, together with short covering, lets a skilled operator sell size.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q947. You keep winning small amounts week after week but never make a big gain. What did Livermore learn from a similar phase?

**A:** That steady small wins in a game of quick fluctuations are different from the big money, which requires sizing up the main trend and holding.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q948. You trade because the screen is in front of you. What did Livermore call that weakness in himself?

**A:** Letting the craving for excitement get the better of his judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q949. You have been focusing on individual stocks only. What did Livermore find when he started studying broad conditions?

**A:** That it promoted him to a higher grade in the school of speculation and improved his timing of big moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q950. You find a stock you are sure about after weeks of watching. What did TIME report happened when Livermore bought Bethlehem Steel after six weeks of watching?

**A:** It jumped 45 points the next day.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Confirmation & entry signals

## Part 6 · Timing Concepts & Glossary

### Q951. Glossary: what is the "line of least resistance"?

**A:** The direction in which prices are moving most easily. Livermore said prices move along it like everything else, and the trader's job is to identify it from price action and trade with it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q952. Glossary: what is a "Pivotal Point"?

**A:** A price level at which Livermore expected a move to begin or continue. He traded when price reached it and followed through, and treated failure to follow through as a warning.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q953. Glossary: what is the "psychological time" or "psychological moment"?

**A:** The moment when the force behind a move is strong enough to carry it through, so that a commitment made then shows a profit right from the start.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q954. Glossary: what is the "time element"?

**A:** The role of time in price movements — how long moves and reactions take. Livermore said his records became useful only when he took it into account alongside price.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q955. Glossary: what is the "Livermore Market Key"?

**A:** His record-keeping system that sorts prices into six columns by type of movement, making trends, reactions and Pivotal Points visible for timing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q956. Glossary: what is a "Key Price"?

**A:** The combined price of two related stocks, used in the Market Key so that both must confirm a signal before it is trusted.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q957. Glossary: what is a "natural reaction"?

**A:** In the Market Key, the first meaningful pullback — about six points — from a high reached in an upward trend or natural rally.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q958. Glossary: what is a "natural rally"?

**A:** In the Market Key, the first meaningful recovery — about six points — from a low reached in a downward trend or natural reaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q959. Glossary: what is a "secondary rally"?

**A:** A rally that does not exceed the last natural rally price. Livermore recorded it separately so it would not be mistaken for a resumed trend.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q960. Glossary: what is a "secondary reaction"?

**A:** A reaction that does not fall below the last natural reaction price, recorded separately for the same reason.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Records & the Livermore Market Key

### Q961. Glossary: what does Livermore mean by "Upward Trend" and "Downward Trend"?

**A:** Descriptions of what the market is doing now. He used them instead of "bullish" and "bearish" because those words suggest a lasting conviction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q962. Glossary: what is a "normal reaction"?

**A:** The routine pullback a trending stock makes within its trend. Livermore said never to be afraid of one.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q963. Glossary: what is a "danger signal"?

**A:** Abnormal price behaviour — such as an unusually large one-day drop the stock has never made before — that warns a trend may be ending and calls for stepping aside.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q964. Glossary: what is an "abnormal movement"?

**A:** A move out of character for a stock, larger or sharper than its usual reactions. Livermore said to be very fearful of such moves.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q965. Glossary: what is "sitting tight"?

**A:** Holding a correctly timed position through normal reactions until the move is complete. Livermore said his sitting, not his thinking, made the big money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q966. Glossary: what is a "big swing"?

**A:** A main movement of the market, as opposed to day-to-day fluctuations. Livermore said the big money lies in the big swings.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q967. Glossary: what are "the most expensive eighths"?

**A:** The first and last eighth of a point in a move. Livermore said trying to catch them is costly and should be given up.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q968. Glossary: what is trading "out of season"?

**A:** Trading when one's method gives no signal — gambling on hope rather than acting on form. Livermore blamed it for his early losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Patience & waiting for the right moment

### Q969. Glossary: who is the "Wall Street fool"?

**A:** The trader who thinks he must trade all the time. Livermore distinguished him from the ordinary fool who is wrong everywhere.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Big swings vs. minor fluctuations

### Q970. Glossary: who is the "semi-sucker" in Livermore's account?

**A:** A trader who thinks he is wise because he waits for declines to buy, measuring bargains by how far a stock has fallen from its top.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q971. Glossary: who is the "plain sucker" in Livermore's account?

**A:** A trader who buys blindly because he hopes blindly, making money in a bull market until a healthy reaction takes it away.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q972. Glossary: what is "buying on a rising scale"?

**A:** Adding to a long position only at progressively higher prices, as the market confirms the trade. Livermore never bought long stock on a scale down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q973. Glossary: what is "pyramiding" in Livermore's usage?

**A:** Using profits from a confirmed position to add more as it moves in your favour. He said it can make big money but is dangerous without judgment and confirmation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q974. Glossary: what is a "test" or "probe" position?

**A:** The first part of an intended line, used to see whether the market confirms the judgment. If it shows no profit, Livermore did not add.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q975. Glossary: what is the "one-fifth" rule?

**A:** Livermore's suggestion to begin with one-fifth of a full position and add only if that part shows a profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q976. Glossary: what is "averaging a losing game"?

**A:** Adding to a position that is going against you to lower the average price. Livermore called it one of the greatest speculative blunders.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q977. Glossary: what is the "subconscious tip-off"?

**A:** An inner sense, built from experience, that a position is wrong or a turn is coming before the market shows it. Livermore was suspicious of it but benefited when he heeded strong uneasiness.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Tops, bottoms & trend reversals

### Q978. Glossary: what is the "tip-off" in Livermore's account of market tops?

**A:** The signal that a bull market is ending, which he watched for constantly rather than expecting on a fixed date.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q979. Glossary: what does "patrols of the bear army" mean?

**A:** Early, scattered signs that a bull market is turning — enough to prepare for a bear market, not enough to commit fully.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q980. Glossary: what does "marrying one side of the market" mean?

**A:** Staying loyal to the bull or bear side regardless of conditions. Livermore said no trader has to.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q981. Glossary: what does "the sap is running up the trees" mean?

**A:** Addison Cammack's warning not to sell stocks short in spring, when public optimism and buying are naturally strong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q982. Glossary: what does "the engine back-firing" mean?

**A:** A sharp rally against a short position taken too early in a bear market. Livermore said not to sell in bulk until that danger had passed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Premature timing & timing mistakes

### Q983. Glossary: who is the "man from the mountains"?

**A:** A successful speculator in Livermore's book who lived far from the market on three-day-old quotations and traded only a few times a year, giving moves time to complete.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Patience & waiting for the right moment

### Q984. Glossary: who is the "semi-investor"?

**A:** Livermore's term for the trader he expected to replace the old speculator — operating only at the psychological time, making money more slowly but keeping more of it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Big swings vs. minor fluctuations

### Q985. Glossary: what is the "express train" rule?

**A:** Step off the track when danger appears and get back on after it passes — Livermore's image for exiting on a danger signal without argument.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q986. Glossary: what is "distribution" in Livermore's account?

**A:** Selling a large block of stock widely to buyers over time without collapsing the price, as opposed to simply dumping it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q987. Glossary: what is "manipulation" in Livermore's usage?

**A:** Skilled market activity that creates interest and activity so a large block can be distributed — "advertising through the medium of the tape."

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q988. Glossary: what is "tape reading" in Livermore's early method?

**A:** Judging future moves from the sequence of prices on the ticker tape, by comparing present behaviour with how prices acted before earlier moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Records & the Livermore Market Key

### Q989. Glossary: what are "general conditions"?

**A:** The broad economic and financial circumstances behind the market. Livermore called studying them his greatest discovery for timing big moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q990. Glossary: what does "the market is six to nine months ahead of conditions" mean?

**A:** That prices turn before business conditions visibly change, so present conditions are a poor timing guide.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q991. Glossary: what are "sister stocks" or a stock group?

**A:** Stocks in the same industry that tend to move together. Livermore used group behaviour to confirm or question signals in individual stocks.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q992. Glossary: what are "market leaders"?

**A:** The most active, influential stocks of the time. Livermore advised following them, since they show the main direction first and signal its end when they stop leading.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q993. Glossary: what is "trading at limits"?

**A:** Placing orders only at a specified price. Livermore avoided limits when getting out, because they could leave him stuck in a position he wanted to leave.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q994. Glossary: what is "money in the hand"?

**A:** Profit actually withdrawn from the market. Livermore advised taking half of each winning trade's profit out, because paper profits are not real until withdrawn.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Sitting tight & letting the move run

### Q995. Glossary: what was the bucket shop's automatic stop?

**A:** The closing of a trade when the customer's thin margin was exhausted. Livermore praised it as the best kind of stop-loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q996. Glossary: what is Livermore's "60/40" theory?

**A:** TIME's description of his expectation to be right about 60% of the time and wrong 40%, pyramiding profit out of the difference.

*Source:* TIME, "Business: Boy Plunger" (Dec. 9, 1940). https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Probing, scaling in & pyramiding

### Q997. Glossary: what does it mean for a price to "carry through" a Pivotal Point?

**A:** To exceed it by enough — about three points for a single stock in Livermore's rules — to confirm the trend has resumed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q998. Glossary: what is "follow-through" at a Pivotal Point?

**A:** Continued movement after price crosses a key level. Livermore said it is the main thing to watch; lacking vitality after the cross is a signal to get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q999. Glossary: what is a "narrow market"?

**A:** A market moving in a small range without a clear direction. Livermore advised not anticipating which way it will break.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), additional passage (chapter not pinpointed). https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q1000. Glossary: what is "the right side" of the market?

**A:** The side the market is actually moving. Livermore said there is only one side — the right side — not bull and bear.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q1001. Glossary: what does "markets are never wrong" mean?

**A:** That the market's action is the final judge of an opinion. An opinion is worthless unless the market acts in accordance with it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Confirmation & entry signals

### Q1002. Glossary: what does "it's a bull market" mean in Partridge's usage?

**A:** That the kind of market decides the strategy. In a bull market, holding one's position matters more than trading reactions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions, cycles & market leaders

### Q1003. Glossary: what is Baron Rothschild's recipe?

**A:** Never buy at the bottom and always sell too soon. Livermore said it applies even more to speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q1004. Glossary: what does a stock "failing to respond" mean?

**A:** Not rising as expected when buying comes in. Livermore said you need no better tip to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits

### Q1005. Glossary: what does it mean for a stock to "act right"?

**A:** To behave as a stock in a genuine move should — rising on demand, recovering quickly from selling. Livermore committed heavily only to stocks that acted right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q1006. Glossary: what is the "character" of an advance or decline?

**A:** The way a move unfolds — its persistence, its reactions, how it absorbs orders. Livermore said this, not any single price, told him whether his position was right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Confirmation & entry signals

### Q1007. Glossary: what does "absorption" mean in Livermore's timing?

**A:** How easily the market takes in buying or selling. Strong absorption of selling showed demand; weak absorption, as in his rye test, showed lack of support.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Execution, liquidity & timing of large orders

### Q1008. Glossary: what is a "line" in Livermore's language?

**A:** The total position a trader intends to hold in a stock or commodity — for example, a line of a thousand shares. Livermore built his line in parts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q1009. Glossary: what was a "bucket shop"?

**A:** A gambling parlour where customers bet on stock price changes at the printed price without real shares being bought. Fills were instant, which shaped Livermore's early timing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q1010. Glossary: what is a "lagging tape"?

**A:** A ticker running behind actual trading, so printed prices are out of date. On May 9, 1901, it cost Livermore money despite a correct forecast.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Execution, liquidity & timing of large orders

### Q1011. Glossary: what is "complete demoralization" in Livermore's account?

**A:** A panicky collapse in which selling overwhelms the market. He said it is a time to cover shorts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Tops, bottoms & trend reversals

### Q1012. Glossary: what does "more royalist than the king" mean in Livermore's usage?

**A:** Being more bearish (or bullish) than the market itself justifies — committing fully before the turn is confirmed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Probing, scaling in & pyramiding

### Q1013. Glossary: what is "vitality" after a Pivotal Point?

**A:** The strength of the follow-through once a stock crosses a key level. Lacking vitality was Livermore's cue to get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Pivotal Points & the time element

### Q1014. Glossary: what does "don't let the stock go stale" mean?

**A:** Stay alert after a good profit; don't let patience turn into complacency while the move tires.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q1015. Glossary: what is a "healthy reaction"?

**A:** A normal pullback within a bull market. Livermore noted that it is what takes the plain sucker's profits away.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Sitting tight & letting the move run

### Q1016. Glossary: what does "the time was not ripe" mean in Livermore's method?

**A:** That a correct idea was acted on too soon. When a stock did not act as anticipated, he closed out and waited to re-enter.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Danger signals, stops & exits

### Q1017. Glossary: what does Livermore mean by "a kindly fate"?

**A:** A helpful unexpected event — such as a sudden break while he was short — which he said a trader should use at once to turn paper profits into money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, reasons & speed of action

### Q1018. Glossary: what is an "irresistible force" in Livermore's 1940 book?

**A:** The underlying pressure behind a major move. He said knowing it exists is enough; seeking its cause can cloud judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions, cycles & market leaders

### Q1019. Glossary: what is the "sidestep" in Livermore's railroad image?

**A:** Stepping out of the way of danger — like a train at sixty miles an hour — promptly and without self-congratulation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Danger signals, stops & exits
