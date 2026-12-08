# Jesse Livermore — Adaptability Q&A Dataset

**1,100 individually cited question–answer pairs for a RAG knowledge base**  
Prepared for: GenAI course project — Jesse Livermore trading chatbot (Adaptability label)  
Label 5 / Adaptability — Team Livermore  
Compiled: December 2026

## 1. Scope

Adaptability only: how Livermore changed his stance, method, size and level of activity when market conditions changed. Covers switching between the bull and bear sides and "the right side" of the market; admitting error and changing opinions; adapting a method to a new venue, to execution and to liquidity (bucket shops versus a real exchange, tape lag, large positions); reading general conditions and regime changes; rotating leaders and industry groups; responding to news, shocks and the unexpected; adjusting to new rules and outside forces (bucket-shop bans, J. P. Morgan in 1907, wartime price-fixing, the 1934 SEC); standing aside in unsuitable markets; resizing positions and capital; rebuilding after ruin; resisting tips, persuasion and rigid systems; and moving between stocks and commodities. Documented episodes — the bucket-shop years, May 9, 1901, the 1906 Union Pacific trades, the 1907 panic, the 1908 cotton losses, the lean years of 1911–14, the 1915 comeback, the 1916 turn, wartime coffee, the 1924–25 grain campaigns, 1929 and the SEC era — are covered for what they show about adapting. Timing, risk and psychology appear only where they explain an adaptation.

## 2. How to read an entry

Every entry has a **Q**, an **A**, a *Source* line (author, title, date, chapter or section, link) and a *Theme* tag. Entries are self-contained, so each one can be chunked and embedded on its own. Every entry carries the label **Adaptability** in the CSV.

**Chunking for RAG.** Each Q&A is its own `###` block — split on `###` headings (e.g., a Markdown header splitter) so one entry becomes one chunk. Avoid fixed-size splitting, which can cut an entry in half and separate an answer from its source. A JSONL version with the same entries and metadata (id, theme, part, section, source, URLs) accompanies this file, together with a three-column CSV (`questions`, `answers`, `labels`) and a row-level source map.

**Naming convention.** In entries citing *Reminiscences of a Stock Operator*, "Livermore" means the book's narrator, Larry Livingston — Edwin Lefèvre's thinly veiled portrait of Livermore (the book is dedicated "To Jesse Lauriston Livermore"). Read these as Livermore's views as reported through Lefèvre, not as his own words or as independent verification of each episode. Other people in the book also carry pseudonyms (e.g., "Percy Thomas," "Dan Williamson," "Ed Harding").

**Part 5 (applied scenarios).** Part 5 holds 359 entries. 287 of them apply a cited rule to a hypothetical situation ("the market's leaders stop coming back after a drop — what would Livermore do?"). The answer states what the cited rule implies; it is an application, not a quotation and not a claimed historical trade, and the chatbot should present it that way. The rest of Part 5 are review groups (frequently asked questions, one-line principles, lessons from his own trades, student questions, and "How adaptability differs from other labels," which explains how this label relates to the team's other labels). The JSONL and source map flag each hypothetical entry.

## 3. Sources

| Short name | Full source | What it is | Access |
|---|---|---|---|
| *Reminiscences* | Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923) | Roman à clef based on Livermore's life up to the early 1920s | Public domain in the US — Project Gutenberg eBook #60979: https://www.gutenberg.org/ebooks/60979 |
| *How to Trade in Stocks* | Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), with a preface by Edward Jerome Dies | Livermore's only book, in his own voice | Library record: https://openlibrary.org/works/OL5750694W |
| Wikipedia | "Jesse Livermore," English Wikipedia (accessed Dec. 2026); entries name the source Wikipedia cites where relevant (New York Times archives, Business Insider, Forbes, Rubython, Smitten) | Encyclopedia article | https://en.wikipedia.org/wiki/Jesse_Livermore |
| TIME 1940 | "Business: Boy Plunger," *TIME*, Dec. 9, 1940 | Contemporary profile published days after his death | https://time.com/archive/6764404/business-boy-plunger/ |
| TIME 1925 | "Business: Nevermore?," *TIME*, June 1, 1925 | Contemporary news item | https://content.time.com/time/magazine/article/0,9171,751361,00.html |
| Wyckoff | Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* — interview-based articles first published in *The Magazine of Wall Street* in the 1920s | Period profile of Livermore's habits (paraphrased) | Goodreads record: https://www.goodreads.com/book/show/15895233 |
| Course notebook | *Jesse Livermore Trading Strategy: (Back Test 2020–2025)*, the instructor's assignment notebook | Defines the Livermore principles the project's back-test encodes (trend direction, breakouts, pyramiding winners, cutting losses quickly, staying out when unclear) | Course Canvas |

## 4. Verification notes — read before presenting

- **How this dataset was built.** Facts and chapter pinpoints were drawn from (1) the team's companion *Psychology* and *Timing* Q&A datasets, whose verification notes apply here (*Reminiscences* Ch. I–IV, part of Ch. V and the Williamson section of Ch. XIII, all of *How to Trade in Stocks*, the Wikipedia article and both TIME articles were checked word for word there; other *Reminiscences* pinpoints came from chapter-indexed quotations and chapter summaries); (2) a fresh read of the current Wikipedia article in December 2026; and (3) the public-domain Gutenberg edition of *Reminiscences*. Every entry was then rewritten from the adaptability angle.
- **Spot-check before presenting:** (1) the *Reminiscences* Ch. IX entries describing Livermore covering his shorts and buying at the height of the 1907 panic — consistent with Wikipedia's account of his profiting from the rebound, but the chapter detail comes from the compiler's knowledge of the book rather than word-for-word checking; (2) the *How to Trade in Stocks* Market Key entries, which are kept deliberately general (no column thresholds) — confirm any specific figures against the 1940 text; (3) the Ch. XIX entries on old manipulative tactics.
- **Quotations:** short quotations come only from the public-domain *Reminiscences*. Everything from *How to Trade in Stocks*, Wikipedia, TIME and Wyckoff is paraphrased.
- **Conflicting accounts are flagged, not resolved:** what triggered the 1906 Union Pacific short (a hunch vs. Thomas W. Lawson's direction); who talked him out of the Saratoga Union Pacific long ("Ed Harding" in *Reminiscences* vs. Edward Hutton in Wikipedia); how long he waited before buying Bethlehem Steel in 1915 (two, three or six weeks); the 1929 outcome (about $100 million in profit vs. TIME's claim the crash "smashed him"); and whether 1934 was his third or fourth bankruptcy.
- **Failures as well as successes.** Several episodes (Percy Thomas's cotton, the Williamson years, the cotton "million dollar blunder," the late-1920s utilities) are failures to adapt. The lessons do not imply that Livermore always followed his own principles.
- **Sensitive content.** His financial collapse and his death by suicide in 1940 are mentioned only factually, without method details, and are not presented as a trading lesson or as the simple result of failing to adapt. If the chatbot is deployed, give it safe-messaging behaviour.
- **Not investment advice.** The dataset describes Livermore's historical methods. No modern profitability claim or universal rule is established. If deployed, the chatbot should say so when users ask what they themselves should buy or sell.

## 5. Contents

| Part | Entries |
|---|---|
| Part 1 · Reminiscences of a Stock Operator | 327 |
| Part 2 · How to Trade in Stocks | 169 |
| Part 3 · Career (biographical & period sources) | 87 |
| Part 4 · Cross-source synthesis | 86 |
| Part 5 · Applied scenarios | 359 |
| Part 6 · Concepts & glossary | 72 |
| **Total** | **1,100** |

### Theme index

| Theme | Entries |
|---|---|
| Switching sides: bull, bear & the right side | 113 |
| Admitting error & changing opinions | 176 |
| Venue, execution & market structure | 77 |
| General conditions & regime change | 103 |
| Rotating leaders & industry groups | 58 |
| New rules, regulation & outside forces | 71 |
| News, surprises & the unexpected | 69 |
| Learning from mistakes & evolving the method | 136 |
| Standing aside in unsuitable markets | 68 |
| Adjusting size & capital to circumstances | 69 |
| Rebuilding after ruin & comebacks | 47 |
| Rigidity, tips & outside influence | 88 |
| Commodities & different markets | 25 |


---

## Part 1 · *Reminiscences of a Stock Operator* — Chapter I

### Q1. What first taught the young Livermore that a method must adapt to how prices actually behave?

**A:** As a quotation-board boy he noticed that prices showed recurring "habits" before advances and declines. Instead of fixed beliefs, he built his early method from what prices repeatedly did, and adjusted it as new observations came in.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q2. Why did Livermore check his boyhood predictions in a notebook instead of trusting his memory?

**A:** Because he wanted feedback. He wrote down what a stock ought to do and then checked whether it did, so his method could be corrected whenever reality disagreed with his expectation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q3. How did Livermore's notebook make his method self-correcting?

**A:** Each recorded prediction was later compared with the actual price. Misses showed him where his reading of a stock's habits was wrong, so the method improved through repeated testing rather than staying fixed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q4. What did Livermore mean when he said there is nothing new in Wall Street, and why does it matter for adaptability?

**A:** He meant that speculation is as old as the hills and market events repeat. Adapting therefore means recognising which familiar pattern is returning, not inventing a new response to every situation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q5. How did Livermore adapt when the Boston bucket shops began refusing his business?

**A:** He kept changing shops, used fictitious names, started with small trades to avoid notice and sometimes lost on purpose at first. His method stayed the same; he adapted how and where he applied it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q6. How did Livermore respond when the Cosmopolitan bucket shop imposed special terms on him?

**A:** When it demanded a wider margin and a premium on his trades, he kept trading as much as it allowed and remained a winner on balance. He adjusted to a worse arrangement instead of quitting immediately.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q7. Why were the Cosmopolitan's special rules a test of Livermore's adaptability?

**A:** The extra premium meant a stock could rise after he bought and he would still lose, and the larger margin cut his returns. He had to make his reading of the tape accurate enough to overcome terms designed to beat him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q8. What did the Sugar episode at the Cosmopolitan show about reacting to changing conditions?

**A:** Short Sugar, he grew uneasy at how it was "hesitating" and closed his position just before the shop ran the price up to wipe out the shorts. He acted on a change in the stock's behaviour before he could explain it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q9. How reliable did the young Livermore believe the tape to be, and what did that imply?

**A:** He thought it could be depended upon in about seven out of ten cases. Because it was wrong roughly three times in ten, he had to stay ready to change his mind when a trade went against him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q10. Why did Livermore say he did not need to know why a price changed when he was young?

**A:** He cared only that prices changed and how they changed. This let him respond to what the market was doing at once instead of waiting for an explanation that might come too late.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q11. How did Livermore describe his bucket-shop trading approach, and why was it flexible?

**A:** He said he played a system rather than a favourite stock or personal opinions; buying or selling made no difference to him. Having no attachment to one side let him go long or short as the tape directed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q12. Why did Livermore treat being banned by the bucket shops as a practical problem rather than a personal defeat?

**A:** He saw that the shops refused him because he kept winning. The response was to find new places and new ways to trade, not to give up the method that was working.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q13. How did Livermore's view of his first trade show a test-and-adjust mindset?

**A:** He treated the Burlington purchase as a test of his notebook. He reasoned that if his figuring did not work in practice, there was nothing in the theory worth keeping.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q14. Why did Livermore compare his early market memory to a racing handicapper's dope sheets?

**A:** He memorised how stocks had behaved before and expected them to "run on form." When a stock did not run on form, that difference told him something had changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q15. Why did Livermore say he was playing a system rather than personal opinions in the bucket shops?

**A:** A system tied to price behaviour let him switch from buying to selling without attachment, while personal opinions would have made him resist changing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q16. What did the Cosmopolitan bucket shop's Sugar run-up teach Livermore about a venue's tricks?

**A:** That a shop could push the price to wipe out customers' margins. He learned to watch for signs that the venue itself was working against him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

## Part 1 · *Reminiscences of a Stock Operator* — Chapter II

### Q17. Why did Livermore leave the bucket shops for a New York brokerage at twenty-one?

**A:** After the Cosmopolitan tried to beat him unfairly and signalled it did not want his business, he decided to trade with a member of the New York Stock Exchange. The change of venue forced him to discover that his old method did not transfer.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q18. What did Livermore say was the real cause of his going broke at his first New York brokerage?

**A:** His success in the bucket shops. His tape-reading system worked where he bet on printed prices with instant fills, but in a real brokerage his orders were executed at prices that differed from the tape.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q19. Why did a method that won in bucket shops lose in a real brokerage?

**A:** In a bucket shop he was paid on the printed quotation. In a real market his order had to be executed among actual buyers and sellers, so by the time it filled the price could be different. The conditions his edge depended on were gone.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q20. Did Livermore blame trading "legitimately" for his losses in New York?

**A:** No. He said he lost because he was playing ignorantly in an altogether different game, not because it was legitimate. The lesson was that a changed setting requires a changed method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q21. How did Livermore feel when his system suddenly stopped working in New York?

**A:** He knew something was wrong but could not identify it. The system sometimes worked beautifully and then produced one loss after another, which showed it no longer fitted the conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q22. Why did Livermore go back to bucket shops after losing in New York?

**A:** He was not yet sure he could beat a regular brokerage, but he was sure he could take money from the bucket shops. He temporarily returned to the venue that suited his current skill while he rebuilt his stake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q23. How did Livermore plan to trade when he went to St. Louis after going broke?

**A:** He meant to play carefully and conservatively, and his main fear was being recognised as the Boy Trader. He adapted his behaviour to keep access to the shops long enough to rebuild a stake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q24. How did Livermore react when St. Louis bucket shops recognised and barred him?

**A:** He saw no sense in arguing. He accepted that the game was up there and took the first train back to New York.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q25. What did Livermore mean by "there is a time for all things, but I didn't know it"?

**A:** He meant his early losses came from trading when conditions did not justify it. He had not learned that some periods call for action and others for standing aside.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q26. Who is the "Wall Street fool" in Livermore's account, and why does he fail to adapt?

**A:** He is the man who thinks he must trade all the time. He ignores the fact that conditions do not always offer good reasons to trade, so he keeps acting in markets that do not suit his method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q27. How did Livermore later contrast his youthful impatience with his behaviour in 1915?

**A:** As a youth he let the craving for excitement override judgment. In 1915 he waited about two weeks and let a stock rise thirty points before buying, showing he had learned to fit his action to conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q28. What advantage did Livermore see in the bucket shops' automatic margin wipeouts?

**A:** The automatic close acted like a perfect stop-loss: a customer could not lose more than he put up. When he moved to real brokerages he had to replace that built-in protection with his own discipline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q29. How did Livermore adapt his tactics at Teller's Hoboken bucket shop?

**A:** He had a friend, McDevitt, trade in small lots to become a regular, then signalled him to trade heavily when he saw a break coming. He changed tactics to suit a shop that would not openly accept him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q30. What did Livermore mean when he said he "didn't have much to unlearn"?

**A:** After St. Louis he concluded he did not need to throw away everything, only to accept that stock speculation involved far more than he had realised. Adapting meant adding knowledge, not abandoning what worked.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q31. How did Livermore later view the bucket shops' refusal to take his business?

**A:** He said that if they had not shut him out he might never have stopped trading with them, and so would never have learned how much more there was to speculation. Being forced to change venues pushed him to grow.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

## Part 1 · *Reminiscences of a Stock Operator* — Chapter III

### Q32. What did Livermore mean by saying there is only one side to the market — the right side?

**A:** He meant a trader should not be permanently bullish or bearish. The aim is to be on whichever side the market is actually taking, which requires being willing to change sides.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q33. How long did Livermore say it took him to fix the "right side" principle in his mind?

**A:** He said it took him a long time. Accepting that loyalty to one side is a mistake did not come naturally; it came from repeated losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q34. What did Livermore conclude about beating the bucket shops versus beating the game?

**A:** He realised he had only been beating the shop format, not speculation itself. Mastering one environment did not mean he could handle a different one.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q35. What happened on May 9, 1901, even though Livermore correctly foresaw the panic?

**A:** The ticker ran far behind the market, so his orders filled at prices much worse than he expected. He was right about direction but his method failed under fast, disorderly conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q36. Why did the May 9, 1901 losses show a need to adapt to market speed?

**A:** His method relied on acting on the printed tape. When the tape lagged badly, the prices he saw were no longer the prices he could trade at, so a method that worked in normal markets broke down in a panic.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q37. What impulsive change did Livermore make on May 9, 1901, and how did it go?

**A:** Seeing his shorts filled at low prices, he quickly decided to cover and go long. Because fills were delayed, he paid far more than he expected — a fast reversal made without reliable information.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q38. What analogy did Livermore use for his inadequate early methods?

**A:** He said his "old shotgun and BB shot" could not do the job of a high-powered repeating rifle against big game. The tool had to change to match the bigger and different task.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q39. What did Livermore realise his game should be, instead of guessing the next few ticks?

**A:** He came to see that he should anticipate big movements rather than place small bets on the next quotations. This was a basic change in what he was trying to do.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q40. Why did partial success slow Livermore's adaptation?

**A:** Because he made money some of the time, he kept using a method that was defective in the new setting. Occasional wins hid the need to change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q41. Why did Livermore say he kept using a flawed method if it was not stubbornness?

**A:** He said he could not state his own problem to himself, and an unstated problem cannot be solved. Adapting first required diagnosing exactly what had changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q42. What was the only thing that could convince the young Livermore he was wrong?

**A:** Losing money. He said that even if someone had told him his method would not work, he would have tested it anyway. Real results, not advice, made him change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q43. How did Livermore handle his short attempts during the 1901 boom?

**A:** He knew the buying mania had to end, but every time he sold short he lost; only by getting out quickly did he avoid bigger losses. He was early, and he limited the damage by retreating fast.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q44. Why did Livermore hold Northern Pacific in 1901 when he thought most stocks were overbought?

**A:** Northern Pacific behaved as though it would go higher, so he held it against the general view in the office. He let one stock's behaviour override his broader opinion.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q45. What did Livermore say about limiting losses and indecision?

**A:** He said a man should limit his losses when wrong, but that this should not make him indecisive. Adapting quickly is different from changing one's mind constantly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q46. What did Livermore conclude about advancing only when he would not have to retreat?

**A:** He learned he must not begin to advance until he was sure he would not have to retreat, and if he could not advance he should not move at all. Flexibility includes choosing not to act.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q47. What did Livermore mean by "The game taught me the game"?

**A:** That the market itself was his teacher, and a harsh one. Each failure showed him a condition his method had not accounted for.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q48. Why did Livermore refuse to trade with price limits from his early years?

**A:** He said he was trying to beat the market, not a particular price. If he thought he should sell, he sold, rather than waiting for a fixed number that the market might never reach.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q49. How did Livermore feel in the fall of 1901 after being cleaned out again?

**A:** He was so sick of a game he could not beat that he decided to leave New York and try somewhere else. He stepped away to rethink rather than keep repeating the same approach.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q50. Did anyone help Livermore understand the difference between a bucket shop and a real brokerage?

**A:** No. He said nobody pointed out the essential differences, so he had to discover his errors on his own, at the cost of repeated losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q51. What did Livermore conclude about the need to guess right?

**A:** That the effort to guess right — and everything one must consider to do so — develops brain power. Facing uncertainty forces a trader to keep adapting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q52. How did Livermore describe trading during the 1901 boom despite his bearishness?

**A:** He made money when he bought and lost some when he sold short, so he did not profit from the boom as much as his trading should have allowed. His bearish opinion held him back from the market's actual direction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q53. Why did Livermore say he must back his opinions with money?

**A:** Because only real stakes show whether a view is sound. Paper results do not teach a trader when to change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

## Part 1 · *Reminiscences of a Stock Operator* — Chapter IV

### Q54. What did Livermore see as his "one mission" after returning home broke?

**A:** To build a stake and go back to Wall Street, the only place where he could trade heavily once his game was right. He treated the setback as a stage in a longer plan.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q55. How did Livermore keep trading when bucket shops at home refused him?

**A:** He arranged a code with a friend who placed trades on his signals, until the shop noticed and refused the friend's orders. He kept finding new routes to the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q56. How did Livermore trade at first with the five wire houses?

**A:** He traded in a small way so they would not be frightened off. He accepted smaller size to keep access while rebuilding.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q57. What were Livermore's rules for dealing with the dishonest wire houses?

**A:** He would not let them trade for him, would not follow their tips and would not believe their lies. He used them only to execute his own decisions — adapting to a bad venue without adopting its habits.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q58. How did Livermore respond when the wire houses tried old tricks to cheat him?

**A:** He devised a counter-trick using their own methods and took a point or two on a hundred shares. He adjusted his tactics to the way they operated, while keeping the punishment modest so he could keep trading.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q59. Why did Livermore say he lost his first $10,000?

**A:** Because he traded out of season: when his system did not apply, he gambled instead, hoping to win rather than knowing he should. He kept trading when conditions did not suit his method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q60. What is the difference between hoping to win and knowing you should win, in Livermore's analysis?

**A:** Knowing you should win means trading only when conditions match what your method was built for. Hoping means trading anyway when they do not.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q61. What did stepping away from New York teach Livermore?

**A:** He said he had time to think calmly about his foolish plays, and that one can see the whole better from a little distance. Distance helped him see what he needed to change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q62. How did Livermore sort his losses when preparing his third attempt on Wall Street?

**A:** He separated losses he understood — gambling out of season and the lagging tape of May 9 — from ones he had not yet explained. Classifying mistakes showed him which parts of his method needed to change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q63. What did Livermore say losing everything teaches?

**A:** That nothing teaches what not to do like losing all you have — and once you know what not to do, you begin to learn what to do. Severe losses forced him to revise.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q64. What did Livermore first blame for his poor results in New York, and how did his view change?

**A:** He argued that nobody could beat the game because brokers gave poor execution. He later recognised that this missed the deeper cause: his method did not fit the real market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q65. How did Livermore manage his trade size at the New Haven bucket shop?

**A:** He began very conservatively and increased his line only as he won. Size followed results rather than confidence.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q66. How did Livermore balance living well with building a stake?

**A:** He lived well but always saved something, so that he would have capital ready when the chance to return to Wall Street came.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

## Part 1 · *Reminiscences of a Stock Operator* — Chapter V

### Q67. Why did Livermore think most "tape-worms" fail?

**A:** He suspected they suffer from over-specialisation — a "highly expensive inelasticity." They apply one narrow method mechanically and cannot adjust when conditions change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q68. What does Livermore's phrase "highly expensive inelasticity" mean?

**A:** It describes a trader whose method cannot bend. Because markets are not all mathematics, a rigid approach becomes costly when the market behaves differently from the past.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q69. What did Livermore mean by judging a stock's "behaviour"?

**A:** He said tape reading involves more than arithmetic: you watch whether a stock acts according to precedent. If it does not, that change in behaviour is itself the warning.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q70. What is Livermore's rule "No diagnosis, no prognosis. No prognosis, no profit"?

**A:** If a stock is not acting right and you cannot tell what is wrong, you cannot predict its direction, so you should not stay committed. Unexplained change calls for caution.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q71. What did Livermore call the change of supreme importance in his development?

**A:** The change in his attitude toward the game: from betting on small fluctuations to anticipating major advances and declines. He described this as the turning point.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q72. What was the difference between stock gambling and stock speculation for Livermore in Chapter V?

**A:** Gambling was betting on the next fluctuations; speculation was anticipating moves based on conditions. He called failing to grasp this difference the main problem in his third New York attempt.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q73. How did Livermore widen his studies after the bucket-shop years?

**A:** He began studying trade reports, railroad earnings and financial and commercial statistics, looking much further back than an hour of tape. He added new information to match the larger game.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q74. What did Livermore say all a man needs to know to make money?

**A:** How to appraise conditions. He argued that even a world war cannot stop a bull market when conditions are bullish, or a bear market when they are bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q75. What did old Mr. Partridge mean by "You know, it's a bull market!"?

**A:** That the overall market phase should decide how you act. In a bull market, selling on reactions risks losing your position in the main move.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q76. Why did Partridge refuse to sell his Climax Motors on a reaction?

**A:** Because it was a bull market; selling would mean losing his position and the big gain from the main trend. He matched his behaviour to the market's phase instead of to each fluctuation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q77. What mistake did Livermore make by following the "elder statesmen" in a bull market?

**A:** He took profits and waited to buy back on reactions that never came, then watched his stock rise another ten points. He was using tactics suited to a choppy market in a strongly trending one.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q78. What did Livermore learn about taking small profits in a bull market?

**A:** That you never grow poor taking profits, but neither do you grow rich. In a strong trend, small-profit habits from other conditions cut the gains far below what being right deserved.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q79. Where did Livermore say the big money lies?

**A:** In the main movements, not the individual fluctuations — in sizing up the whole market and its trend. This was the adjustment that let him profit from being right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q80. What did Livermore conclude about Partridge after studying his behaviour?

**A:** That the old man was wise. Partridge had evidently suffered the same weakness as a young man and had changed his habits to avoid the temptation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q81. Why did Livermore say being right is "no trick at all"?

**A:** Because early bulls and early bears are common. The hard part is acting on being right in the way the current market requires — sitting tight through the move.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q82. What happened to the mathematician who traded with correlation charts?

**A:** Livermore heard he won regularly for years until World War I knocked all precedents "into a cocked hat," and he and his followers lost heavily. A method built only on past patterns failed when conditions changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q83. What does the mathematician's story teach about relying on historical patterns?

**A:** That patterns work only while the underlying conditions stay similar. When something new like a world war changes the environment, a trader who cannot adjust loses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q84. What did Livermore think of chart readers?

**A:** He said charts help people who can interpret them, but the average chart reader becomes obsessed with the idea that dips and peaks are all there is. That fixation ignores changing conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q85. What did Livermore learn from "partial victory"?

**A:** That there is as much to learn from partial success as from defeat — for example, being right on the market but not making as much as he should. Success also shows where the method needs adjusting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q86. What did Livermore say about trying to catch every fluctuation?

**A:** That ignoring the big swing to jump in and out was fatal to him, because no one can catch every fluctuation. He had to change from chasing small moves to holding for large ones.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q87. How did Livermore say a trader should judge when a bull market is ending?

**A:** By watching for a reversal in general conditions, using brains and vision. The decision to change position should come from changed conditions, not from impatience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q88. What did Livermore call "the most expensive eighths in the world"?

**A:** The first and last eighth of a move. Trying to catch the exact turn is costly; it is better to change position once the turn is clear.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q89. Why did Livermore stress studying mistakes from his early years?

**A:** Because they were the same mistakes the average speculator makes year after year. Understanding them was the first step to changing how he traded.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q90. Why did Livermore say speculation is not all mathematics?

**A:** Because a stock's behaviour, and the conditions behind it, change. A purely mathematical approach cannot judge when precedent no longer applies.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q91. What did James R. Keene reportedly say about a chart system's speed?

**A:** According to what Livermore heard, Keene said the chart was right but too slow for practical use in an active market — a method can be correct but unsuited to conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q92. Why did Livermore say he never let pleasure interfere with business?

**A:** Because when he lost, he wanted it to be because he was wrong, not because he was tired or distracted. A clear mind is needed to notice changes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

## Part 1 · *Reminiscences of a Stock Operator* — Chapter VI

### Q93. What unusual urge did Livermore have during his 1906 Atlantic City vacation?

**A:** Although it was a bull market and he was out of stocks, he felt a strong urge to sell Union Pacific short. He acted on a sense that conditions were about to change before he could explain it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q94. How did Livermore respond when his friend questioned the Union Pacific short?

**A:** His friend was bullish and asked why he was selling. Livermore could not justify it logically, but he trusted the feeling and kept selling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q95. What did Livermore do when the market did not fall at first after the San Francisco earthquake?

**A:** He increased his short position, believing the market had not yet understood the disaster's consequences. New information strengthened his view, so he added.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q96. Why does Livermore's reaction to the 1906 earthquake show adaptation to news?

**A:** He judged that the earthquake changed basic conditions even though prices had not yet adjusted. He acted on the change in conditions instead of waiting for the tape to catch up.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q97. What did Livermore observe about how the public responds to news?

**A:** He said the public does not respond to news independently; its reaction depends on the state of the market and of other people's minds. The same news can have different effects in different conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q98. What mistake did Livermore make at Saratoga in the summer of 1906?

**A:** He had read Union Pacific as a buy, but his broker Ed Harding talked him out of it and onto the short side. The company then declared a large dividend and the stock rose.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q99. Why did Livermore call the Saratoga Union Pacific loss a cheap lesson?

**A:** Because it taught him to follow his own reading rather than a broker's suspicions, and because the tape still said higher prices. He returned to the side the market was showing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q100. How did Livermore switch sides in Union Pacific during 1906?

**A:** He was short before the earthquake, later read the stock as a buy, and went long. Changing sides in the same stock followed the change in what the tape showed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q101. What did Livermore say he really gained from the 1906 Union Pacific episodes?

**A:** Confidence in his own judgment — enough finally to drop his old method of trading. The experience pushed him to a new approach.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q102. What broader shift in Livermore's thinking began after 1906?

**A:** He moved from focusing on individual stocks and quick moves to studying general market conditions. He called this a promotion to a higher grade in the school of speculation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q103. What did Livermore say happened when he argued himself out of an impulse to sell?

**A:** He said that whenever he talked himself out of the impulse and stood pat, he usually regretted it. Experience made him more willing to act on early signs of change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q104. What did some of Livermore's friends say his "hunches" really were?

**A:** Some told him it was not a hunch but the subconscious mind at work. In adaptability terms, his experience was noticing a change before he could put it into words.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

## Part 1 · *Reminiscences of a Stock Operator* — Chapter VII

### Q105. How did Livermore test whether a trade was right before committing fully?

**A:** He began with part of his intended position and watched the market's reaction. If the first purchase did not show a profit, he did not add, treating it as a sign his judgment was wrong for now.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q106. Why is a test position a tool for adaptability?

**A:** It lets the market confirm or reject an idea at small cost. If conditions turn out different from what he expected, he can change course without a large loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q107. How did Livermore build positions in a rising market?

**A:** He bought on a rising scale, never on a scale down, adding only as the price confirmed his judgment. His position size grew only as the evidence improved.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q108. How did Livermore use test orders when he was unsure of a stock's direction?

**A:** He placed an initial order and watched. If the price moved against him or the market absorbed his order poorly, he considered himself wrong for the time being and got out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q109. What did Livermore say about selling a large position?

**A:** That nobody can sell unless someone wants to buy. A big operator must sell when a market exists to absorb his stock, not just when he wants to — he must adapt his exit to available demand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q110. Why did a big operator have to adapt differently from a small trader in Livermore's view?

**A:** A small trader can get in and out easily, but a large position needs buyers or sellers on the other side. The bigger the line, the more the trader must time actions around market liquidity.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q111. What does the Deacon S. V. White story illustrate about adapting to information?

**A:** When told Havemeyer was buying Sugar, the veteran did not simply act on the tip; he tested and watched how the stock behaved. He let the market's response decide what to do.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q112. What did Livermore say it took him years to learn about timing?

**A:** How much depends on beginning at exactly the right time. He said learning it cost him hundreds of thousands of dollars.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q113. Why did Livermore warn against pyramiding without confirmation?

**A:** Pyramiding can make big money, but adding without the market's confirmation means increasing exposure in conditions you have not verified. It is dangerous when the trend may already be changing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q114. What did Livermore say about buying the whole line at once?

**A:** That a speculator should never do it. Building gradually leaves room to stop if the market proves him wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q115. How did the way Livermore's orders were filled tell him whether he was right?

**A:** If he had to pay up as the stock rose and it held through reactions, the manner of filling confirmed he was right. A poor fill pattern signalled a change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

## Part 1 · *Reminiscences of a Stock Operator* — Chapter VIII

### Q116. What did Livermore gain from the Saratoga experience, according to Chapter VIII?

**A:** Greater independence: he stopped letting others' opinions and rumours sway him, having seen that his own reading was more accurate.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q117. What did Livermore call his one steadfast prejudice?

**A:** A prejudice against being wrong. Unlike people who are bullish because they own stocks, he tried to hold no bias except the wish to be right — which meant being free to switch sides.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q118. Did Livermore prefer the bull side or the bear side?

**A:** Neither. He said the bear side appealed to him no more than the bull side. Having no preference let him follow whichever side conditions favoured.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q119. What simple conclusion did Livermore draw once he began studying general conditions?

**A:** That the obvious thing to do was to be bullish in a bull market and bearish in a bear market. His stance should change with the market's phase.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q120. How did Livermore's focus change when he stopped being satisfied with tape reading alone?

**A:** He stopped concentrating on daily fluctuations in specific stocks and began studying general conditions to judge whether the market was in a bull or bear phase.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q121. What happened when Livermore sold short too early in the 1906–1907 bear market?

**A:** He was early several times, and the last attempt cleaned him out completely. Because he had generated so much commission business, his brokers let him keep trading.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q122. What lesson did Livermore learn about selling in bulk early in a bear market?

**A:** That even when properly bearish, it is wise not to sell heavily until there is no danger of "the engine back-firing." Early in a turn, the old trend can still reassert itself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q123. What does "the engine back-firing" mean in Livermore's bear campaign?

**A:** It means the old trend jumping back to life just after you have committed to the new one. A trader adapting to a new phase must wait until the old phase has truly lost its power.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q124. How did Livermore treat his losses from selling too early?

**A:** He studied them. They taught him that a correct opinion still needs correct timing, and he adjusted how quickly he committed to a new trend.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q125. What signal did Livermore read in railroads heavily advertising new securities?

**A:** He took it as a sign of money scarcity and financial strain — evidence that conditions were turning against a rising market. It strengthened his bearish view.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q126. How did Livermore personify market conditions in his bear campaign?

**A:** He called general conditions his "true allies." When Reading kept rising against them, he saw it as an exception that conditions would eventually correct.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q127. What did Livermore say sustains a big market swing?

**A:** Basic conditions, not manipulation by pools or financiers. A swing runs as far, fast and long as its underlying forces allow, so the trader must follow those forces.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q128. What did Livermore say about people who are bullish because they own stocks?

**A:** That many intelligent people are bullish simply because they hold stocks. He said he did not let his possessions or prior opinions decide his views — they had to come from conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q129. What analogy did Livermore use for being angry at the market?

**A:** Being angry at the market for going against you is like being angry at your lungs for having pneumonia. The useful response to an unexpected move is to adjust, not to resent it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q130. What is Livermore's saying about mistakes and owning the world?

**A:** If a man made no mistakes he would own the world in a month, but if he did not profit from his mistakes he would own nothing. Learning and adjusting are what count.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q131. How did Livermore summarise what success required in Chapter VIII?

**A:** To be right, to know it, and to act accordingly. Knowing you are right includes noticing quickly when you no longer are.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q132. How did Livermore's standing with brokers change after his bear campaign succeeded?

**A:** They stopped seeing him as a lucky Boy Plunger and began seeing a customer trading on a clear analysis of conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q133. What did Livermore say about the right moment to commit heavily to a new bear market?

**A:** Only when there is no longer danger of the engine back-firing; until then, commitments should stay modest.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q134. How did Livermore's brokers react when he was cleaned out by being early in 1906–07?

**A:** Because he had generated so much business, they let him continue trading — which gave him the chance to apply what he had learned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

## Part 1 · *Reminiscences of a Stock Operator* — Chapter IX

### Q135. How did Livermore react to a brokerage office full of bullish talk during a rally?

**A:** His own reading said the bear market was not over, so he decided to sell despite the crowd's mood. He went by conditions, not by the office atmosphere.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q136. How did Livermore handle Anaconda when it failed to perform as expected?

**A:** He had decided in advance that if it fell back to a certain level, the rise was false. When it did, he sold everything at a loss despite others' doubts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q137. Why did Livermore set the Anaconda exit level in advance?

**A:** So he would know beforehand what market behaviour would prove him wrong. Planning the exit made it easier to change course quickly when that behaviour appeared.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q138. What did Livermore say is the only thing to do when you are wrong?

**A:** To be right by ceasing to be wrong — that is, get out of the wrong position immediately.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q139. Why did the Anaconda sale convince Livermore never to trade at price limits?

**A:** Had he set a limit price, he might never have got out. His rule became: when you want to get out, get out, at whatever price the market gives.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q140. What did Livermore call his "greatest discovery" about trading?

**A:** That beyond tape reading, timing and patience, a trader must study general conditions so as to anticipate probabilities. This widened his method to fit larger moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q141. What did Livermore say is the way to make big money?

**A:** To be right at exactly the right time. A correct view is only profitable if it matches the market's current phase.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q142. How did Livermore describe the bear operation that finally paid off for him in 1907?

**A:** He said he had been right, had looked ahead and had followed a clear-cut plan — a planned campaign based on reading conditions, not a reaction to tips.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q143. What did Livermore do at the climax of the 1907 panic after his bear campaign?

**A:** In the Reminiscences account he covered his shorts and bought stocks at the height of the panic, reversing from bear to bull as conditions changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q144. Why is Livermore's switch at the 1907 bottom a key example of adaptability?

**A:** He had made his fortune on the bear side, yet when the panic reached its climax he closed his shorts and turned buyer. Past success on one side did not stop him from changing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q145. How did J. P. Morgan's role in 1907 affect Livermore's decision to stop selling, according to Wikipedia?

**A:** Morgan asked him to stop short selling; Livermore agreed and instead profited from the rebound. He adjusted to an outside request and to the changed situation it signalled.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q146. What did Livermore call the day the 1907 campaign ended?

**A:** "A day of days" — he felt he had learned what a man must do to make big money and was permanently out of the gambler class.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q147. Did learning patience change Livermore's preference for fast movements?

**A:** Not entirely. He said he had learned to be patient and sit tight, but personally still preferred fast movements. He adjusted his behaviour without changing his temperament.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q148. Why do timid traders avoid buying stocks at new highs, according to Livermore?

**A:** They dislike buying at a new record price. He had the history of such moves to guide him and was willing to buy when conditions supported a new high.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q149. What did Livermore say a speculator must be besides a student?

**A:** A speculator — study alone is not enough; he must act on what his study tells him when conditions change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q150. Why did Livermore buy Anaconda as it approached 300?

**A:** He knew from history that stocks crossing round numbers like 100, 200 or 300 for the first time often kept going. He also planned in advance how he would know if he was wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q151. What did Livermore conclude about effort after the 1907 campaign?

**A:** That success came from study, planning and execution, not luck. Adapting to conditions is work.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

## Part 1 · *Reminiscences of a Stock Operator* — Chapter X

### Q152. What is Livermore's "line of least resistance" idea?

**A:** That prices move the way that comes easiest. A speculator's job is to identify that direction and follow it, changing position when the line changes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q153. What did Livermore advise about anticipating moves in a narrow market?

**A:** Not to anticipate. Wait until the market shows by its action which way the line of least resistance runs, then commit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q154. What does an experienced trader need to know above all, according to Chapter X?

**A:** Whether it is a bull or a bear market. If he knows that, he knows whether to buy or sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q155. Why did Livermore say price level by itself should not decide whether to buy or sell?

**A:** He said stocks are never too high to buy or too low to sell. What matters is the direction of least resistance, not an opinion about what the price ought to be.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q156. What did Livermore advise about adding to a position that shows no profit?

**A:** Buy one-fifth of the full line, and if that shows no profit, do not add, because you have begun wrong. The market's response decides whether to continue.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q157. Why did Livermore tell a friend to wait for wheat to cross $1.20 before buying?

**A:** Asked why not buy at $1.14, he said he did not yet know wheat was going up at all. He waited for the market to confirm the new direction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q158. What did Livermore say a successful trader must do with his natural instincts?

**A:** Reverse them: fear that a loss may grow instead of hoping it will shrink, and hope a profit may grow instead of fearing it will vanish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q159. How does hope stop a trader from adapting, according to Livermore?

**A:** When the market goes against him, he hopes each day will be the last bad day, so he stays in a position after conditions have turned against it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q160. Why did commodity trading appeal to Livermore?

**A:** Because it rests on supply and demand and is less subject to inside cliques. The trader's job is to get the facts of present and future supply and demand and adjust as they change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Commodities & different markets

### Q161. How did Livermore build a cotton position when he was trading successfully?

**A:** He bought an initial lot, added only if the market rose a set amount, and built the full line in stages. If the first purchase showed a loss, he stopped.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q162. How did Livermore interpret a stock that pauses after an initial rise?

**A:** He said the tape that said UP did not necessarily lie because it now says NOT YET. A pause is not proof the direction has changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q163. What did Livermore say about the timing of news relative to the line of least resistance?

**A:** That if you trade along the line of least resistance, important news coming out between sessions is usually in harmony with it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q164. How does the public treat news in a bull market, according to Livermore?

**A:** Bearish items are ignored and bullish news is exaggerated. The prevailing market phase filters how news is received.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q165. What did Livermore conclude about beating the stock market as a whole?

**A:** That a man may beat a stock or a group at a certain time, but no man can beat the stock market. He must adapt to it rather than expect to dominate it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q166. What did Livermore say does "damage to the pocketbook and to the soul"?

**A:** Not losing money, but being wrong and not taking the loss. Refusing to adapt is worse than the loss itself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q167. Did becoming a millionaire make Livermore more comfortable being wrong?

**A:** No. He said money gives a trader no more comfort, because rich or poor he can make mistakes, and being wrong is never comfortable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q168. What advice did a friend give a man who held so much cotton he could not sleep?

**A:** To sell down to the sleeping point. Position size should be adjusted to a level the trader can carry with a clear mind.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q169. What did Livermore say about stock-market post-mortems?

**A:** That they don't pay dividends. The useful response to a mistake is to learn the lesson and move on, not to dwell on what might have been.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q170. What two forces did Livermore say always work for the man who is right?

**A:** Basic conditions and the men who are wrong. When the wrong side is forced to change, it pushes prices further in the right direction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q171. What stop discipline did Livermore describe one speculator using?

**A:** The trader placed a stop one point below the price of his last purchase and moved it up as the price rose, so the exit adjusted with the trend.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q172. What did Livermore say about a speculator knowingly making mistakes?

**A:** That a speculator sometimes makes mistakes and knows it, and must later work out coldly why he made them, so he can change his behaviour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q173. What did Livermore observe about how people adjust to wealth and poverty?

**A:** That a young man quickly loses the habit of being poor, but takes longer to forget he used to be rich. Adjusting downward is harder than adjusting upward.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q174. How did Livermore distinguish a speculator from an investor?

**A:** The speculator profits from price movements, not steady returns, so he must change positions as conditions change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XI

### Q175. What distinguishes the professional from the amateur, according to Livermore?

**A:** Their habitual attitude. The professional looks at the overall position and the probable course of events rather than the single trade in front of him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q176. What billiard analogy did Livermore use for thinking ahead?

**A:** He compared the trader to a professional billiard player who plans several shots ahead. A trader must anticipate how conditions will change, not only the next move.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q177. How did Livermore adapt to escape his corn short during the Stratton corner?

**A:** Using rumours that powerful Armour interests opposed Stratton, he bought corn while selling oats, expecting traders to sell corn as oats fell. He used market psychology to create the liquidity he needed to cover.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q178. Why did Livermore need a special plan to cover his corn short?

**A:** A large short in a market being cornered cannot simply be bought back without driving the price up. He had to adapt his exit to the market's structure.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q179. How did Livermore exit his July cotton position in 1908?

**A:** A New York World article claimed he had cornered cotton, setting off a buying rush that let him sell at the top. He used an unexpected burst of demand to unload a large position.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q180. What did Livermore observe about a market's capacity to absorb selling?

**A:** That a market can rise sharply and still lack the power to absorb more than a certain amount of selling. A big operator must judge that capacity before acting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q181. What is the trouble with trading on a large scale, according to Livermore?

**A:** You cannot slip out quietly as a small trader can. A big position must be sold into real demand, so the trader must adapt timing to liquidity.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q182. What did Livermore say failure to grasp the chance to get out can cost?

**A:** He warned it may cost you millions. When an opportunity to exit appears, especially in a thin market, it should be taken.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q183. What was Addison Cammack's warning, as Livermore recalled it?

**A:** "Don't sell stocks when the sap is running up the trees" — a caution against fighting a season of public optimism before conditions turn.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q184. Why did Livermore want to clear his corn short before going fishing?

**A:** He did not want to leave with an open danger hanging over him, so he planned a way to cover first.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q185. How does Wall Street judge lucky and unlucky accidents, according to Livermore?

**A:** A profitable accident is suspected, while an unprofitable one is blamed on greed — showing that outcomes are often judged unfairly after the fact.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XII

### Q186. How did Percy Thomas change Livermore's cotton position?

**A:** Thomas's bullish arguments overrode Livermore's own bearish view, and Livermore went heavily long cotton. He changed his position because of persuasion, not because conditions changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q187. What is the difference between adapting to conditions and being persuaded, in the Percy Thomas episode?

**A:** Adapting means changing when the market's behaviour changes. With Thomas, Livermore changed because of another man's arguments while the market was telling him otherwise.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q188. What did Livermore do wrong with his wheat and cotton positions?

**A:** He sold the wheat that showed a profit and kept the cotton that showed a loss, even buying more cotton. He did the opposite of what the market was showing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q189. What rule did Livermore break in the Percy Thomas episode?

**A:** Always sell what shows a loss and keep what shows a profit. The market's verdict on each position should decide which to keep.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q190. What did Livermore call one of the greatest speculative blunders?

**A:** Trying to average a losing game — adding to a position the market is going against.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q191. What did Livermore mean by being persuaded "into holding up the market"?

**A:** Instead of taking his loss in cotton, he bought more to keep the price from falling. He fought the market rather than adjusting to it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q192. How did accepting Percy Thomas's facts lead Livermore astray?

**A:** Once he accepted Thomas's facts, his own conclusions naturally matched Thomas's. He stopped testing those facts against what the market was doing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q193. What "dangerous enemy" did Livermore say cost him millions to discover?

**A:** His susceptibility to a magnetic personality expressed through a brilliant mind. It made him abandon his own reading of conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q194. Why did Livermore find the Percy Thomas mistake so inexcusable?

**A:** Because with twelve or fourteen years of experience he still did the wrong thing. Experience does not protect a trader who stops listening to the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q195. What did Livermore conclude about immunity to persuasion?

**A:** That you can never rely on there being only one remarkable salesman, or on complete immunity from personality. A trader must keep testing every view against market behaviour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q196. Why is trading to pay a specific bill dangerous, according to Livermore?

**A:** Because the trader needs a profit now and cannot wait for suitable conditions, so he takes risks unsuited to the market. Need replaces judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XIII

### Q197. How did Livermore describe his state of mind after losing his fortune in 1908?

**A:** He said he was broke, wrong, sick, nervous and unable to reason calmly — the frame of mind in which no one should trade. He recognised that his own condition had changed, not just the market's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q198. Why did Livermore fear trading small after 1908?

**A:** He was used to swinging lines of over a hundred thousand shares and feared he would not judge well trading in small size. Shrinking his scale was an adjustment he was not sure he could make.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q199. Why did Livermore doubt he would know when to take profits on small trades?

**A:** After years of big profits on big lines, he was not sure he would recognise the right moment on a small position. A different size changes how a trader must judge exits.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q200. What gap in his knowledge did Livermore recognise after the 1908 disaster?

**A:** He had learned a lot about speculation but not nearly as much about human weaknesses, including his own. He added self-knowledge to what he needed to adapt.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q201. What did Livermore say about the reliability of the human mind?

**A:** That no mind works with equal efficiency at all times. He learned he could not trust himself to stay unaffected by circumstances, so he had to watch his own condition as well as the market's.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q202. Why did Livermore leave New York after the 1908 losses?

**A:** He was not in good trading condition and hoped a change of scene would help him recover his balance. Changing his surroundings was part of adapting to setback.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q203. How did Livermore begin trading in Chicago after 1908?

**A:** A firm that trusted his ability let him trade in a small way, and he started very conservatively, accepting that rebuilding would take longer.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q204. How quickly did Livermore regain his skill at Williamson & Brown?

**A:** He feared he had lost the knack, but in about three weeks he turned the $25,000 advanced to him into a profit of $112,000.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q205. How did Williamson override Livermore's Chesapeake & Atlantic short?

**A:** Williamson covered the short without asking and went long, saying he knew something Livermore could not. Out of gratitude, Livermore went along.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q206. What did Livermore call his undoing at Williamson & Brown?

**A:** Letting his judgment be subordinated to Williamson's wishes. His feelings, not market conditions, decided his position.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q207. What did Livermore conclude about gratitude in trading?

**A:** That a decent man cannot help feeling gratitude, but must not let it tie up his judgment. A trader must stay free to act on what conditions show.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q208. What were Livermore's "long lean years"?

**A:** 1911 to 1914, when the market flattened out, there was no money to be made, and he fell further into debt. Conditions did not suit his style of trading.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q209. What does "Noblesse oblige — but not in the stock market" mean?

**A:** Obligations of honour and gratitude should not decide trading actions. The market does not reward loyalty, so decisions must follow conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q210. How did Livermore finally realise Williamson had been using him?

**A:** After his debts were wiped out several times without explanation, he looked at his case from a different angle and understood Williamson's purpose. Changing perspective revealed what had been hidden.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q211. How did Livermore regard money lost in the market as tuition?

**A:** He considered he had learned something whenever he lost money; a man must have experience and must pay for it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q212. Why did Livermore say he should have insisted on repaying Williamson's $25,000?

**A:** Because the debt of gratitude later stopped him from acting on his own judgment. Staying free of obligations keeps a trader free to adapt.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q213. What did Livermore say hurt more than the money in the Williamson years?

**A:** The lost opportunity: money can be made back, but a chance like the one he missed does not come every day.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XIV

### Q214. How did Livermore describe the flat markets of his lean years?

**A:** As a market where "not even a skunk could make a scent" — no profit available however carefully he traded. Such conditions did not suit his method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q215. Where did Livermore place the blame during his struggling years?

**A:** He convinced himself that whatever was wrong was wrong with him and not with the market. That made the problem something he could change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q216. What did Livermore identify as the main obstacle during his debt years?

**A:** Worry over his debts, which kept him from thinking and trading clearly. He saw that his own circumstances had to change before his trading could.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q217. Why did Livermore decide to go through bankruptcy around 1914?

**A:** To free his mind from the burden of debt so he could trade properly again, despite the shame he attached to bankruptcy. He changed his situation to restore his ability to trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q218. What did Livermore realise his problem called for in 1914?

**A:** Not reading the tape but reading himself. He concluded he could accomplish nothing useful while he was worried.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q219. Why did Livermore stay away from his broker's office for weeks in 1915?

**A:** He feared that, knowing he could buy five hundred shares, he would trade at the wrong time or in the wrong stock. He removed the temptation until conditions were right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q220. Why did Livermore wait for Bethlehem Steel to cross 100 before buying in 1915?

**A:** He was nearly certain it would rise, but he had to win on his first trade, so he waited for the confirmation of its crossing par.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q221. Why was the 1915 comeback described as the most critical period of Livermore's career?

**A:** If he failed, he did not know where or when he might get another stake. With so little capital, he had to adapt by being exceptionally selective.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q222. What did Livermore say about the importance of starting right?

**A:** That there is a great deal in starting right; after the Bethlehem trade he did so well you would hardly believe it was the same man.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q223. What is Livermore's saying about "marrying" one side of the market?

**A:** A man does not have to marry one side of the market till death do them part. He should switch from bull to bear, or bear to bull, when conditions change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q224. Did past profits from one side of the market earn Livermore's loyalty?

**A:** No. He said a bull or bear market having been generous to him was no reason to stay on that side once he received the warning to get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q225. How did Livermore say bull markets end?

**A:** Not in one grand blaze or with a sudden reversal. A market often stops being a bull market long before prices in general begin to break.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q226. What warning sign told Livermore the 1916 bull market was over?

**A:** The leading stocks, one after another, reacted several points from their tops and, for the first time in months, did not come back.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q227. How did Livermore trade the transition from bull to bear in 1916?

**A:** He shorted the former leaders that had stopped advancing and bought the new leaders; when those also stalled, he sold them and shorted them too.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q228. Why didn't Livermore turn fully bearish as soon as he saw the 1916 bull market ending?

**A:** He saw no sense in being "more royalist than the king," especially too soon. The tape showed only scouts of the bear army, so it was a time to get ready, not to commit fully.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q229. How large was Livermore's short line during the 1916 turn, and why?

**A:** He built it gradually over about a month to sixty thousand shares — not heavy, he said, because the market was not yet definitely bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q230. How did Livermore adjust as the 1915–1916 bull market weakened?

**A:** He shorted stocks that had stopped advancing while keeping longs in stronger ones, and moved entirely bearish once the market had clearly turned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q231. What did Livermore learn about covering very large short positions?

**A:** That even in a bear market he could not always cover a huge line, such as 120,000 shares, without pushing the price up against himself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q232. When did Livermore say it is wise to cover shorts in a bear market?

**A:** Whenever complete demoralisation suddenly develops. A panic offers the liquidity a large short needs to exit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q233. What did Livermore advise about selling at the top?

**A:** Never try to sell at the top. Sell after a reaction if there is no rally — wait for evidence that the trend has changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q234. How did Livermore respond when unexpected news broke the market in his favour?

**A:** He covered his shorts at once. When something you did not count on happens in your favour, you should use the opportunity a kindly fate offers.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q235. Why did Livermore lose on cotton when the German peace note surprised the market?

**A:** In stocks and wheat he was positioned with the line of least resistance, so the surprise helped. In cotton he had bet on an outside event, so the same news hurt.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q236. How did Livermore view lucky accidents in the market?

**A:** He said that in thirty years he had found that such accidents usually run along the line of least resistance he had based his position on.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q237. What did Livermore say about history repeating in Wall Street?

**A:** That nowhere does history repeat so often or so uniformly. Recognising which pattern is returning helps a trader adapt at the right time.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q238. What must a trader know besides conditions and precedents, according to Chapter XIV?

**A:** Himself. He must provide against his own weaknesses, which can stop him from adapting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q239. Why did Livermore buy annuities and set up trusts after recovering?

**A:** He knew he would spend or risk anything he could reach, so he locked money away where market losses could not touch it. He adapted his finances to his own weaknesses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q240. How did Livermore plan to repay his creditors after his comeback?

**A:** Not a little at a time, but in full to all at once. So he kept trading as big as possible while the market was favourable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q241. What did Livermore say the tape owes a trader when a stock moves against the trend?

**A:** Only a signal. The trader should not expect the tape to explain; he should listen for it to say "Get out!"

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q242. What reasoning gave Livermore hope during his debt years?

**A:** The only way out was successful trading. He had built a small stake into a fortune before, and sooner or later the market would offer another chance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q243. Why did Livermore need adequate capital to trade calmly, according to Chapter XIV?

**A:** Without enough margin he could not afford the small losses that come with testing the market, and so could not trade dispassionately.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q244. How did Livermore watch for the end of the 1915–16 bull market?

**A:** With eyes open but without fixating on one place; he was not trying to guess where the warning would come from.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q245. What did Livermore say about the frequency of history repeating?

**A:** That nowhere does it repeat so often or so uniformly as in Wall Street.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q246. How did Livermore describe the bear market's early signs in 1916?

**A:** He said the tape showed only patrols of the bear army — enough to get ready, not enough to commit fully.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XV

### Q247. What did Livermore rank high among the hazards of speculation?

**A:** The unexpected — or even the "unexpectable." Some changes cannot be foreseen and must simply be dealt with.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q248. How did Livermore regard his long coffee position during World War I?

**A:** After holding it for months without result, he came to consider it more of an investment, convinced that shrinking supplies would lift prices.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Commodities & different markets

### Q249. What new hazard did the coffee episode show Livermore?

**A:** Government price-fixing, prompted by accusations of profiteering, wiped out his coffee profits just as they appeared. Political and public pressure could change the rules mid-trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q250. How did Livermore react to losing his coffee profit to government action?

**A:** He remained convinced his analysis had been right. What angered him was losing the reward because of an intervention, not a market move.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q251. How did Livermore treat losses from truly unforeseeable events?

**A:** Much like damage from an inconvenient storm — part of the gamble of life. He did not hold grudges over what he could not have foreseen.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q252. How did Livermore respond after nine months of losses on coffee?

**A:** Believing his view was sound and only his timing wrong, he sold out at a big loss and then bought three times as much in later-dated contracts. He adjusted timing while keeping the thesis.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Commodities & different markets

### Q253. What did Livermore believe about certainty in speculation?

**A:** That you cannot be dead sure of anything. A trader must leave room for being wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q254. How did Livermore describe the size of his commitments relative to his means?

**A:** He said he traded within his means and always left an ample margin of safety, so unexpected events could not ruin him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q255. When did Livermore say a profit can be counted safe?

**A:** Only when it is deposited in your bank. Until then, conditions — including outside interventions — can still change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q256. Whose recipe for success did Livermore cite about sticking to facts?

**A:** Bernard Baruch's: stick to facts and facts only, and act accordingly. When facts change, actions should change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q257. Why did Livermore say he loses money?

**A:** Because he sometimes does not see all the facts clearly or early enough, or does not reason logically. Being wrong means the facts had moved beyond his view.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q258. How did Livermore describe so-called battles of business?

**A:** Not as fights between people, but as tests of business vision — who reads the changing situation better.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q259. What did Livermore say no reasonable man objects to?

**A:** Paying for his own mistakes. He objected only to losing because of unfair intervention.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XVI

### Q260. Why did Livermore call trading on tips the height of foolishness?

**A:** Because a tip gives you someone else's view without the means to know when it stops being true. You cannot adapt a position you do not understand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q261. What did Livermore say really drives tip-takers?

**A:** Hope combined with unwillingness to do any thinking. Without their own analysis, they cannot notice when conditions change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q262. What alternative to tips did Livermore advocate?

**A:** Personal investigation and independent judgment, so that the trader can recognise for himself when a situation changes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XVII

### Q263. What did Livermore say gives "the best tips of all"?

**A:** Observation. Watching how the market actually behaves lets a trader notice changes before they are explained.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q264. On what four things did Livermore say a successful trader depends?

**A:** Observation, experience, memory and mathematics. Together they let him recognise familiar situations and respond quickly to new ones.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q265. Why did Livermore buy U.S. Steel heavily at the start of a bull move but hold back on Utah Copper?

**A:** Steel "acted right" and confirmed his judgment, while Utah Copper acted poorly. He adjusted his exposure stock by stock according to behaviour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q266. How did Livermore treat a stock that lagged its group in a bull market?

**A:** When Chester Motors failed to move with its group, he took the delay as a warning and sold. A stock out of step with its group signals something different is happening.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q267. What rule about group leaders did experience teach Livermore?

**A:** To beware of buying a stock that refuses to follow its group leader.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q268. What does "When the man who ought to want a stock doesn't want it, why should I want it?" mean?

**A:** If those best placed to value a stock are not buying it, conditions for it have probably changed, and an outsider should not buy either.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q269. Why did Livermore say a trader must bet on probabilities rather than the unexpected?

**A:** However often the unexpected happens, he cannot bet on it. He must anticipate probabilities and rely on experience to react when something unexpected occurs.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q270. What lets a trader act instantly when the unexpected happens?

**A:** Years of practice, constant study and remembering — which prepare him to act on the spot whether the expected or the unexpected arrives.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q271. How did Livermore describe watching for the end of a bull market?

**A:** He did not look for the end on a fixed date, which was beyond his power; he was always on the watch for the warning, which had become a habit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q272. When did Livermore say the opportunity to make profits real usually comes?

**A:** Usually at the end of the move, and recognising it is a matter of experience rather than tape reading or a hunch.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q273. What medical analogy did Livermore use for reading market behaviour?

**A:** Market behaviour is like a patient's temperature and pulse — signs an experienced practitioner reads to judge a changing condition.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q274. How did Livermore describe the habit of keeping informed?

**A:** Like a physician keeping up with science, a wise trader never stops studying general conditions, so he notices changes early.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q275. What railroad image did Livermore use for getting out of danger?

**A:** If he saw a train coming at sixty miles an hour, he would sidestep rather than keep walking on the ties — without patting himself on the back.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q276. What did Livermore say can and cannot be passed on to others?

**A:** Knowledge can be passed on, but experience cannot. Each trader must build his own ability to recognise changed conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q277. Why do experienced traders seem to act on instinct?

**A:** Like a seasoned physician, they diagnose from years of observation and act at once, so it looks instinctive. It is really fast recognition of a changed situation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q278. What tape behaviour convinced Livermore a stock was strong?

**A:** Heavy selling followed by only a brief dip and then a quick rally to a new high. Behaviour that changed from this pattern would warn him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q279. What did Livermore mean when he said a trader must not expect the tape to become a lecturer?

**A:** That the market gives signals, not explanations. A trader adapts by responding to the signal.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV, XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XVIII

### Q280. How did Livermore behave when insiders tried to squeeze his Tropical Trading short?

**A:** He stood pat because he knew his position was sound and conditions supported it. Not every adverse move requires a change of position.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q281. Was Livermore permanently bearish on Tropical Trading after his short profit?

**A:** No. When he later saw a shift in buying behaviour, he went long and profited as it rose — switching sides as the evidence changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q282. What did Livermore call his strongest ally against shrewd insiders?

**A:** Conditions. The insiders were able men, but facts are facts, and conditions are the strongest allies of all.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q283. What told Livermore whether his position was correct?

**A:** Not the market's direction at any moment, but the character of the advance or decline. He judged the quality of the move, not just its direction.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q284. How did Livermore, quoting Dickson G. Watts, define courage?

**A:** As confidence to act on the decision of one's mind. Adapting requires the courage to act once a new conclusion is reached.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q285. Why did Livermore say he could not fear being wrong?

**A:** Because he did not consider himself wrong until the market proved him wrong. He changed position when evidence arrived, not on worry alone.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q286. How did Livermore counter the Tropical Trading insiders' rally?

**A:** He sold short a related company's stock, expecting the pressure to weigh on Tropical Trading. He adapted his tactics to the insiders' manoeuvre.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q287. What did Livermore remind himself his business was when he caught himself judging others?

**A:** To trade — to stick to the facts in front of him, not what he thought others should do.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XIX

### Q288. What did Livermore say remains valuable despite changes in market methods?

**A:** The study of speculators' psychology. Weapons change, but strategy remains strategy — on the exchange as on the battlefield.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q289. What does Livermore's "weapons change, strategy remains" idea mean for adaptability?

**A:** Tools, rules and tactics evolve, so a trader must update his methods. But human behaviour repeats, so the underlying strategy of reading people and conditions still applies.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q290. Did Livermore think the tactics of Daniel Drew and Jay Gould still worked in his day?

**A:** He considered them largely obsolete under modern conditions, though the greed and fear behind them remained.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q291. What did Livermore note about old manipulative devices such as wash sales?

**A:** That they had been outlawed, though they had been used and sometimes backfired. Changes in rules made old methods unusable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q292. What assumption did Livermore say underlies successful speculation?

**A:** Quoting Thomas F. Woodlock, that people will continue to make the mistakes they made in the past. Behaviour is stable even when rules change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XX

### Q293. Which qualities of a great speculator did Livermore see in James R. Keene?

**A:** He did not argue with the tape, was fearless but not reckless, and could turn around in a twinkling if he found he was wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q294. Why did Livermore admire Keene's ability to "turn around in a twinkling"?

**A:** Because fast reversal when evidence changes is rare. Keene did not let pride hold him in a position the market had turned against.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q295. Did Livermore follow a rigid system as a manipulator?

**A:** No. He said he had no inflexible system, and changed his terms and methods according to circumstances.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q296. What was Livermore's rule when a manipulated stock stops acting as it should?

**A:** Quit. Don't argue with the tape or try to lure the profit back — quit while quitting is good and cheap.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q297. What did Livermore never forget while manipulating a stock?

**A:** To be a trader: he followed the line of least resistance either way, just as he would with his own positions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q298. What strategy-versus-tactics distinction did Livermore draw in describing Keene?

**A:** Strategy is the long-range plan; tactics are the day-to-day decisions made in response to the market. Tactics must adapt even when strategy stays fixed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q299. When does a manipulation end, according to Livermore?

**A:** When the stock stops responding as intended. The market's response is the final judge, even for a manipulator.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q300. How did Livermore describe the 1901 boom market Keene worked in?

**A:** As a boom and a state of mind not likely to be seen again. Methods that worked then could not be expected to work in different conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q301. What did Livermore say about men whose "gait" is quicker than the crowd's?

**A:** That they lead no matter how much the crowd changes. Adaptable traders stay ahead because they adjust faster than the public.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q302. What did Livermore say about the rewards of manipulation in his day compared with Keene's?

**A:** They were smaller because the work was no longer pioneering. A changed market offered smaller rewards for the same skill.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q303. What did Livermore say about selling stock on a decline?

**A:** That it was surprising how much stock can be sold on the way down. He adapted his selling method to who was buying in falling markets.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q304. What did floor traders want, according to Livermore?

**A:** Activity and quick profits. A manipulator had to adjust his methods to what floor traders would respond to.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXI

### Q305. What did Livermore treat as a sufficient signal to sell during a manipulation?

**A:** A stock's failure to respond to buying. He said you need no better tip to sell.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q306. Why did Livermore prefer a stock to fall on the pool's own selling rather than later?

**A:** He said it is better for it to go down now on the pool's selling than to break next month on someone else's. Acting early on a change limits damage.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q307. What misconception about manipulators did Livermore correct?

**A:** That a manipulator can do anything. He said flatly that he can't — even he must work with conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q308. How do promoters often react when the market defies them, according to Livermore?

**A:** Surprisingly often they behave peevishly, take it as a personal slight and lose money by losing their temper. Resentment blocks adaptation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q309. Why do the public and promoters miss the end of booms?

**A:** Being human, they do not want to see the end; the top is never in sight when hope clouds the view.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q310. How does the average man's idea of a stock's top keep shifting?

**A:** He thinks 30 is the top, then 50, then 75. He thinks of prices rather than conditions, so his targets move instead of his judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q311. Why did Livermore say there is never much money in doing things "wrong end to"?

**A:** Because acting against the market's natural flow is costly; methods must fit how the market is behaving.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXII

### Q312. What mistake did the Consolidated Stove promoters make?

**A:** They misjudged conditions and overestimated the public's appetite, assuming early oversubscription meant the market would easily absorb more stock.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q313. What did Livermore realise about the Consolidated Stove stock he agreed to sell?

**A:** That it had to be sold in a bull market that was about to end. He had to plan the sale around the changing phase of the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q314. Why did Livermore sell a large holding on the way down rather than first pushing the price up?

**A:** On the way down he could reach buyers who think a stock is cheap when it is well below its recent top. He adapted his selling method to the conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q315. What did Livermore observe about bankers' behaviour when the war boom ended?

**A:** Friends were suddenly asked to repay loans as though they had never played golf with the bank president. Credit conditions changed and relationships did not prevent it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q316. What did Livermore say the absence of inside support usually signals?

**A:** It is generally a pretty good bear tip — the people closest to the stock no longer support it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXIII

### Q317. How had Wall Street changed in Livermore's view by the early 1920s?

**A:** Bucket shops were gone and regulation was stronger, but trading had become more complex. A trader had to understand more to succeed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q318. Did Livermore believe speculation could be stopped by warnings?

**A:** No. He said speculation will never disappear and cannot be checked by warnings. Traders must adapt to it rather than wish it away.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q319. What did Livermore say about guessing wrong despite experience?

**A:** That plans miscarry because the unexpected and even the unexpectable happens. Experience reduces mistakes but cannot remove them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q320. What did Livermore conclude about a stock that keeps falling?

**A:** That something is wrong with it — with the market for it or with the company. A persistent decline is a signal to reassess.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q321. Why did Livermore call the belief in bear raids a costly misconception?

**A:** Because it leads people to blame raids instead of recognising real changes in a company's conditions, so they hold losing stocks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q322. When can a bear make big money shorting a stock, according to Livermore?

**A:** Only when the stock is too high — that is, when conditions do not support its price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

## Part 1 · *Reminiscences of a Stock Operator* — Chapter XXIV

### Q323. How far ahead of actual conditions did Livermore say the market moves?

**A:** Six to nine months. Traders must adjust to coming conditions, not present ones.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q324. How did Livermore recognise that a stock's trend had turned down?

**A:** When, after a long steady rise, it slowly began to fall with only small rallies, the line of least resistance had changed from up to down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q325. What did Livermore say keeps a stock rising?

**A:** Continuous buying. When the buying stops, the conditions behind the rise have changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q326. Can experience make speculation completely safe, according to Livermore?

**A:** No. However experienced a trader is, losing plays are always possible, because speculation cannot be made 100 per cent safe.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q327. Why should brokers not dwell too much on present conditions, according to Livermore?

**A:** Because the market discounts the future; what matters is how conditions are likely to change over the coming months.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

## Part 2 · *How to Trade in Stocks* (1940) — Preface by Edward Jerome Dies

### Q328. How did Edward Jerome Dies describe Livermore's study of economic conditions?

**A:** In the preface to How to Trade in Stocks, Dies said that for forty years Livermore studied world and domestic economic conditions with almost fanatical intensity — the basis for adapting to changing markets.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q329. What did Dies say was Livermore's "science"?

**A:** Correctly anticipating price movements. Anticipation means adjusting before conditions are obvious to everyone.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q330. What thought experiment did Dies use to show confidence in Livermore's adaptability?

**A:** He said Livermore could be stripped of every dollar, given a small brokerage credit and locked in a room with tickers, and within a few active months he would rebuild. The point was that his skill moved with him whatever his circumstances.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Rebuilding after ruin & comebacks

### Q331. Did Dies think chance drove Livermore's market moves?

**A:** No. He wrote that blind chance never entered into them; each move was backed by talent, study and judgment about conditions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q332. How did Dies describe Livermore's reputation as a plunger?

**A:** He agreed Livermore had made Wall Street blink with his operations, but insisted each move rested on study rather than recklessness.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

## Part 2 · *How to Trade in Stocks* (1940) — Ch. I, "The Challenge of Speculation"

### Q333. What did Livermore say about markets versus opinions in 1940?

**A:** That markets are never wrong but opinions often are. An opinion is worthless unless the market acts in line with it — so opinions must give way when the market disagrees.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q334. What should a trader do when a stock does not act as anticipated, according to Livermore's 1940 book?

**A:** Conclude that the time is not ripe, close out, and be ready to re-enter later. The trade is abandoned, not the idea.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q335. Why did Livermore separate "the idea" from "the timing" when a trade fails?

**A:** Because a correct idea acted on too soon still loses. Closing out lets the trader adapt to the market's actual timing and come back when it confirms the idea.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q336. Did Livermore claim his trading guides were always right?

**A:** No. He said no guide can be 100 per cent right. When the market disagreed with his guide, he stepped aside rather than insist.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q337. Did Livermore think there are always good times to speculate?

**A:** No. He said there are times when one should speculate and, just as surely, times when one should not.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q338. What racing adage did Livermore apply to markets in his 1940 book?

**A:** "You can beat a horse race, but you can't beat the races." Money can be made at certain times, but not by trading constantly regardless of conditions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q339. What did Livermore say about trying to trade every day or every week?

**A:** That only the foolhardy try it; consistent profits from constant trading are not possible because conditions are not always suitable.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q340. What did Livermore advise about anticipating the effect of news?

**A:** To try to anticipate how the news will affect the public, especially the part most interested, before judging its market effect.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q341. Why should a trader not trust his own reading of news until the market confirms it?

**A:** Because after a long trend the market may be overbought or oversold and ignore the news. The market's reaction, not the news, decides.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q342. How does acting on an opinion too soon wear down a trader, according to Livermore?

**A:** The stock moves against him, he gets tired and sells; he re-enters, gets hit again, doubts himself and sells. By the time the real move comes he has lost confidence and capital.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q343. What did Livermore advise after forming a definite opinion on a stock?

**A:** Not to be too anxious to get in, but to wait and watch until the market confirms the opinion.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q344. What did Livermore say about speculative positions turning into investments?

**A:** Never let them. Investors often take huge losses simply because their stocks are paid for and they stop watching them as conditions change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q345. What self-deception did Livermore see in investors who say they never speculate?

**A:** They assume paid-for stocks need no watching and will come back, ignoring that changed conditions can turn "investment stocks" into speculations.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q346. What example did Livermore give of "safe" investments collapsing as conditions changed?

**A:** Railroad stocks once thought safer than a bank — such as New Haven, St. Paul, Chicago Northwestern and Great Northern — had fallen to a small fraction of their former prices.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q347. Whom did Livermore call "the big gamblers"?

**A:** Investors who let investments ride regardless of conditions. They stay with a bet even when it goes wrong, while the intelligent speculator responds to danger signals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q348. What did Livermore say about selling a stock because it seems too high?

**A:** Never do it. Under favourable conditions a stock that rose from 10 to 50 might go to 150; many lost money shorting stocks that only seemed too high.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q349. What did Livermore say about buying a stock because it has fallen a lot?

**A:** Never do it. The decline probably has a good reason, and the stock may still be expensive even at a low price.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q350. What mental anchor did Livermore tell traders to drop when a stock has declined?

**A:** Its old high range. Judge the stock afresh by its present behaviour rather than its past price.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q351. Did Livermore think he had finished learning after forty years?

**A:** No. He said he was still discovering new rules to apply to speculation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q352. How did new trading ideas come to Livermore, according to How to Trade in Stocks?

**A:** He often went to bed puzzled about why he had missed a move and woke early with a new idea to test against his records.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q353. What role did Livermore give the subconscious in developing his method?

**A:** Even an idea that proved only partly right left something useful in his subconscious, and later ideas built on it. His method grew in layers.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q354. When did Livermore say his records became truly useful?

**A:** Only when he began taking the time element into account. Adding time to price changed what the records could tell him.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q355. Why might Livermore's guides not work for someone else?

**A:** Because a guide works best for the person who built it and knows what result to expect. He urged readers to develop their own.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q356. Why did Livermore insist that readers keep their own records?

**A:** Doing the work yourself produces ideas nobody else can give you, which is how a method grows to fit new conditions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q357. How did Livermore define speculation in 1940?

**A:** As anticipating coming movements — which requires a definite basis for the anticipation, so the trader can tell when that basis has changed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q358. What did Livermore say a trader must ignore when the market reaches an extreme?

**A:** His personal opinion. He must pay strict attention to the market's own action.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q359. What did Livermore say about predicting how far a stock will rise or fall?

**A:** Nobody can tell. Because the extent of a move is unknown, a trader must respond to behaviour rather than fixed targets.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q360. What did Livermore call foolhardy regarding a second trade?

**A:** Making a second trade when the first shows a loss. A losing first trade is the market's signal to stop.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q361. When did Livermore buy in an upward trend, according to his 1940 method?

**A:** As soon as a stock made a new high on its movement after a normal reaction. He followed the trend instead of buying on dips.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q362. Why did Livermore say profits take care of themselves but losses never do?

**A:** Because a position that is working needs no action, while one that is not will grow unless the trader acts. He must insure against big losses by taking the first small one.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q363. What did Livermore mean by calling the speculator his own insurance broker?

**A:** That only by guarding capital and never losing enough to jeopardise future operations can a trader stay in business long enough to be right.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q364. Why does taking small losses keep a speculator "in order"?

**A:** It preserves capital so that when he next has a sound idea, he can take a full position. Small losses keep him able to adapt to the next opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q365. What did Livermore admit about his own impatience in How to Trade in Stocks?

**A:** That he was human and subject to human weaknesses; like all speculators, he sometimes let impatience beat good judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q366. What card-game weakness did Livermore compare to speculation?

**A:** The urge to play every hand. He called it the speculator's greatest enemy if not guarded against, because many hands are not worth playing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q367. What did Livermore say about the reasons for big moves he caught?

**A:** That they carried through not because of his buying, but because the force behind the stock was so strong. He followed the force rather than creating it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q368. Did Livermore think any one man or group could make or break the market in 1940?

**A:** No. He said that by then no single person or group could make or break a market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q369. What did Livermore say the real money in speculation has come from?

**A:** Commitments that show a profit from the start, made at the psychological time when the force behind a move is strong enough to carry it through.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q370. How did Livermore advise readers to feel about missing a lower entry price?

**A:** Not to be upset. Had they bought earlier they might have grown tired and been out when the real move began.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q371. Why did Livermore insist on rules for entering trades?

**A:** Because successful speculation is not a guess. Rules tell a trader when to commit and, just as important, when the original reason has failed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q372. What did Livermore say a profit proves while a trade is acting right?

**A:** That you are right; there is no reason to hurry to take it while conditions stay favourable.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q373. How did Livermore describe the redistribution of wealth among investors?

**A:** Great investments tumble and take conservative investors' fortunes with them — because conditions change and many do not adjust.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

## Part 2 · *How to Trade in Stocks* (1940) — Ch. II, "When Does a Stock Act Right?"

### Q374. How did Livermore describe the personality of stocks?

**A:** Stocks, like people, have character: some are nervous and jumpy, others steady and logical. Understanding a stock's personality lets a trader tell normal from abnormal behaviour.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q375. What did Livermore say to fear and not to fear in a stock's movement?

**A:** Never fear a normal reaction, but be very fearful of abnormal movements. Abnormal behaviour signals that conditions may have changed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q376. What did Livermore consider a danger signal in a rising stock?

**A:** An abnormal reaction — such as an unusually large one-day drop the stock had not shown before. It may signal the trend is changing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q377. What should a trader do when a danger signal appears, according to Livermore?

**A:** Having had the patience to hold during normal progress, have the courage to honour the signal and step aside.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q378. What did Livermore warn about patience after a good profit?

**A:** Be patient, but don't let patience become a frame of mind that ignores danger signals. Holding must not turn into refusing to notice change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q379. What did Livermore mean by "don't let the stock go stale on you"?

**A:** Stay alert after a good profit; complacency can stop you noticing that the move is tiring.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q380. What is the "express train" story Livermore told about danger signals?

**A:** A brilliant speculator said that when he saw a danger signal he did not argue — he stepped aside, as he would off a railroad track for an oncoming train, and could get back in later.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q381. What keeps most speculators from closing a losing position, according to Livermore?

**A:** Something inside them stops them from acting; they hesitate, and during the hesitation the market moves many points against them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q382. What happens when traders promise to "get out on the next rally"?

**A:** When the rally comes the market seems fine again, so they forget their plan. The rally fades and they are caught in the real decline.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q383. What did Livermore say must be banished from speculation?

**A:** Wishful thinking. It stops a trader from seeing what the market is actually doing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q384. How many times a year did Livermore think a trader should commit to trades?

**A:** Possibly four or five. In between, the market is shaping itself for the next big move, and the trader should mostly wait.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q385. How did Livermore view periods of doing nothing?

**A:** As productive: while you wait, traders who feel they must trade daily are laying the foundation for your next opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q386. On which side are most speculators when a major trend begins, according to Livermore?

**A:** Almost always the wrong side, because they are absorbed in daily minor movements and miss the change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q387. Who was the "man from the mountains" in Livermore's book?

**A:** A successful speculator in the California mountains who read three-day-old quotations and visited his broker only two or three times a year. Distance let him see the big changes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q388. What did the man from the mountains understand about real market movements?

**A:** That they do not end the day they start; they take time. When his records showed a real change, he acted immediately.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q389. How did the man from the mountains act once his records showed a change?

**A:** He made up his mind at once, went to town and acted — patient while waiting, decisive once conditions changed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q390. How did the man from the mountains influence Livermore?

**A:** Livermore said he inspired him to work harder to blend the time element with his other data — an example that changed his method.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q391. How did Livermore say the habit of chasing minor moves can be corrected?

**A:** By keeping and studying records of price movements, taking the time element into account.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q392. Did Livermore claim his danger-signal rules were always right?

**A:** No. He said no rule is always right, but paying consistent attention to them pays off over time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q393. What did Livermore say about the excitement of speculation?

**A:** That it is far too exciting: many traders are so absorbed in daily movements that they miss the big changes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q394. What did Livermore call the greatest enemy of the average speculator?

**A:** The human side of every person — hope, fear and hesitation, which stop him from acting on changes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q395. Why is hoping for a rally at a specific time a mistake?

**A:** A falling stock will rally from some level, but there is no reason it will rally when you need it to.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q396. What did Livermore say comes from studying individual stocks over time?

**A:** You come to know their behaviour under different conditions, which makes abnormal changes easier to spot.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

## Part 2 · *How to Trade in Stocks* (1940) — Ch. III, "Follow the Leaders"

### Q397. What did Livermore say about arguing with a market trend?

**A:** Do not argue with the condition, and above all do not fight it. Steer your ship with the tide.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q398. How did Livermore compare market leadership to fashion?

**A:** Like styles in women's gowns and hats, old leaders drop out and new ones take their place.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q399. What mental quality did Livermore urge regarding market leaders?

**A:** Mental flexibility — remembering that today's leaders may not be the leaders two years from now.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q400. Why should a trader expect market leadership to change?

**A:** Because industries and conditions change. Groups that led one advance may lag the next, so a trader must keep checking which stocks lead now.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q401. What did Livermore believe lies behind major price movements?

**A:** An irresistible force. He said knowing it exists is enough; seeking every reason can cloud the mind.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q402. What overgeneralisation did Livermore admit making about the whole market?

**A:** Turning completely bearish or bullish on everything because one group had clearly reversed, instead of waiting for other groups to signal the same.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q403. What happened when Livermore assumed the late-1920s bull market had ended everywhere?

**A:** After copper and motor stocks topped, he decided he could sell everything, and lost heavily over months trying to find the top in utilities, which had not turned.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q404. Why was Livermore's late-1920s utilities loss a failure of adaptability?

**A:** He applied one group's signal to a different group whose conditions had not changed. Different parts of the market can be in different phases.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q405. What did Livermore advise when one industry group gives a clear signal?

**A:** Act on that group, but wait patiently for other groups to show the same sign before acting on them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q406. What did Livermore say replaced his common sense when he traded the whole market too early?

**A:** An urge for activity — wanting to be busy everywhere replaced judgment about each group's conditions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q407. Why did Livermore warn against following too many stocks?

**A:** It is much easier to watch a few. Following many leads to confusion and makes it harder to notice which ones are changing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q408. How did Livermore suggest reducing worry about the whole market?

**A:** By analysing two leading stocks in each of a few prominent groups. If you read those correctly, you need not worry about the rest.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q409. What did Livermore say about traders who cannot profit from the leading stocks?

**A:** If you cannot make money out of the leaders, you will not make money out of the market as a whole.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q410. Why did Livermore think the old big-volume speculator had little chance by 1940?

**A:** Markets had become narrower. A trader who took a large position and was wrong would suffer a devastating loss trying to get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q411. How had narrower markets changed the risks of large positions by 1940?

**A:** With less depth, a large position could not be sold quickly without moving the price. Traders had to adapt by trading smaller or more selectively.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Venue, execution & market structure

### Q412. What advantage did Livermore see for the patient speculator of 1940?

**A:** Fewer artificial movements, which gave a patient trader with good judgment a better chance of eventually making good profits.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q413. What did Livermore say an intelligent speculator would learn in the new age of markets?

**A:** To study a limited number of groups and their leaders, and to look before he leaps.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q414. What temptation did Livermore say follows a period of success?

**A:** To become careless or overly ambitious. Keeping what you have then takes common sense and clear thinking.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q415. How did Livermore first test his ability to anticipate prices, according to his 1940 book?

**A:** By recording imaginary trades in a little book before making his first real trade — testing a method before risking money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q416. Why did Livermore warn against becoming too curious about the reasons for a big move?

**A:** Because seeking every reason can cloud the mind with non-essentials and delay action on the change itself.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q417. What did Livermore say about keeping money once acquired?

**A:** That it is not necessary to lose it if you stick to sound principles — including adjusting to changed conditions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q418. Why did Livermore say watching a few stocks gives a truer picture than the whole market?

**A:** Because following many stocks causes confusion, while a few leaders show the main trend and its changes clearly.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

## Part 2 · *How to Trade in Stocks* (1940) — Ch. IV, "Money in the Hand"

### Q419. How did Livermore expose the flaw in averaging down?

**A:** If averaging were sound, one would keep doubling at every lower level — 200, 400, 800 shares and more. He asked how many traders could keep that up.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q420. What did Livermore call the one sure tip from a broker?

**A:** A margin call. When it comes, close the account — you are on the wrong side, so why add money?

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q421. How did Livermore compare a speculator's cash to a merchant's stock?

**A:** Cash is the speculator's merchandise, so he should risk only a limited amount on any one venture, keeping the rest for other opportunities.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q422. What profit-withdrawal rule did Livermore recommend?

**A:** Each time a successful deal is closed, take half the profit and set it aside. It builds a reserve for when conditions turn against you.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q423. Why did Livermore call fast speculative gains "unhealthy money"?

**A:** Because money that comes quickly leaves quickly; the trader loses his sense of balance and keeps raising his bets until something drastic happens.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q424. What did Livermore regret about his profit-withdrawal rule?

**A:** That he had not followed it throughout his career; it would have helped him through hard periods.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q425. How successful was Livermore with businesses outside Wall Street?

**A:** He said he never made a dollar outside Wall Street and lost millions in ventures such as Florida real estate, oil wells and airplane manufacturing. His skill did not transfer to other fields.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Venue, execution & market structure

### Q426. What does Livermore's failure in outside ventures show about adaptability?

**A:** That skill in one field does not automatically carry into another. He recognised his limits and advised staying in the area where one's knowledge applies.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Venue, execution & market structure

### Q427. What three influences did Livermore tell speculators to resist?

**A:** Excitement, flattery and temptation — all of which push a trader to act regardless of conditions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q428. What was Livermore's closing rule in "Money in the Hand"?

**A:** Never make a trade unless you know you can do so with financial safety.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q429. Why must a speculator plan for abnormal market moves?

**A:** Because although extreme moves are rare, they cause disaster to those who have not prepared for them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q430. What did Livermore call a major mistake of all speculators?

**A:** The urge to get rich too fast — expecting huge gains in months instead of years.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q431. How do brokers encourage overtrading, according to Livermore?

**A:** They earn commissions only when customers trade, so they may encourage activity regardless of conditions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q432. Why is overtrading hard to stop once it becomes a habit?

**A:** Traders get carried away, lose their sense of balance and never think of the day they will be wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

## Part 2 · *How to Trade in Stocks* (1940) — Ch. V, "The Pivotal Point"

### Q433. Why did Livermore avoid the words "bullish" and "bearish"?

**A:** Because people hearing them imagine the market will go that way for a very long time. He preferred "Upward Trend" and "Downward Trend," which describe the present.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q434. How does avoiding bullish/bearish labels help a trader adapt?

**A:** Without a fixed conviction, it is much easier to accept a reversal when the trend changes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q435. Why does the label "Upward Trend" make changing sides easier than "bullish"?

**A:** "Bullish" describes a belief a trader may defend; "Upward Trend" describes current behaviour that can end. A description is easier to update than a conviction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q436. What happened to Livermore's Anaconda trade at the 300 Pivotal Point?

**A:** Unlike at 100 and 200, the stock failed to follow through above 300, so he read it as a danger signal and sold his 8,000 shares; it soon fell sharply.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q437. Why did the Anaconda 300 episode show the need to adapt to new behaviour?

**A:** The same signal had worked twice before. When the stock behaved differently the third time, he acted on the new behaviour rather than on precedent.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q438. What did Livermore learn was the main thing to watch at a Pivotal Point?

**A:** The follow-through. If a stock lacked vitality after crossing the level, it was easy to turn around and get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q439. How long did Livermore wait before buying Bethlehem Steel in 1915, according to his book?

**A:** About three weeks; he bought as it neared the 100 Pivotal Point and it rose rapidly.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q440. What happened when Livermore lost patience and traded before Pivotal Points?

**A:** He said that whenever he lost patience and dabbled for easy profits in the meantime, he lost money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q441. How did Livermore develop his record-keeping method?

**A:** Through many attempts; each new record improved on the last, until he combined the time element with price and his records began to "talk" to him.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q442. Did Livermore claim his records were perfect?

**A:** No. He said they served his own purposes but were not perfection, and that future users might discover points he had missed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q443. How did Livermore feel about others improving on his method?

**A:** He said he would not be jealous if readers found points of value he had missed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q444. What did Livermore say price patterns remind a trader of?

**A:** That every important movement repeats similar past movements, so knowing past actions lets a trader recognise and act on familiar situations.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q445. Why did Livermore watch even markets he rarely traded, such as cocoa?

**A:** Because treating speculation as a business means watching all markets for the big opportunities wherever conditions produce them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Commodities & different markets

### Q446. What proverb did Livermore apply to market movements?

**A:** "Rome was not built in a day." Important movements take time, and much of a move often comes at the end.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q447. What two qualities did Livermore say made waiting for signals pay off?

**A:** Nerve and patience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q448. Why did Livermore say entering at a Pivotal Point removes worry?

**A:** Starting at the beginning of a move gives a cushion of profit, so the trader can sit through normal reactions calmly.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q449. What did Livermore say markets will give a patient trader?

**A:** A clear signal when to get in and, just as surely, a signal when to get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

## Part 2 · *How to Trade in Stocks* (1940) — Ch. VI, "The Million Dollar Blunder"

### Q450. What was Livermore's "million dollar blunder" in cotton?

**A:** Convinced cotton would rise, he bought before the market was ready, sold in disgust when it sagged, and repeated this several times in a few weeks. Then he gave up just before the big move came.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q451. What two reasons did Livermore give for missing the cotton profit?

**A:** He lacked the patience to wait for the right moment, and he let himself become angry and disgusted with the market because of his own errors.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q452. What happened after Livermore had the cotton ticker removed?

**A:** Two days later cotton started up and rose about 500 points with only one sizeable reaction — the move he had foreseen.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q453. What does the cotton blunder teach about the difference between changing your mind and quitting in disgust?

**A:** He did not adapt to the market's timing; he reacted emotionally. Adapting would have meant waiting for confirmation, not alternating between impatient buying and disgusted selling.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q454. What should a speculator do when he first realises he is wrong, according to Livermore?

**A:** Clear out, take his loss, try to keep smiling, study the record to find the cause, and wait for the next opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q455. What did Livermore say about making excuses when wrong?

**A:** He learned not to make excuses but to admit the mistake and try to profit by it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q456. What is Livermore's "subconscious tip-off"?

**A:** A developed sense of knowing you are wrong even before the market shows it — a signal built on knowledge of past market behaviour.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q457. How did Livermore's uneasiness show up near turning points in the late 1920s?

**A:** After holding large positions calmly, he would suddenly become restless and sleep badly. The next day or so often brought a sharp turn.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q458. Did Livermore fully trust his inner-mind signals?

**A:** He was suspicious of them and usually preferred his scientific formula, but admitted he had benefited by paying attention to them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q459. Why can a corporate insider tell you when to buy but not when to sell?

**A:** Telling outsiders to sell would invite competition with the insider's own selling. So insider information cannot be relied on to warn of a change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q460. What did Livermore urge traders to write in their notebooks?

**A:** A warning to beware of inside information — all inside information.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q461. What did Livermore say the speculator is really interested in?

**A:** The net result over a period of time, not any single trade.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q462. How did Livermore describe the average person's approach to speculation?

**A:** As a costly, hit-and-miss sideline, often started only because someone passed along a tip.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q463. What did Livermore say about easy money and effort in his 1940 book?

**A:** That success in speculation comes only to those who work for it; if easy money existed, no one would be pushing it on you.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q464. Why did Livermore have the cotton ticker removed during his blunder?

**A:** He was so disgusted that he did not want to look at the market — a reaction he later called inconsistent with good speculative practice.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

## Part 2 · *How to Trade in Stocks* (1940) — Ch. VII, "The Three Million Dollar Profit"

### Q465. What mistake did Livermore make after his wheat position showed a 25-cent profit?

**A:** He cashed in and then watched wheat rise another 20 cents within days, asking why he had feared losing something he never really had.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q466. How did Livermore adapt after his premature wheat exit?

**A:** He re-entered at a higher price, at first with only half his original position, and then stayed with it until the danger signal came.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q467. Why is re-entering at a higher price an example of adaptability?

**A:** It shows Livermore accepting that he had been wrong to exit and acting on the market's continued strength instead of insisting on his old price.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q468. What anomaly alerted Livermore that the 1925 wheat market was in trouble?

**A:** Rye, which had always led wheat's advances, lagged badly in the recovery. Something entirely new told him conditions had changed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q469. How did Livermore test his reading of the rye market before acting in wheat?

**A:** He sold rye in separate 200,000-bushel orders and watched how the market absorbed each one, until the lack of buying support confirmed his view.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q470. Why did the rye anomaly matter for Livermore's wheat position?

**A:** A market that broke its usual leadership pattern was behaving abnormally. He treated the change in relationship between the two grains as a sign the trend in wheat might be ending.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Commodities & different markets

### Q471. Did Livermore care why another operator abandoned the rye market?

**A:** No. He reasoned the result would be the same either way; only the market's action mattered.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q472. Why did difficulty filling Livermore's second wheat order encourage him?

**A:** It was much harder to accumulate the second block than the first, which showed the market was in a strong position.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Commodities & different markets

### Q473. Did Livermore foresee the full size of the 1924 wheat bull market?

**A:** No. He calculated a move of several months but admitted he did not realise the full possibilities. He stayed with it as it developed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q474. What rule did Livermore break by placing a limit order before the opening?

**A:** Experience had taught him not to give a specified-price order before the opening, yet temptation overcame his judgment.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q475. Whom did Livermore expect to replace the old-style speculator after 1940?

**A:** The "semi-investor," who would make money more slowly but keep more of it, operating only at the right time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q476. Why did Livermore think the semi-investor fitted the new market?

**A:** Narrower markets and fewer artificial moves favoured patient, selective trading over heavy constant speculation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q477. What benefit did Livermore see in short sellers during panics?

**A:** Shorts become buyers when they cover, and that buying stabilises a falling market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q478. How did Livermore describe the outcome of breaking his own pre-opening order rule?

**A:** By chance it worked in his favour, saving about $350,000, but he still told himself it served him right for breaking a rule.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q479. What did the wheat episode in How to Trade in Stocks show about re-entering at a higher price?

**A:** That after exiting too early, he re-entered higher, at first with only half his former size, and stayed until the danger signal came.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

## Part 2 · *How to Trade in Stocks* (1940) — Ch. VIII, "The Livermore Market Key"

### Q480. What did Livermore say is reason enough to change your opinion?

**A:** Whenever the market does not act right or as it should — change your opinion, and change it immediately.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q481. What did Livermore say about the timing of learning the reasons behind price action?

**A:** There is always a reason, but you will probably learn it only when it is too late to act on profitably.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q482. What did the 1939 steel stocks example prove to Livermore?

**A:** That waiting for a good reason is folly. The steels lagged for months before the public learned why; by then the time to act had passed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q483. Why were Livermore's first record-keeping efforts unproductive?

**A:** He was still trying to catch small in-and-out moves. Once he realised minor swings only confused him, he changed what the records tracked.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q484. How did Livermore use ink colour to help him see trend changes?

**A:** He recorded Upward Trend prices in black and Downward Trend prices in red, so a change in colour made a change in trend obvious.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q485. Why did Livermore stress that the prices in his records were "not my prices"?

**A:** To keep the records objective: they showed what the market did, not what he wished it would do.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q486. What mental quality did Livermore say his method depends upon?

**A:** Courage to act promptly when the records say so; there is no room for hesitation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q487. Why did Livermore warn against waiting for explanations before acting?

**A:** If you wait for someone else's reasons or reassurance, the time to act will have passed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q488. How did Livermore describe his confidence in his recording thresholds?

**A:** He said it would be misleading to claim he had found the exact point; he only felt he had come close to useful guides.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q489. How did Livermore decide what to stop paying attention to?

**A:** Once he concluded that minor swings only confused him, he resolved they were no longer his concern.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q490. How strictly did Livermore follow his recording rules?

**A:** He said he never deviated or made exceptions. The objective records protected him from bending them to his opinion.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q491. What kept Livermore going when his early records were not useful?

**A:** He kept recording, confident that the records had value he had not yet discovered.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

## Part 2 · *How to Trade in Stocks* (1940) — Ch. IX, "Explanatory Rules"

### Q492. Why did Livermore require two related stocks to confirm a trend change?

**A:** To avoid being caught by a false move in a single stock. The combined behaviour of two stocks in a group gave more reliable evidence of change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q493. What did Livermore's rules say indicates that an upward trend is over?

**A:** If, after a natural reaction, a stock fails to carry through its previous Pivotal Point and instead falls well below it, the upward trend is in doubt.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q494. What role did patience play in Livermore's Pivotal Point rules?

**A:** The rules required watching as prices neared a key level and letting the following action decide whether to act.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q495. Why is confirming with a second stock a guard against rigid thinking?

**A:** One stock can mislead. Checking a related stock forces the trader to verify that conditions have changed broadly before reversing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q496. Why did Livermore's rules call for watching closely as a price nears a key level?

**A:** Because the behaviour at that level shows whether the trend is continuing or changing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

## Part 3 · Adaptability in Livermore's Career (biographical and period sources) — Bucket shops and the first New York years (1891–1901)

### Q497. How did Livermore start in the market, according to Wikipedia?

**A:** In 1891, at fourteen, he became a board boy posting quotes at a Boston branch of PaineWebber for $5 a week, and in 1892 made his first profit of $3.12 on Burlington shares at a bucket shop.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Learning from mistakes & evolving the method

### Q498. How did the teenage Livermore respond when PaineWebber told him to choose between his job and the bucket shops?

**A:** TIME reported that he quit his job. He chose the activity where his skill was paying off over the secure position.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Venue, execution & market structure

### Q499. How did Livermore adapt when Boston bucket shops banned him for winning, according to Wikipedia?

**A:** He used disguises and false names to keep trading, which only delayed a city-wide ban.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q500. How did the last Boston bucket shop that took his business, Haight & Freese, change the terms on him?

**A:** Wikipedia says it gradually widened the bid-ask spread and imposed restrictive margins, making it harder and riskier for him to profit.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q501. Why did widening spreads at Haight & Freese push Livermore toward New York?

**A:** As the shop raised his costs, his edge shrank. Moving to New York in 1900 was partly an adaptation to a venue that no longer let his method work.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q502. How did Livermore do right after arriving in New York in 1900?

**A:** Arriving on September 14, 1900, he traded the long side of a strong bull market and turned $10,000 into $50,000 in five days, according to Wikipedia.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

### Q503. What happened when Livermore went short in May 1901, according to Wikipedia?

**A:** Expecting a correction, he shorted with heavy margin and lost his entire stake because the ticker tape was not updated fast enough for his decisions.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q504. How did Livermore rebuild after the May 1901 loss, according to Wikipedia?

**A:** He borrowed $2,000 from E. F. Hutton and moved to St. Louis, where he was not known, to trade in bucket shops again.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rebuilding after ruin & comebacks

### Q505. How long did TIME say it took Livermore to master the New York market?

**A:** Eight years. TIME said Wall Street quickly took his bankroll and he needed that long to catch on to the real market.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Venue, execution & market structure

### Q506. What does the eight-year learning curve described by TIME suggest about adapting to a new market?

**A:** That moving from bucket shops to a real exchange required a long period of relearning. Early success elsewhere did not shorten it much.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Venue, execution & market structure

### Q507. What was Livermore's first big win, according to Wikipedia?

**A:** In 1901, at twenty-four, he bought Northern Pacific stock and turned $10,000 into $500,000.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

## Part 3 · Adaptability in Livermore's Career (biographical and period sources) — The 1906 Union Pacific short and the 1907 panic

### Q508. What does Wikipedia say about Livermore's 1906 Union Pacific short?

**A:** It says that while in Palm Beach he took a large short position in Union Pacific at the direction of Thomas W. Lawson, the day before the San Francisco earthquake, for about a $250,000 profit.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* News, surprises & the unexpected

### Q509. How do the accounts of what triggered the 1906 Union Pacific short differ?

**A:** Reminiscences and TIME describe an unexplained hunch during a vacation; Wikipedia, citing a New York Times article, says he acted at Thomas W. Lawson's direction. The dataset records both rather than choosing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* News, surprises & the unexpected

### Q510. What happened when Livermore later went long Union Pacific in 1906, according to Wikipedia?

**A:** His friend Edward Hutton convinced him to close the long position, and he lost $40,000. Changing his position on someone else's advice cost him.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rigidity, tips & outside influence

### Q511. What lesson did TIME say Livermore drew from the 1906 windfall?

**A:** That big money could be made only on the big swings — and he now had enough capital to trade that way. His approach shifted from small moves to large ones.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Learning from mistakes & evolving the method

### Q512. How much did Livermore make during the Panic of 1907, according to Wikipedia?

**A:** His short positions reportedly made him $1 million in a single day.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

### Q513. How did Livermore respond when J. P. Morgan asked him to stop short selling in 1907?

**A:** According to Wikipedia, he agreed and instead profited from the rebound, raising his net worth to about $3 million.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

### Q514. Why is Livermore's 1907 switch from short to long often cited as adaptability?

**A:** He had just made a fortune as a bear, yet when the panic climaxed and he was asked to stop selling, he changed to the long side and profited from the recovery.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

### Q515. What reputation did the 1907 panic bring Livermore, according to TIME?

**A:** While older traders were wiped out, he made about a million and a reputation beyond price; at thirty, Wall Street again called him the Boy Plunger.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* General conditions & regime change

## Part 3 · Adaptability in Livermore's Career (biographical and period sources) — Cotton, lean years and the 1915 comeback (1908–1916)

### Q516. What happened when Livermore followed cotton trader Theodore Price's advice in 1908?

**A:** Wikipedia says Price told him to buy cotton while secretly selling. Livermore lost most of his previous year's profits.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rigidity, tips & outside influence

### Q517. How do Reminiscences and Wikipedia name the 1908 cotton adviser?

**A:** Reminiscences calls him "Percy Thomas"; Wikipedia identifies the real trader as Theodore H. Price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rigidity, tips & outside influence

### Q518. Why is the 1908 cotton loss a case of failing to adapt?

**A:** Livermore abandoned his own reading and held a losing position because of another trader's persuasion, ignoring what the market was showing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Admitting error & changing opinions

### Q519. How did TIME describe the market from 1911 to 1914 for Livermore?

**A:** As a directionless market that could not make up its mind, which for him meant starvation.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q520. Why did the 1911–1914 market hurt a trader like Livermore?

**A:** His method profited from large trends. In a market without direction there were no big swings to ride, so his usual approach had little to work with.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q521. When did Livermore declare bankruptcy before his 1915 comeback?

**A:** TIME says he declared bankruptcy in 1915; the New York Times reported the "Cotton King" bankruptcy in February 1915, as cited by Wikipedia.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/ · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rebuilding after ruin & comebacks

### Q522. How long did Livermore watch Bethlehem Steel before buying in 1915, according to TIME?

**A:** Six weeks, until he judged it ripe. The day after he bought, it jumped 45 points.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q523. How do the sources differ on how long Livermore waited before buying Bethlehem Steel?

**A:** Reminiscences mentions about two weeks, How to Trade in Stocks about three weeks and TIME six weeks. All agree he waited for the right moment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q524. How much did Livermore make after his 1915 comeback, according to TIME?

**A:** About $5,000,000 in two years, "bulling and bearing" his way through the war markets.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q525. What does TIME's phrase "bulling and bearing" through the war markets show?

**A:** That Livermore traded both sides during 1915–1917, changing direction as wartime conditions shifted rather than staying on one side.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

## Part 3 · Adaptability in Livermore's Career (biographical and period sources) — Wartime and post-war campaigns (1917–1920s)

### Q526. How did Livermore's post-war cotton corner end, according to Wikipedia?

**A:** President Woodrow Wilson, prompted by the Secretary of Agriculture, called him to the White House; Livermore agreed to sell the cotton back at break-even.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q527. Why is the cotton corner episode an example of adapting to outside forces?

**A:** When the government signalled concern, Livermore gave up a profitable position rather than fight political pressure.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q528. What did Livermore reportedly tell President Wilson about why he cornered cotton?

**A:** "To see if I could, Mr. President," according to Wikipedia.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Commodities & different markets

### Q529. What did Wikipedia say Livermore did in grain and Piggly Wiggly in 1924–1925?

**A:** He made about $10 million trading wheat and corn in a battle with Arthur Cutten and engineered a short squeeze in Piggly Wiggly stock.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Commodities & different markets

### Q530. How did Livermore trade the 1925 wheat market, according to TIME?

**A:** He bought in 5,000,000-bushel lots while it rose, turned bear at the top and sold 50,000,000 bushels short, for roughly $10,000,000.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q531. Why is the 1925 wheat campaign a clear example of changing sides?

**A:** He was a large buyer during the rise and then reversed to a very large short when the market topped — profiting on both sides of the same move.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q532. What did TIME report in 1925 about rumours that Livermore was leaving the stock market?

**A:** That at a peak of success estimated at $20,000,000 he was rumoured to be getting out of stocks for good, with many sceptics.

*Source:* "Business: Nevermore?," *TIME*, June 1, 1925. https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Commodities & different markets

### Q533. Why was Livermore rumoured in 1925 to be turning to grain and commodities?

**A:** TIME reported that those markets were considered statistically more of a known quantity than the stock market.

*Source:* "Business: Nevermore?," *TIME*, June 1, 1925. https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Commodities & different markets

### Q534. What did 1925 rumours say Livermore had done with his office tickers?

**A:** That he had removed the stock tickers from his office and had not traded a share for as much as a year.

*Source:* "Business: Nevermore?," *TIME*, June 1, 1925. https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Commodities & different markets

### Q535. How does the 1925 rumour fit Livermore's stated preference for commodities?

**A:** In Reminiscences he said commodity trading rested on supply and demand and was freer of inside cliques; the rumour of a shift to grain matches that view.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · "Business: Nevermore?," *TIME*, June 1, 1925. https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Commodities & different markets

### Q536. What did TIME report about Livermore's Piggly Wiggly campaign?

**A:** That he drove the stock up 52 points in a day and the Exchange set aside its rules to give the shorts more time to deliver.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q537. What did Livermore do after his 1927 Mexican Petroleum campaign, according to TIME?

**A:** Having pushed the stock up about 75 points, he went off on vacation with another fortune.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

## Part 3 · Adaptability in Livermore's Career (biographical and period sources) — 1929 and the early 1930s

### Q538. How did Livermore hide his short selling in early 1929, according to Wikipedia?

**A:** He used more than 100 stockbrokers so no one could see how large his short positions were.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q539. Why did Livermore need many brokers by 1929?

**A:** A position his size would have been obvious and could move prices if placed through one firm. Spreading orders was an adaptation to his own size.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q540. How far was Livermore down before the 1929 crash, according to Wikipedia?

**A:** By spring 1929 he was down more than $6 million on paper, yet he held his short positions until the crash.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

### Q541. How much did Livermore reportedly make in the 1929 crash?

**A:** About $100 million, according to Wikipedia.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

### Q542. What does TIME claim about Livermore and the 1929 crash?

**A:** TIME said the crash smashed him rather than made him, reporting a net long position. This conflicts with the $100 million profit legend.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q543. How should the conflict over Livermore's 1929 outcome be presented?

**A:** As unresolved: Wikipedia reports about $100 million in profit while TIME (1940) says the crash hurt him. A chatbot should give both accounts.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q544. How did the public treat Livermore after the 1929 crash?

**A:** After newspapers called him the Great Bear of Wall Street, the public blamed him for the crash; he received death threats and hired a bodyguard.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q545. How did Livermore run his office during the late-1920s market, according to TIME?

**A:** He worked from a Squibb Building suite with a guarded, unmarked door and a staff of about twenty, isolated during trading hours.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Venue, execution & market structure

## Part 3 · Adaptability in Livermore's Career (biographical and period sources) — The SEC era, last bankruptcy and final years (1934–1940)

### Q546. What regulatory change affected Livermore's trading in the 1930s?

**A:** Wikipedia notes that the creation of the U.S. Securities and Exchange Commission in 1934 imposed new rules that affected how he traded.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q547. Why did TIME believe Livermore could not make another comeback after 1934?

**A:** TIME said he would have come back and paid his debts had the SEC not changed the rules; by 1937, it said, the market was too strictly regulated for his kind of trading.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q548. What does the SEC era show about the limits of adaptability?

**A:** Methods built for a lightly regulated market — heavy positions, fast large-scale operations — had less room after new rules. TIME's account suggests he could not fully adjust.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/ · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q549. What did Livermore say in 1940 about the effect of narrower markets on large speculators?

**A:** In How to Trade in Stocks he wrote that the old big-volume speculator had little chance, because a wrong large position could not be exited without a devastating loss.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q550. What were the figures in Livermore's 1934 bankruptcy?

**A:** Wikipedia says he listed assets of $84,000 and debts of $2.5 million; TIME gave a figure of $2,259,000 and called it his fourth bankruptcy.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Rebuilding after ruin & comebacks

### Q551. How many bankruptcies did Livermore have?

**A:** Sources differ: Wikipedia calls 1934 his third bankruptcy and TIME his fourth.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Rebuilding after ruin & comebacks

### Q552. What happened to Livermore's Chicago Board of Trade membership in 1934?

**A:** He was suspended on March 7, 1934, according to Wikipedia.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q553. Is it known exactly how Livermore lost his fortune in the 1930s?

**A:** No. Wikipedia notes that it is unknown exactly how it happened.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rebuilding after ruin & comebacks

### Q554. What did Livermore do about his tax bill in 1937?

**A:** He paid off an $800,000 tax bill; the New York Times noted his attorney was silent about any plans for a comeback, as cited by Wikipedia.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rebuilding after ruin & comebacks

### Q555. What new business did Livermore start in 1939?

**A:** A financial advisory business selling a technical analysis system, according to Wikipedia. He adapted by selling his method instead of only trading it.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q556. How did TIME interpret Livermore publishing his system and trading for customers?

**A:** As a sign that he was through, adding its own judgment that a man who could still make money for himself would not tell the public how.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q557. How was How to Trade in Stocks received in 1940?

**A:** Wikipedia says it did not sell well because World War II was under way and interest in the market was low; reviews were mixed.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q558. Who suggested Livermore write How to Trade in Stocks?

**A:** His son Jesse Jr. suggested it in late 1939, according to Wikipedia.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Learning from mistakes & evolving the method

### Q559. How did TIME describe Livermore's position in 1934?

**A:** A year after his third marriage he was bankrupt again, and at 56 TIME said he was back where he started.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Rebuilding after ruin & comebacks

### Q560. What did TIME say Livermore never learned about securing his future?

**A:** That it can be better to take stock than cash — to gain control of a business that could support him. He stayed a pure trader.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Venue, execution & market structure

### Q561. What sensitive context should a chatbot keep in mind about Livermore's final years?

**A:** Wikipedia links personal crises in the 1930s to a decline in his mental health, and he died by suicide in November 1940. These are facts about his life and should not be presented as a trading lesson or a simple result of failing to adapt.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rebuilding after ruin & comebacks

## Part 3 · Adaptability in Livermore's Career (biographical and period sources) — Wyckoff's interviews on habits of adjustment

### Q562. What did Livermore tell Wyckoff about how a trade that does not act right should be handled?

**A:** Wyckoff reported that he closed out any trade that did not act right, whether it stood at break-even or a little above or below his entry.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Admitting error & changing opinions

### Q563. What breadth of knowledge did Livermore tell Wyckoff the market requires?

**A:** A fundamental knowledge of economics and familiarity with conditions of every kind, so changes can be recognised.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

### Q564. What was Livermore's morning routine, according to Wyckoff?

**A:** He rose early and spent an hour or two before breakfast studying world conditions — banking, trade, money and credit.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

### Q565. Why did Livermore study conditions early in the morning, according to Wyckoff?

**A:** His mind was rested and cleared of the previous day's impressions, so he could judge fresh what had changed.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

### Q566. What two essentials of success did Livermore name to Wyckoff?

**A:** Knowledge and patience.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Standing aside in unsuitable markets

### Q567. Why did Livermore avoid sitting among other traders, according to Wyckoff?

**A:** Because neighbours always want to share their hopes and fears, which clouds independent judgment about what is changing.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Rigidity, tips & outside influence

### Q568. What "appalling" public habit did Livermore point out to Wyckoff?

**A:** The public takes small profits of two or three points but sits through losses of ten to thirty points or more — the reverse of adapting to a wrong position.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Admitting error & changing opinions

### Q569. Where did Livermore say the real news is found, according to Wyckoff?

**A:** Not in the headlines. A trader must look beyond obvious news to see real changes in conditions.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* News, surprises & the unexpected

### Q570. Why did Livermore think insiders are often poor judges of their own stocks, according to Wyckoff?

**A:** They stand too close and may ignore technical market conditions, so they miss changes others can see.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Rigidity, tips & outside influence

## Part 3 · Adaptability in Livermore's Career (biographical and period sources) — Legacy and later assessments

### Q571. How do observers disagree about Livermore's legacy, according to Wikipedia?

**A:** Some regard him as the greatest trader who ever lived; others see his life as a cautionary tale about using heavy leverage for large gains instead of steadier returns.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Adjusting size & capital to circumstances

### Q572. Why is Livermore considered a pioneer of day trading?

**A:** Wikipedia, citing Forbes, credits him as a pioneer because he traded short-term price movements from his bucket-shop days onward.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q573. What method did Livermore rely on in an era of poor financial disclosure?

**A:** Wikipedia says he used what is now called technical analysis — reading price action — at a time when accurate financial statements were rare and manipulation was common.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* General conditions & regime change

### Q574. Which book on crowd psychology was one of Livermore's favourites?

**A:** Charles Mackay's Extraordinary Popular Delusions and the Madness of Crowds — also a favourite of his friend Bernard Baruch.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* General conditions & regime change

### Q575. What success rate did TIME say Livermore expected?

**A:** About 60 per cent right and 40 per cent wrong, with profits built from the difference. Being wrong often meant he had to cut losses quickly.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Admitting error & changing opinions

### Q576. What did TIME say Livermore cared about in stocks?

**A:** Nothing about the companies — only their quotations. He reacted to price behaviour rather than to attachment to businesses.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Rigidity, tips & outside influence

### Q577. Why are Livermore's principles still studied, according to Wikipedia?

**A:** Because his principles, including the effect of emotion on trading, remain relevant to traders today.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Learning from mistakes & evolving the method

## Part 3 · Adaptability in Livermore's Career (biographical and period sources) — Contemporary and later perspectives

### Q578. How did TIME sum up Livermore's identity in 1940?

**A:** As a trader and a gambler — one of the sharpest.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Learning from mistakes & evolving the method

### Q579. What did TIME say Livermore's 60/40 approach required?

**A:** Being right about 60 per cent of the time and pyramiding profits from the difference — which also meant cutting the 40 per cent of wrong trades quickly.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Admitting error & changing opinions

### Q580. How did Wikipedia describe Livermore's net worth swings?

**A:** Once among the richest people in the world, he had liabilities greater than his assets at his death.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rebuilding after ruin & comebacks

### Q581. How did the public's view of Livermore change after 1929?

**A:** Newspapers called him the Great Bear of Wall Street and he was blamed for the crash, receiving death threats.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q582. What does Livermore's 1937 tax payment suggest about his finances after 1934?

**A:** That he still had resources to pay an $800,000 tax bill, though the New York Times noted no announced comeback.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rebuilding after ruin & comebacks

### Q583. What was the TIME 1925 article's attitude to rumours of Livermore's retirement?

**A:** It reported the rumours while noting that many on Wall Street were sceptical.

*Source:* "Business: Nevermore?," *TIME*, June 1, 1925. https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Commodities & different markets

## Part 4 · Cross-Source Synthesis (two or more sources compared) — Switching sides

### Q584. How do Reminiscences and How to Trade in Stocks agree on not being attached to one side?

**A:** Reminiscences says a man need not marry one side of the market; How to Trade in Stocks avoids the words bullish and bearish so that a reversal is easier to accept.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q585. How did Livermore's idea of "the right side" stay consistent from 1923 to 1940?

**A:** Reminiscences says there is only one side — the right side; How to Trade in Stocks says markets are never wrong and opinions often are. In both, the market decides which side to be on.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q586. How does "be bullish in a bull market and bearish in a bear market" relate to Livermore's 1940 trend words?

**A:** Both tie stance to the current phase. The 1940 words Upward Trend and Downward Trend simply describe the phase without committing to a lasting belief.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q587. Which of Livermore's documented campaigns show him reversing from bear to bull or bull to bear?

**A:** 1907 (covering shorts and buying at the panic climax), 1916 (moving from long to short as leaders stalled) and 1925 wheat (buying the rise, then shorting at the top).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX, XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q588. How do the 1907 and 1925 campaigns compare as examples of reversal?

**A:** In 1907 he went from bear to bull at a panic bottom; in 1925 he went from bull to bear at a wheat top. Both show him changing sides at an extreme once the old trend was exhausted.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q589. How does Keene's "turn around in a twinkling" compare with Livermore's own behaviour?

**A:** Livermore admired that quality in Keene and showed it himself when he switched sides in Union Pacific in 1906 and at the 1907 bottom. Both treated reversal as normal when evidence changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI, IX, XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q590. How do Livermore's warnings against early reversal fit with his advice to switch sides?

**A:** He urged switching when conditions change but warned against being "more royalist than the king" or selling before the engine stops back-firing. Adaptability means changing at the right time, not at the first doubt.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q591. How did TIME and Reminiscences describe Livermore's trading in the war markets?

**A:** Reminiscences details his gradual move from long to short in 1916; TIME summarises the period as "bulling and bearing" through the war markets for about $5 million.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q592. How does the line of least resistance connect to switching sides?

**A:** If prices move the easiest way, then when the easiest direction changes, the trader's position should change too. The concept builds side-switching into the method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X, XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q593. How do Livermore's views on past profits and loyalty to a side agree across his books?

**A:** Reminiscences says a side that has been generous is no reason to stay; How to Trade in Stocks says change your opinion immediately when the market does not act right. Neither profit history nor opinion should hold a trader.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

## Part 4 · Cross-Source Synthesis (two or more sources compared) — Admitting error and changing opinions

### Q594. How consistent was Livermore's rule about changing his mind?

**A:** Very: Reminiscences says to cease being wrong by getting out immediately; How to Trade in Stocks says change your opinion, and change it at once, when the market does not act right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q595. How do Reminiscences and Wyckoff agree on handling a trade that does not act right?

**A:** Reminiscences treats failure to act right as a signal to get out; Wyckoff reports Livermore closed any such trade whether it was at a small profit or a small loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Admitting error & changing opinions

### Q596. How did Livermore's rule on losing positions develop from 1908 to 1940?

**A:** In Reminiscences he admits keeping losing cotton and selling profitable wheat; by 1940 he says to take the first small loss and never average down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q597. How do the two books treat averaging down?

**A:** Reminiscences calls averaging a losing game one of the greatest blunders; How to Trade in Stocks shows its absurdity with a doubling example and says never to average losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q598. How do Anaconda's two appearances in Livermore's lessons compare?

**A:** In Reminiscences he sold Anaconda at a loss when it fell back below a level set in advance; in How to Trade in Stocks he sold when it failed to follow through above 300. Both times he acted on behaviour that contradicted his expectation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q599. How do "it fails to respond" in Reminiscences and "danger signals" in How to Trade in Stocks relate?

**A:** Both say that when a stock stops behaving as expected, that behaviour alone is reason enough to get out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q600. How does the railroad-track image appear in both books?

**A:** In Reminiscences he would sidestep an oncoming train; in How to Trade in Stocks he quotes a speculator who stepped off the track at a danger signal and got back in later. Both describe stepping aside without argument.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q601. How did Livermore's attitude toward anger at the market change between his books?

**A:** Reminiscences says getting angry at the market is like being mad at your lungs for pneumonia; How to Trade in Stocks admits he grew disgusted with cotton and lost a big move as a result.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q602. How do test positions in Reminiscences relate to Pivotal Points in How to Trade in Stocks?

**A:** Both let the market confirm an idea before full commitment: a test purchase must show a profit, and a Pivotal Point must show follow-through.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q603. How did Livermore's view of limit orders stay consistent?

**A:** In Reminiscences he said when you want to get out, get out, and never traded at limits; in 1940 he described breaking a related rule before the opening and calling it a mistake even though it worked.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q604. How do the two books treat hope as an obstacle to changing course?

**A:** Reminiscences says hope makes a trader hold losers; How to Trade in Stocks says traders hope a losing stock will recover exactly when they should fear the loss growing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q605. How do the 1923 "hunches" compare with the 1940 "subconscious tip-off"?

**A:** Both describe noticing a coming change before it can be explained — the Sugar episode and the 1906 urge in Reminiscences, and restless nights near turning points in How to Trade in Stocks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I, VI. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q606. Did Livermore treat early warning feelings as mystical?

**A:** No. Reminiscences attributes them to observation and experience; How to Trade in Stocks calls the inner tip-off a product of long study, while saying he usually preferred his formula.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

## Part 4 · Cross-Source Synthesis (two or more sources compared) — Adapting to venues and market structure

### Q607. How does Livermore's move from bucket shops to New York illustrate a changed venue?

**A:** Reminiscences shows his tape-reading system failing when real execution replaced printed prices; Wikipedia records his May 1901 loss because the ticker lagged.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, III. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q608. How do Reminiscences and Wikipedia describe the bucket shops' efforts to stop Livermore?

**A:** Reminiscences describes special margins, premiums and bans; Wikipedia says the last shop to take him widened spreads and margins. In both, the venue changed its terms to beat him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q609. How did Livermore's liquidity lessons develop from Reminiscences to his 1940 book?

**A:** Reminiscences says a big operator must sell when there is a market to absorb his stock; How to Trade in Stocks says narrower markets make big positions dangerous to exit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII, XI. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Venue, execution & market structure

### Q610. How does the Stratton corn episode compare with the 1908 July cotton exit?

**A:** In both, Livermore needed outside demand to exit a large position: he created it in corn by working on traders' expectations, and in cotton a newspaper story created it for him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q611. How do bucket-shop margin wipeouts relate to Livermore's later danger signals?

**A:** The automatic close in bucket shops acted as a built-in stop; in real markets he had to replace it with his own danger signals and discipline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Venue, execution & market structure

### Q612. How do Livermore's use of many brokers in 1929 and his writing on large positions connect?

**A:** Wikipedia says he used over 100 brokers to hide his shorts; Reminiscences explains that a big line cannot be handled quietly and must be fitted to available demand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q613. Did Livermore's trading skill transfer to other businesses?

**A:** No. How to Trade in Stocks says he never made a dollar outside Wall Street, and TIME says he never learned to turn trading wealth into control of a business.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Venue, execution & market structure

## Part 4 · Cross-Source Synthesis (two or more sources compared) — Reading conditions and regime change

### Q614. How did Livermore's focus shift from the tape to general conditions across Reminiscences?

**A:** He learned the big money lies in main movements (Ch. V), stopped confining himself to daily fluctuations (Ch. VIII) and called studying general conditions his greatest discovery (Ch. IX).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, VIII, IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q615. How do Reminiscences and the 1940 preface describe Livermore's study of conditions?

**A:** Reminiscences shows him adding trade reports, earnings and statistics to tape reading; Dies wrote that he studied world and domestic conditions with almost fanatical intensity for forty years.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q616. How do Reminiscences and Wyckoff agree on daily study of conditions?

**A:** Reminiscences compares the trader to a physician who keeps up with science; Wyckoff describes him studying banking, trade and credit each morning before breakfast.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

### Q617. What did Livermore repeatedly call his strongest allies?

**A:** Conditions: in his 1906–07 bear campaign they were his truest allies, and against the Tropical Trading insiders he said the strongest ally of all is conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII, XVIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q618. How did Livermore describe the way bull markets end in both books?

**A:** Reminiscences says a market stops being a bull market long before prices break generally, signalled by leaders not coming back; How to Trade in Stocks gives rules for when a stock fails to carry through its Pivotal Point.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q619. How do Livermore's comments on precedent show both its value and its limits?

**A:** He said history repeats in Wall Street, yet he described a mathematician ruined when World War I upset all precedents. Precedent helps until conditions change underneath it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q620. How did Livermore treat news in both books?

**A:** Reminiscences says the public's reaction to news depends on the market's state; How to Trade in Stocks says to wait for the market to confirm a news-based opinion, since an overbought market may ignore good news.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q621. How do the two books treat waiting for reasons before acting?

**A:** Reminiscences says the reason can wait; How to Trade in Stocks says the reasons usually become public only when it is too late, as in the 1939 steel stocks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q622. How does "the market is six to nine months ahead" fit Livermore's 1940 views?

**A:** Reminiscences says the market moves ahead of conditions; How to Trade in Stocks says speculation is anticipating coming movements. Both point the trader to future conditions, not present ones.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

## Part 4 · Cross-Source Synthesis (two or more sources compared) — Leaders and groups

### Q623. How did Livermore's thinking on market leaders develop between his books?

**A:** Reminiscences shows him tracking the 1916 leaders that stopped coming back; How to Trade in Stocks says leaders change like fashions and a trader must stay mentally flexible.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q624. How do Chester Motors and the 1925 rye-wheat case compare?

**A:** In both, a market that broke its normal relationship with its group — Chester Motors lagging its group, rye lagging wheat — warned Livermore that something had changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q625. How does Livermore's 1916 rotation compare with his late-1920s utilities mistake?

**A:** In 1916 he treated groups separately, shorting stalled leaders while buying new ones. In the late 1920s he assumed all groups had topped at once and lost money in utilities.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q626. How do the two books agree on watching only a few stocks?

**A:** Reminiscences warns against stocks that refuse to follow their group leader; How to Trade in Stocks says to study two leaders in a few groups rather than the whole market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q627. How does using two stocks to confirm a trend relate to group behaviour in Reminiscences?

**A:** Reminiscences observes that stocks in a group tend to move together; the 1940 rules use a pair of related stocks so a single false move does not trigger a reversal.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

## Part 4 · Cross-Source Synthesis (two or more sources compared) — New rules, regulation and outside forces

### Q628. How did changes in rules affect Livermore at different points in his career?

**A:** Bucket shops changed terms and banned him; Morgan asked him to stop shorting in 1907; the government ended his cotton corner and fixed coffee prices; and the SEC changed trading rules in 1934.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I, XV. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q629. How did Livermore respond differently to Morgan in 1907 and to coffee price-fixing during the war?

**A:** In 1907 he complied and turned to the long side profitably. With coffee, the intervention came after his position was built and took away his profit, which he resented as unfair.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q630. How do Reminiscences and TIME view the changes in Wall Street over Livermore's life?

**A:** Reminiscences says by the early 1920s bucket shops were gone and regulation stronger; TIME says by 1937 the market was too regulated for his style of comeback.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q631. How do Livermore's 1940 comments on narrower markets compare with TIME's view of the SEC era?

**A:** Livermore said the old big-volume speculator had little chance and a patient semi-investor would replace him; TIME said the SEC era blocked his comeback. Both describe an environment that no longer fitted his old style.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders"; Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q632. How does Livermore's "weapons change, strategy remains" idea apply to his own later career?

**A:** Reminiscences says methods change while human behaviour stays the same; by 1940 he shifted to teaching a method suited to slower, more selective trading, while still relying on crowd psychology.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q633. How did Livermore adapt in 1939–1940 when large-scale trading became harder?

**A:** Wikipedia says he opened an advisory business selling a technical system, and he published How to Trade in Stocks — turning his knowledge into products.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

## Part 4 · Cross-Source Synthesis (two or more sources compared) — Learning, rebuilding and evolving the method

### Q634. How did Livermore's record-keeping evolve over his life?

**A:** From a boyhood notebook of predictions checked against the tape, to records combining time and price, with trend changes marked in different ink colours.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point"; Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q635. How do the two books agree that nothing is new in speculation?

**A:** Reminiscences presents it as a lesson learned at fourteen; How to Trade in Stocks says forty years of records proved nothing new happens.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q636. How did Livermore's view of losses as teachers develop?

**A:** Reminiscences treats losses as tuition and says losing everything teaches what not to do; How to Trade in Stocks says to study the record after each mistake and wait for the next opportunity.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV, XIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q637. How did Livermore's comebacks follow a similar pattern?

**A:** After 1901 he rebuilt in bucket shops; after 1908 he started small in Chicago and at Williamson's; after 1914 he cleared his debts through bankruptcy and waited weeks for one sound trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, XIII, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q638. How did Livermore's patience in 1915 contrast with his youthful impatience?

**A:** As a youth he traded out of season and felt he had to trade constantly; in 1915 he stayed away from his broker for weeks until Bethlehem Steel was ready.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, IV, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q639. How did Livermore protect himself from his own spending and risk-taking after recoveries?

**A:** After 1915–16 he bought annuities and set up trusts; in 1940 he urged traders to withdraw half their profits and keep them separate.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q640. How do the two books treat the need for self-knowledge in adapting?

**A:** Reminiscences says a trader must know himself and his capacity for folly; How to Trade in Stocks admits he was subject to impatience and other human weaknesses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII, XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q641. How consistent was Livermore about tips and outside influence?

**A:** Reminiscences warns against tips, persuasive personalities and gratitude overriding judgment; How to Trade in Stocks warns against inside information, flattery and temptation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII, XIII, XVI. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand"; Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q642. What do the Percy Thomas and Dan Williamson episodes have in common?

**A:** In both, another person overrode Livermore's reading of the market — persuasion with Thomas, gratitude with Williamson — and both cost him dearly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII, XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q643. How do Livermore's comments on rigid systems compare across his books?

**A:** Reminiscences criticises the "inelasticity" of tape-worms and says he had no inflexible system as a manipulator; How to Trade in Stocks says no guide is 100 per cent right and readers should build their own.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, XX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

## Part 4 · Cross-Source Synthesis (two or more sources compared) — Standing aside and sizing

### Q644. How do the two books agree on not trading in unsuitable markets?

**A:** Reminiscences describes the Wall Street fool who trades constantly and the lean 1911–14 years; How to Trade in Stocks says only four or five commitments a year may be justified.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, XIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q645. How did Livermore's view of capital and adaptability develop?

**A:** Reminiscences says a trader needs enough margin to take small losses calmly while testing; How to Trade in Stocks says to guard capital so no loss jeopardises future operations.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q646. How do the two books describe building positions as evidence improves?

**A:** Reminiscences says buy on a rising scale and stop if the first lot shows no profit; How to Trade in Stocks says each purchase should be at a higher price than the last.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII, X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q647. How does "sell down to the sleeping point" relate to the restless nights in How to Trade in Stocks?

**A:** Both treat sleep as a signal: a position too big to sleep with should be reduced, and sudden sleeplessness can warn of a change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q648. How did Livermore's view of size change with market depth?

**A:** In Reminiscences he wanted the biggest market so he could trade heavily when right; in 1940 he warned that narrower markets made big positions dangerous.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

## Part 4 · Cross-Source Synthesis (two or more sources compared) — Adaptability across Livermore's career

### Q649. How did Livermore's relationship with venues change from 1891 to 1940?

**A:** He moved from bucket shops to New York brokerages, back to bucket shops, then to major stock and grain markets, and finally to selling a method — adapting to each change in where and how he could trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q650. How did Livermore's trading horizon change between his early and later career?

**A:** Early he bet on next-tick moves; by 1906–07 he planned campaigns around general conditions; in 1940 he recommended only a few well-timed commitments a year.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III, IX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q651. How did Livermore's size change across his comebacks?

**A:** Each comeback began small — five hundred shares in 1915, modest trades in Chicago after 1908 — and grew as results confirmed his judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q652. How do Livermore's successes and failures in adaptation compare?

**A:** Successes came when he followed conditions and the tape (1907, 1916, 1925 wheat); failures came when persuasion, gratitude, impatience or generalisation overrode them (1908 cotton, Williamson, the cotton blunder, 1920s utilities).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX, XII, XIII, XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders"; Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Learning from mistakes & evolving the method

### Q653. How do Reminiscences and TIME describe the role of luck in Livermore's adaptations?

**A:** Reminiscences says lucky accidents tend to follow the line of least resistance; TIME called his 1906 profit an act of God. Both note that being positioned with conditions helped him benefit from surprises.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* News, surprises & the unexpected

### Q654. How did Livermore's independence help and hurt his adaptability?

**A:** It let him go against the crowd when conditions changed, as in 1906 and 1907. But when he let others sway him, as with Percy Thomas and Williamson, he failed to adapt.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI, IX, XII, XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q655. How do Reminiscences and Wyckoff describe Livermore's need for a clear mind to adapt?

**A:** Reminiscences says he went to bed early and kept pleasure out of trading hours; Wyckoff says he studied conditions each morning with a fresh mind.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 · Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Learning from mistakes & evolving the method

### Q656. How did Livermore's view of investors stay consistent?

**A:** Reminiscences says the speculator is not an investor; How to Trade in Stocks says investors who let positions ride regardless of conditions are the big gamblers.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q657. How do Livermore's two books describe the value of distance from the market?

**A:** Reminiscences says he saw his mistakes more clearly from a distance; How to Trade in Stocks praises the man from the mountains who stayed away from minor moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q658. How do the two books treat the end of a move?

**A:** Reminiscences says the chance to take profits usually comes at the end of a move and is recognised by experience; How to Trade in Stocks gives danger signals and Pivotal Point failures as signs of the end.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?"; Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q659. How did Livermore's experience with manipulation inform his view of adapting to the market?

**A:** As a manipulator he said he still had to follow the line of least resistance and quit when a stock stopped responding — even manipulation had to adapt to the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX, XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q660. How do Reminiscences and How to Trade in Stocks describe the trader's inner enemies?

**A:** Reminiscences says the speculator's chief enemies are within — hope and fear; How to Trade in Stocks calls the human side of every person the greatest enemy.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q661. How do Livermore's books treat stubbornness versus conviction?

**A:** He praised sitting tight when the market confirms you and standing pat against insiders when conditions support you, but said to change immediately when the market does not act right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, XVIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q662. How did Livermore's view of tape reading change?

**A:** As a youth he relied on the tape alone; later he said tape reading is only part of the job and must be combined with general conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I, IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q663. How do the two books treat waiting after a mistake?

**A:** Reminiscences shows him waiting weeks for Bethlehem Steel after bankruptcy; How to Trade in Stocks says to clear out, study the record and wait for the next opportunity.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

## Part 4 · Cross-Source Synthesis (two or more sources compared) — Comparing sources on change

### Q664. How do Wikipedia and Reminiscences agree on the cause of Livermore's early New York losses?

**A:** Wikipedia says the ticker was not updated fast enough in May 1901; Reminiscences says the tape lagged far behind the market. Both point to a method that relied on timely quotes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q665. How do Wikipedia and Reminiscences describe Livermore's 1907 turn?

**A:** Wikipedia says he stopped shorting at Morgan's request and profited from the rebound; Reminiscences describes him covering and buying at the panic climax.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

### Q666. How do TIME and How to Trade in Stocks describe the 1925 grain campaign?

**A:** TIME says he bought wheat as it rose, turned bear at the top and shorted heavily; How to Trade in Stocks describes rye's lag as the warning and his test sales.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q667. How do TIME and Reminiscences describe the 1915 comeback?

**A:** Both describe waiting for Bethlehem Steel to be ready; TIME says six weeks and a 45-point jump the next day, Reminiscences describes waiting and buying as it crossed par.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Rebuilding after ruin & comebacks

### Q668. How do Wikipedia and TIME describe the SEC's effect on Livermore?

**A:** Wikipedia says the SEC's new rules affected his trading; TIME goes further, saying they blocked his comeback.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q669. How do Reminiscences and Wikipedia treat the cotton episodes?

**A:** Reminiscences tells the 1908 Percy Thomas loss and the July cotton exit; Wikipedia names Theodore Price and adds the post-war corner ended by President Wilson.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI, XII. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Commodities & different markets

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Switching sides as the market changes

### Q670. A trader has been long for a year and made good money, but the leading stocks have stopped making new highs and fail to recover after drops. How would Livermore's rules apply?

**A:** His 1916 account treats leaders that react and do not come back as a warning that the bull market is ending. The rule implies reducing longs and preparing to change sides — not staying long because the side has been profitable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q671. A trader feels loyal to the bull side because it made him rich. What would Livermore's principle say?

**A:** That past generosity from one side is no reason to stay on it. Once the warning comes, the trader should be ready to switch, as Livermore did in 1916.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q672. The market has turned down for two weeks after a long rise. Should a trader immediately go fully short, under Livermore's approach?

**A:** His rule implies not. He warned against being more royalist than the king and against selling heavily before the old trend stops back-firing. He would begin gradually and add as the new trend is confirmed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q673. A trader's notes keep calling the market "bullish" even after prices have fallen for weeks. What would Livermore suggest about the language?

**A:** In 1940 he replaced bullish and bearish with Upward Trend and Downward Trend because those labels make reversal easier to accept. Describing the present trend helps a trader notice that it has changed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q674. A trader is short during a panic and the selling suddenly turns into total demoralisation. What does Livermore's rule imply?

**A:** He said it is wise to cover shorts whenever complete demoralisation suddenly develops. A panic climax is when a bear should consider turning, as he did in 1907.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q675. After covering shorts at a panic low, a trader sees strong buying return. Would Livermore stay out or consider buying?

**A:** His 1907 example shows he covered and then bought at the panic climax. The rule implies being open to the long side once the evidence shows the decline is exhausted.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

### Q676. A commodity a trader has been buying makes a top and starts falling with heavy volume. How did Livermore handle a similar situation in 1925?

**A:** TIME reports that after buying wheat on the way up, he turned bear at the top and sold short heavily. His approach implies switching sides when the market's direction changes, not just exiting.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q677. A trader is bearish on the overall economy but the market keeps rising for months. What would Livermore's 1901 experience suggest?

**A:** In 1901 he knew the boom had to end but lost every time he sold short too soon. His experience implies waiting for the market itself to turn rather than acting on a general opinion.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q678. A trader went short too early and was stopped out three times. What lesson does Livermore's 1906–07 bear campaign offer?

**A:** Being early cleaned him out completely before the bear market came. The lesson is that a correct view needs correct timing; after repeated losses, the trader should wait for clearer confirmation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q679. A market is falling, but one stock keeps rising against it. How would Livermore treat that stock?

**A:** He treated Reading's rise during a bear market as an exception that conditions would eventually correct, but he did not ignore it. The rule implies being careful about shorting a stock that is acting strongly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III, VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q680. The market starts rising after a long decline, but the trader's records still show a Downward Trend. What would Livermore's method say?

**A:** His method lets the records, not the trader's hopes, show when the trend has changed. The trader should wait until the records confirm an Upward Trend before switching.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key"; Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q681. A trader wants to catch the exact top before switching to short. What would Livermore say?

**A:** Never try to sell at the top; sell after a reaction if there is no rally. The first and last eighths are the most expensive, so switch once the turn is evident.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q682. A trader is in a bull market but keeps taking small profits on every rise. What did Livermore learn from the same habit?

**A:** He found that taking small profits in a bull market kept him from growing rich. Partridge's "it's a bull market" lesson implies holding through normal reactions while the trend lasts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q683. A trader is short a stock that has just made a new high after a long base. What would Livermore's Union Pacific example suggest?

**A:** His rules imply reassessing the short: he said to cease being wrong by getting out at once, and that stocks are never too high to buy when the line of least resistance points up. In 1906 he also went from short to long Union Pacific when the tape turned strong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI, IX, X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q684. Can a trader be long some stocks and short others at the same time under Livermore's approach?

**A:** Yes. During the 1916 transition he shorted stalled leaders while keeping or buying stronger stocks, before turning fully bearish once the market had clearly turned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q685. A market turns down sharply but then rallies strongly the next week. Should the trader conclude the bear phase is over?

**A:** Livermore's 1906–07 experience implies caution: early in a bear market the old trend can back-fire. He would watch whether the rally holds before reversing again.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII, IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q686. A trader is unsure whether the market is in a bull or bear phase. What did Livermore say the trader needs to know above all?

**A:** Whether it is a bull or a bear market. If the trader cannot tell, the rule implies trading lightly or standing aside until it becomes clear.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q687. A trader feels embarrassed to turn bearish after telling friends he was bullish. How would Livermore's principles apply?

**A:** He said his only prejudice was against being wrong. Public statements or pride should not stop a trader from switching when conditions change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q688. A stock that has risen for months starts falling slowly with only small rallies. What did Livermore say this pattern means?

**A:** That the line of least resistance has changed from up to down. The rule implies treating the stock as being in a new downward phase.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q689. In a strong uptrend a stock drops sharply in one day — far more than it has before. How would Livermore read this?

**A:** As an abnormal reaction and a danger signal. He said never fear a normal reaction but be very fearful of abnormal ones; the rule implies stepping aside.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — When the trader's view is wrong

### Q690. A trader buys a stock and it immediately starts falling. What would Livermore's test-position rule say?

**A:** If the first purchase does not show a profit, do not add — you have begun wrong. The rule implies cutting the trade or at least not increasing it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII, X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q691. A trader keeps adding to a losing position because it is "cheaper now." What would Livermore say?

**A:** That averaging a losing game is one of the greatest blunders. He would advise taking the small loss instead of adding.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q692. A trader's analysis says a stock should rise, but the stock keeps going down. What did Livermore say to trust?

**A:** The market. Markets are never wrong but opinions often are, and an opinion is worthless unless the market acts in line with it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q693. A trader promises to sell a losing stock "on the next rally." Based on Livermore's warning, what often happens?

**A:** When the rally comes the stock seems fine again, the trader forgets the plan, and the rally fades into a bigger decline. The rule implies acting on the signal, not waiting for a rally.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q694. A trader gets a margin call. According to Livermore, what is the message?

**A:** That you are on the wrong side. He called it the one sure tip from a broker and advised closing out rather than adding money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q695. A trader holds a position that showed a profit but is now flat after weeks of no progress. What would Livermore suggest?

**A:** He warned against letting a stock go stale and against patience turning into complacency. The trader should reassess whether conditions still support the position.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q696. A trader is sure a stock will rise but cannot explain why it keeps falling. What does Livermore's "no diagnosis, no prognosis" rule say?

**A:** If you cannot tell what is wrong, you cannot predict the direction, so there is no profit in staying committed. The rule implies getting out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q697. A trader closed a winning position too early and the stock kept rising. Should the trader refuse to buy back at a higher price?

**A:** Livermore did the opposite with wheat: he re-entered at a higher price after exiting too soon. The rule implies accepting the mistake and acting on the continued strength.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q698. A trader's position goes against him slightly the day after he buys. Should he panic?

**A:** Not necessarily. Livermore distinguished normal reactions from abnormal ones and a pause from a reversal. The trader should check whether the move is normal or a real change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q699. A trader set a planned exit level in advance and the stock reaches it. Should he change the plan because he still believes in the stock?

**A:** Livermore's Anaconda example says no: he sold everything when it fell back to his preset level, despite others' doubts. The plan exists to make changing course easier.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q700. A trader tries to sell a losing position only at a specific price that the market never reaches. What would Livermore advise?

**A:** When you want to get out, get out. He said limits can stop you from ever getting out.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q701. A trader has been wrong three times in a row on the same idea. What did Livermore's cotton blunder teach about this?

**A:** That repeated impatient entries and disgusted exits can make you miss the real move. The trader should stop, study what went wrong and wait for the market to confirm the idea.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q702. A trader is angry at the market for a loss. What would Livermore say?

**A:** That anger at the market is like being mad at your lungs for pneumonia. The useful response is to adjust, not to resent.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII, XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q703. A trader feels uneasy about a large position for no clear reason. What did Livermore describe doing in similar cases?

**A:** He described restless nights before market turns and said he had benefited from heeding such signals, though he usually preferred his formula. The trader might reduce exposure and look for confirmation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q704. A trader has a losing position and a winning one but needs cash. Which would Livermore sell?

**A:** The loser. His rule: always sell what shows a loss and keep what shows a profit. He broke it with Percy Thomas and called it inexcusable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q705. A trader refuses to sell a falling "blue chip" because it is a quality company. What would Livermore say?

**A:** That changed conditions can turn even the safest investments into speculations, as with once-safe railroad stocks. The stock must be judged by present behaviour, not reputation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q706. A stock falls well below where it was bought and the trader says "it will come back to its old high." How would Livermore respond?

**A:** He told traders to forget the old high and judge a stock by its current action. The past price is not a reason to hold.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q707. A trader is right about the direction but lost money because he got in too early. What would Livermore say about this?

**A:** That a correct view acted on too soon still loses. The time was not ripe; close out and re-enter when the market confirms.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q708. A trader wants to wait for news explaining why his stock is falling before acting. What did Livermore say?

**A:** That the reason usually becomes known only when it is too late, as with the 1939 steel stocks. The behaviour itself is the signal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q709. A trader keeps a written record of all trades. How would Livermore use it after a mistake?

**A:** To study what went wrong and find the cause, then apply the lesson. He said to clear out, keep smiling, study the record and wait for the next opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — When the method stops working

### Q710. A trading system that worked for years suddenly starts producing loss after loss. What does Livermore's own experience suggest?

**A:** When his bucket-shop system failed in New York, he eventually saw the setting had changed. The trader should ask what condition the system relied on and whether it still holds.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q711. A trader's method is still making money sometimes, so he does not want to change it. What warning did Livermore give?

**A:** That partial success slowed his own learning; occasional wins let him keep a defective method. Mixed results can hide the need to change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q712. A trader cannot explain why his method stopped working. What did Livermore say must come first?

**A:** Stating the problem clearly. He said an unstated problem is hopeless to solve.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q713. A trader relies entirely on past price patterns. What happened to the mathematician in Livermore's story?

**A:** He won for years until World War I upset all precedents, and then lost heavily. The rule implies checking whether the conditions behind a pattern still exist.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q714. A trader's backtests look excellent but the market has changed structurally. What would Livermore's experience imply?

**A:** His bucket-shop method looked excellent until the venue changed. Results from one environment do not prove a method will work in a different one.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q715. A trader has a rigid rule set and refuses any exceptions. Did Livermore follow rigid systems?

**A:** He followed his recording rules strictly, but said no guide is 100 per cent right and, as a manipulator, he had no inflexible system. He kept principles fixed while adjusting methods.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q716. A trader wants to copy Livermore's method exactly. What did Livermore say about using other people's guides?

**A:** That a guide works best for the person who built it, and readers should develop their own through their own records.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q717. A trader finds that chasing small intraday moves is not working. What change did Livermore make in a similar situation?

**A:** He shifted from betting on small fluctuations to anticipating large movements, which he called the change of supreme importance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III, V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q718. A trader's method is based only on price charts. What did Livermore add to his own approach?

**A:** Study of general conditions — trade reports, earnings, money and credit. He said this was his greatest discovery beyond the tape.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q719. A trader keeps losing money but blames brokers and execution. What did Livermore realise about the same excuse?

**A:** He first blamed poor execution, then recognised the deeper cause was a method that did not fit the real market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q720. A trader has several types of losses mixed together. What did Livermore do before his third New York attempt?

**A:** He separated losses he understood — trading out of season and the lagging tape — from those he had not yet explained, so he knew what to change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q721. A trader wonders whether to step away from the market after a string of losses. What did Livermore say about distance?

**A:** He said he could see the whole better from a little distance and used time away to think calmly about his mistakes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV, XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q722. A trader's records are full of minor swings and confuse him. What did Livermore do?

**A:** He decided minor swings were no longer his concern and changed his records to focus on important trends.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q723. A trader adds a new indicator and it partly works. What did Livermore say about partly right ideas?

**A:** That even an idea that was only partly right left something useful, which later ideas built on. Methods improve in layers.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q724. A trader thinks he has learned everything after many years. What did Livermore say after forty years?

**A:** That he was still discovering new rules to apply to speculation.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q725. A trader has a successful year and wants to trade much bigger. What did Livermore warn about?

**A:** That success brings the temptation to become careless or too ambitious, and that fast money is unhealthy because it upsets balance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders"; Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q726. A trader learns a lot from losses but ignores what his wins could teach. What did Livermore say about partial victory?

**A:** That there is as much to learn from partial victory as from defeat, such as being right but not making as much as one should.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q727. A trader's method works in trending markets but not in sideways ones. How would Livermore adapt?

**A:** He would not force it. He described the flat 1911–14 market as offering nothing to his method; the rule implies trading less until a trend appears.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII, XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Learning from mistakes & evolving the method

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Changing venues, liquidity and position size

### Q728. A trader who did well in a small, fast market moves to a much larger exchange. What would Livermore's experience warn?

**A:** That the new venue may execute orders differently and his edge may disappear. Livermore lost his stake when he moved from bucket shops to a real brokerage.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q729. A trader's orders are being filled at worse prices than the screen shows. What did Livermore learn from a similar problem?

**A:** That a method relying on the displayed price fails when execution differs. He had to change from guessing small ticks to anticipating larger moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q730. During a fast crash the quotes the trader sees are delayed. What does Livermore's May 9, 1901 experience suggest?

**A:** That being right about direction is not enough when quotes lag; orders may fill far from expected prices. The trader should avoid impulsive reversals based on stale information.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q731. A broker raises a trader's margin requirements and costs. How did Livermore respond to similar changes in bucket shops?

**A:** He kept trading within the new limits while his edge allowed, and moved on when the venue no longer let his method work.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q732. A trader's position has grown so large that selling it would push the price down. What did Livermore say about this?

**A:** That a big operator must sell when there is a market to absorb his stock, not just when he wants to. He might need to sell into strength or wait for demand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII, XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q733. A trader is short a thinly traded commodity and other traders know it. What did Livermore do in the Stratton corn corner?

**A:** He used the market's expectations to create selling in corn so he could cover. The rule implies planning the exit around liquidity, not just price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q734. A trader holding a large position sees sudden heavy buying from an unexpected news story. What would Livermore's July cotton exit suggest?

**A:** That such a burst of demand may be the best chance to unload a large position. He used a newspaper story's buying rush to sell cotton at the top.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q735. A trader just lost most of his capital. Should he trade the same size as before, according to Livermore's approach?

**A:** No. After 1908 he started very conservatively and accepted that rebuilding would take longer. Size should fit current capital.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q736. A trader who once traded large size feels awkward trading small. What did Livermore say about the same feeling?

**A:** He feared he would not judge well with small positions after years of big ones. The adjustment is real, but it is necessary after a loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q737. A trader wants to buy a full position at once. What did Livermore recommend instead?

**A:** Buy part first and add only if the market moves in his favour. Each purchase should be at a higher price than the last.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q738. A trader is losing sleep over the size of a position. What advice from Reminiscences applies?

**A:** Sell down to the sleeping point — reduce the position until you can carry it calmly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q739. A trader's market has become much less liquid than it used to be. What did Livermore say about narrow markets in 1940?

**A:** That a large wrong position could not be exited without a devastating loss, so the trader should trade more selectively and look before he leaps.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q740. A trader with a large short position sees the market panic. Is this a good time to cover, according to Livermore?

**A:** Yes. He said a large short cannot always be covered without pushing the price up, but sudden demoralisation provides the liquidity to cover.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q741. A trader is asked to trade through many brokers to hide a large order. What does Livermore's history show about this practice?

**A:** Wikipedia reports he used more than 100 brokers in 1929 to hide his shorts. It shows how very large positions needed a different approach to execution.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q742. A trader is doing well in stocks and wants to invest in an unrelated business. What did Livermore say about his own outside ventures?

**A:** He never made a dollar outside Wall Street and lost millions in other ventures. The rule implies caution about assuming skill transfers to a new field.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Venue, execution & market structure

### Q743. A trader doubles his capital quickly. What would Livermore's 1940 rule suggest?

**A:** Withdraw half the profit and set it aside as a reserve.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q744. A trader has only enough capital for one good trade. What did Livermore do in a similar position in 1915?

**A:** He waited weeks for a trade he was nearly certain of, because he had to win on the first try.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Adjusting size & capital to circumstances

### Q745. A trader is unsure how much to risk on a new idea. What did Livermore say to decide right after committing?

**A:** How much money you are willing to lose if you are wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Quiet, dull and directionless markets

### Q746. The market has moved sideways for months with no clear trend. What would Livermore's rules suggest?

**A:** That such markets offer little to a trend-following method. He described 1911–14 as a market where no money could be made and advised against forcing trades when conditions are unsuitable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII, XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q747. A trader feels he must make money every week. What did Livermore say about this attitude?

**A:** He called the man who must trade all the time the Wall Street fool, and said even professionals lose by expecting to take home money every day.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q748. A trader has no clear opportunity but is bored. What would Livermore suggest?

**A:** Do nothing. He said in 1940 that periods of waiting are when others lay the foundation for your next opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q749. A trader in a quiet market keeps placing small trades to stay busy. How did Livermore describe the result of such dabbling?

**A:** He said that whenever he lost patience and fiddled around for small profits between real opportunities, he lost money.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q750. A trader asks how many trades a year Livermore thought justified. What was his answer?

**A:** Possibly four or five a year. The rest of the time the market is preparing its next big move.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q751. A trader is waiting for a stock to reach a key level, but it is taking weeks. What did Livermore do in a similar situation in 1915?

**A:** He stayed away from his broker so he would not be tempted to trade early, and bought only when Bethlehem Steel was ready.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q752. A trader keeps trading because the trading screen is in front of him all day. What did the "man from the mountains" do differently?

**A:** He lived far from the market with three-day-old quotes, visited his broker a few times a year and acted only when his records showed a real change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q753. A trader is pressured to trade to pay an upcoming bill. What did Livermore warn?

**A:** That trying to make the market pay a specific bill is one of the most prolific sources of loss, because the trader cannot wait for suitable conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q754. A trader has a strong opinion but the market is not confirming it. Should he act anyway?

**A:** Livermore said not to be too anxious to get in; wait and watch until the market confirms the opinion.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q755. A trader wants to play every stock he has an opinion on. What card-game comparison did Livermore make?

**A:** The urge to play every hand. He called it the speculator's greatest enemy if not guarded against.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q756. A trader's favourite stock is behaving unclearly. What does Livermore's advice on narrow markets imply?

**A:** Not to anticipate. Wait until the market shows which way the line of least resistance runs.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q757. After a big winning campaign, should a trader keep trading immediately, according to Livermore's behaviour?

**A:** Not necessarily. After his 1927 campaign, TIME says he went on vacation; after 1907, he went fishing. Stepping back after a big move can be part of good judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q758. A trader thinks being out of the market means missing opportunities. How would Livermore answer?

**A:** That money cannot be made consistently by trading every day or week, and that the real opportunities come only a few times a year.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q759. A trader is in debt and worried while trying to trade his way out. What did Livermore conclude in a similar situation?

**A:** That he could accomplish nothing useful while worried. He chose to clear his debts through bankruptcy so he could trade with a clear mind.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q760. A stock has been trading in a narrow range for weeks. What did Livermore say about buying before it breaks out?

**A:** Wait until it shows which way it will go. Buying in a narrow range is anticipating rather than following the line of least resistance.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Leaders, groups and rotation

### Q761. The stocks that led the last rally are no longer rising, but other groups are. What did Livermore say about changing leadership?

**A:** That old leaders drop out like old fashions and new ones take their place. A trader should identify the new leaders rather than stay with the old ones.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q762. One industry group has clearly topped. Should a trader short the whole market?

**A:** Livermore made that mistake in the late 1920s and lost heavily in utilities. His rule: act on the group that has signalled, and wait for other groups to give their own signals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q763. A stock is lagging while the rest of its group rises. How would Livermore treat it?

**A:** As a warning. He sold Chester Motors when it lagged its group and said to beware of buying a stock that refuses to follow its group leader.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q764. A trader follows fifty stocks and feels confused. What would Livermore recommend?

**A:** Watch fewer. He suggested analysing two leading stocks in each of a few prominent groups.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q765. A trader wants to confirm a trend change using one stock. What extra check did Livermore's 1940 rules use?

**A:** A second, related stock. The combined behaviour reduces the risk of a false signal from one stock.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q766. Wheat and rye usually move together, but rye starts lagging. What did Livermore make of a similar case in 1925?

**A:** He took rye's failure to lead as a sign that something was wrong, tested the market by selling rye, and acted on the weakness.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q767. The company's own insiders are not buying their stock while it rises. What would Livermore's principle say?

**A:** When the people who ought to want a stock do not want it, there is no reason for an outsider to want it either.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q768. In a strong market some stocks act well and some act poorly. How did Livermore size positions in such a case?

**A:** He bought heavily in U.S. Steel, which acted right, and held back in Utah Copper, which did not. Exposure followed each stock's behaviour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q769. A trader is shorting old leaders at the end of a bull market. Should he short the new leaders that are still rising?

**A:** In 1916 Livermore bought the new leaders while shorting the stalled old ones, and only shorted the new ones when they too stalled.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q770. A stock's sector peers are being sold hard, but the stock holds steady. What would Livermore watch for?

**A:** Whether it continues to resist. Stocks in a group tend to move together, so the trader should watch whether it eventually follows or shows real independent strength.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q771. A trader wonders whether yesterday's market leaders will lead the next advance. What did Livermore say?

**A:** Not to assume so. Today's leaders may not lead two years from now; stay mentally flexible.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q772. A trader cannot make money in the leading stocks. What did Livermore say this means?

**A:** That he will not make money in the market as a whole. The leaders are where the main trend shows most clearly.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q773. A trader sees one bank stock collapse and assumes all bank stocks will. What would Livermore's group rule suggest?

**A:** Check whether a second stock in the group confirms it. One stock's move may be specific to that company.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders"; Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — News, shocks and the unexpected

### Q774. A major disaster happens but the market barely reacts at first. How did Livermore respond after the 1906 earthquake?

**A:** He judged the market had not yet understood the consequences and increased his short position.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q775. Very good news is announced, but the stock falls. What would Livermore's view of news suggest?

**A:** That the public's reaction to news depends on the market's state; after a long rise, the market may be overbought and ignore good news. The market's reaction matters more than the news.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q776. An unexpected event suddenly moves the market in the trader's favour. What did Livermore do in a similar case?

**A:** He covered his shorts at once, saying a trader should use the opportunity a kindly fate offers.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q777. A trader has bet on a specific outside event happening. What did Livermore's German peace-note experience show?

**A:** When he was positioned with the line of least resistance, surprises helped; in cotton, where he had bet on an outside event, the surprise hurt.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q778. A trader wants to bet on an unlikely shock happening. What did Livermore say about betting on the unexpected?

**A:** That however often the unexpected happens, a trader cannot bet on it; he must bet on probabilities and be ready to act when the unexpected comes.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q779. A trader hears frightening news but the trend has not changed. How would Livermore weigh it?

**A:** He said news coming out between sessions is usually in line with the line of least resistance. If the trend holds, the market is telling him the news does not change conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q780. A trader is told that a stock is falling because of a bear raid. How would Livermore respond?

**A:** He said he never saw a bear raid cause a big, lasting decline. A persistent fall usually means something is wrong with the company or the market for it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q781. A trader learns the reason for a move only after it has happened. What did Livermore say about this?

**A:** That the reason usually becomes public too late. The trader must learn to act on behaviour first.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q782. A trader is caught by a sudden event he could not have foreseen. How did Livermore view such losses?

**A:** Like an inconvenient storm — part of the gamble. He accepted them but insisted on keeping a margin of safety so they could not ruin him.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q783. A trader wants to protect himself from rare, extreme moves. What did Livermore say?

**A:** That although extreme moves are rare, they are exactly the ones that cause disaster if not prepared for. Keep commitments within safe limits.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q784. Headlines are all positive, yet the stock market keeps falling. What would Livermore's view suggest?

**A:** That the market moves ahead of conditions, so it may be anticipating trouble. He said the real news is not in the headlines.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979 · Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* News, surprises & the unexpected

### Q785. A trader is asked to explain why the market fell today before deciding what to do. What did Livermore think of waiting for explanations?

**A:** He said if you wait for someone else's reasons, the time to act will have passed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Rules, regulation and outside intervention

### Q786. Regulators change the rules in a market a trader uses. What would Livermore's experience suggest?

**A:** That methods built for the old rules may not work. TIME says the SEC era blocked his comeback, while he himself wrote that narrower markets called for a different kind of trader.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q787. A government official asks a large trader to stop a certain activity during a crisis. What did Livermore do in 1907?

**A:** According to Wikipedia, when J. P. Morgan asked him to stop shorting, he agreed and profited instead from the rebound.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q788. Government price controls are introduced on a commodity a trader holds. What happened to Livermore with coffee?

**A:** Price-fixing wiped out his expected profit just as it appeared. His experience shows that outside intervention can change the rules mid-trade.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q789. A trader's old manipulation-era tactics are now illegal. What did Livermore say about old tactics?

**A:** He considered methods like those of Drew and Gould largely obsolete under modern conditions, though human motives stayed the same.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q790. A trader complains that markets were easier in the past. How did Livermore describe changes in his own lifetime?

**A:** By the early 1920s bucket shops were gone and regulation stronger, but trading was more complex. By 1940 he expected patient semi-investors to replace old-style speculators.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q791. A trader's large positions are now visible and limited by new rules. What adjustment did Livermore suggest for the new era?

**A:** Study a limited number of groups and leaders, trade more selectively and look before leaping.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q792. A trader is cornering a market and the government becomes concerned. What did Livermore do in his post-war cotton corner?

**A:** After meeting President Wilson, he agreed to sell the cotton back at break-even rather than fight political pressure.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q793. A trader's style no longer fits the market. What alternative did Livermore pursue late in his career?

**A:** He opened an advisory business selling a technical system and wrote How to Trade in Stocks, turning his experience into teaching.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q794. A trader worries that new tools have made his old knowledge useless. What did Livermore say about weapons and strategy?

**A:** Weapons change, but strategy remains strategy. Tools change, but the psychology of speculators does not.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q795. A trader believes a profit is safe because the price is high now. What did Livermore learn from the coffee episode?

**A:** A profit is safe only when it is in the bank, because outside events — including government action — can still take it away.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Rebuilding after losses

### Q796. A trader has lost everything. What does Livermore's history suggest about recovery?

**A:** He rebuilt several times: in bucket shops after 1901, through small trading after 1908 and through one carefully chosen trade in 1915. Each comeback started small and selective.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, XIII, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q797. A trader is deep in debt and cannot think clearly. What did Livermore decide in 1914?

**A:** That debt worry was stopping him from trading well, so he went through bankruptcy to clear his mind, even though he disliked it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q798. After a big loss, a trader wants to win it all back quickly. What did Livermore do instead in 1915?

**A:** He waited weeks for the right trade and bought only when Bethlehem Steel was ready, because he had to win on the first play.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q799. A trader wonders whether to go back to a simpler market after failing in a bigger one. What did Livermore do after losing in New York?

**A:** He returned to bucket shops, where he knew he could win, to rebuild his stake before trying New York again.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q800. A trader feels self-pity after a big loss. How did Livermore describe his own attitude?

**A:** He said he did not go around bewailing his fall or fill up with self-pity, though he did not enjoy it. He focused on the problem.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q801. A trader is offered generous terms by someone after a loss. What did the Williamson episode teach Livermore?

**A:** That gratitude can tie a trader's hands. He regretted not repaying Williamson at once and staying free to follow his own judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q802. A trader thinks he has lost his skill after a long losing streak. What happened to Livermore at Williamson & Brown?

**A:** He feared he had lost the knack, but in about three weeks turned $25,000 into a $112,000 profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q803. A trader just recovered from a big loss. How did Livermore protect himself after his 1915–16 recovery?

**A:** He bought annuities and set up trusts so that part of his money was beyond the reach of future trading losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q804. A trader feels he must repay creditors quickly after a recovery. How did Livermore approach it?

**A:** He planned to repay everyone in full at once, so he kept trading as big as possible while the market was favourable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q805. A trader blames the market for his losses. What did Livermore conclude during his lean years?

**A:** That whatever was wrong was wrong with him and not with the market — which made it something he could change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q806. After a loss, a trader wants to change surroundings. What did Livermore do after 1908?

**A:** He left New York, hoping a change of scene would help him recover, and began trading small in Chicago.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q807. A trader asks whether a bankruptcy ends a trading career. What does Livermore's life show?

**A:** He went bankrupt more than once and came back, including about $5 million in two years after 1915. But his later comebacks became harder as conditions changed.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/ · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rebuilding after ruin & comebacks

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Tips, persuasion and outside opinions

### Q808. A trader's broker suggests reversing a position the trader still believes in. What did Livermore's Saratoga experience teach?

**A:** He let his broker talk him out of a Union Pacific long, and the stock rose on a dividend. The lesson was to follow his own reading.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Rigidity, tips & outside influence

### Q809. A charismatic expert convinces a trader to buy against his own analysis. What happened when Livermore did this with Percy Thomas?

**A:** He went long cotton, held it as it fell and even added — losing millions. He called susceptibility to persuasion a dangerous enemy.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q810. A trader gets a tip from a company insider. What did Livermore warn about inside information?

**A:** Beware of all inside information. Insiders may tell you when to buy but rarely when to sell.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q811. A friend's generosity makes a trader feel he must follow the friend's views. What did Livermore say about gratitude?

**A:** That a decent man cannot help feeling it, but must not let it tie up his judgment. Noblesse oblige — but not in the stock market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q812. Everyone in a trader's office is bullish, but his own reading is bearish. What did Livermore do in a similar case?

**A:** He followed his own reading and sold, despite the bullish talk.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q813. A trader listens to many opinions before each trade. What did Livermore say about persuasion even when it fails?

**A:** That it can talk a person into uncertainty and indecision, which may be worse than being convinced.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q814. A trader trades on someone else's tip. Why did Livermore say this makes adaptation impossible?

**A:** If you buy on Smith's tip, you must sell on Smith's tip; if Smith is not there when conditions change, you do not know what to do.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q815. A trader sits in a busy trading room full of chatter. What did Livermore tell Wyckoff about such settings?

**A:** He avoided them, because neighbours share their hopes and fears and cloud independent judgment.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Rigidity, tips & outside influence

### Q816. A trader holds stocks and therefore feels bullish. What did Livermore warn about this?

**A:** That many people are bullish simply because they own stocks. Opinions should come from conditions, not possessions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q817. A trader admires a famous investor and copies his positions. What would Livermore's view suggest?

**A:** That a trader must do his own thinking and keep his own records, since copying leaves him unable to judge when to change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Commodities and different markets

### Q818. A stock trader wants to start trading commodities. What did Livermore say makes commodities different?

**A:** He said commodity prices rest on supply and demand and are less subject to inside cliques, so the trader's job is to get the facts of supply and demand.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Commodities & different markets

### Q819. A trader holds a commodity long position for months without progress. How did Livermore handle a similar coffee position?

**A:** Believing his analysis but not his timing, he sold at a loss and bought more in later contracts — adjusting timing while keeping the view.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Commodities & different markets

### Q820. A trader enters a new market he rarely trades. Why did Livermore watch markets like cocoa?

**A:** Because treating speculation as a business means watching all markets for big opportunities wherever they arise.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Commodities & different markets

### Q821. A trader is long wheat and finds it harder to buy more at higher prices. What did Livermore read from this in 1924?

**A:** That it showed the market was strong, because sellers were scarce.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Commodities & different markets

### Q822. A trader uses a related commodity to test the market before acting in the main one. What did Livermore do with rye in 1925?

**A:** He sold rye in separate lots and watched how each was absorbed, confirming weakness before acting in wheat.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Commodities & different markets

### Q823. A commodity becomes politically sensitive because of high prices. What risk did Livermore's coffee and cotton experiences show?

**A:** That governments may intervene, as with coffee price-fixing and the White House discussion over his cotton corner.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Commodities & different markets

### Q824. A trader tries to corner a commodity. What did Livermore's corn experience teach about being on the other side of a corner?

**A:** That covering a large short in a cornered market requires a plan to create selling, since buying back directly drives up the price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Commodities & different markets

### Q825. A trader moves from stocks to grain and wonders if the same trend rules apply. What do Livermore's grain campaigns suggest?

**A:** That they do: he built wheat positions on a rising scale, watched for abnormal behaviour like rye lagging, and switched sides at the top.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Commodities & different markets

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Applying Livermore's adaptability to modern markets

### Q826. Livermore traded with a ticker tape. Do his adaptability principles apply to electronic markets?

**A:** His principles — follow the trend, change sides when conditions change, cut losses, wait for confirmation — are about behaviour rather than technology. He said weapons change but strategy remains. These are historical lessons, not investment advice.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q827. A modern trader's algorithm worked in a low-volatility period but fails in a high-volatility one. What would Livermore's experience suggest?

**A:** That a method depends on the conditions it was built in. His bucket-shop method failed when execution changed; the trader should check which assumption no longer holds.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q828. A modern trader relies on a fixed historical pattern. What would Livermore's mathematician story warn?

**A:** That patterns can break when something new, like a war, changes conditions. Past regularities need constant checking.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q829. Interest rates change sharply in a modern market. How would Livermore's focus on general conditions apply?

**A:** He studied money, credit and banking conditions each morning. A big change in money conditions is the kind of shift he would expect to alter the market's phase.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979 · Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

### Q830. Modern markets have circuit breakers and trading halts. How would Livermore's experience with changing rules apply?

**A:** He saw rules change many times — bucket-shop bans, a Morgan request, price-fixing, the SEC. The lesson is to account for rules in planning, not assume they stay fixed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q831. A modern trader asks whether "buy the dip" fits Livermore's approach. What would his rules say?

**A:** He did not buy on reactions or because a stock had fallen; he bought when a stock made a new high after a normal reaction. Dip-buying alone conflicts with his rules.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q832. A modern investor holds a large index fund through all conditions. How would Livermore's views apply?

**A:** He criticised investors who let positions ride regardless of conditions, calling them the big gamblers. His view was speculative, not a judgment on all long-term investing; this is a historical perspective, not advice.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q833. A modern trader's favourite sector led the last cycle. What would Livermore say about expecting it to lead again?

**A:** Leaders change like fashions; today's leaders may not lead two years from now.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q834. A modern trader sees a stock rise despite bad news. How would Livermore read that?

**A:** As a sign the market may have already discounted the news or is driven by a stronger force. He said the market's reaction matters more than the news.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q835. A modern trader constantly checks social media for market opinions. What would Livermore's habits suggest?

**A:** He valued silence and seclusion for thinking and avoided others' hopes and fears. Constant opinions make it harder to see real changes.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W · Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Rigidity, tips & outside influence

### Q836. A modern trader uses leverage heavily after a winning streak. What warnings from Livermore's life apply?

**A:** He warned that fast money is unhealthy and success breeds carelessness; Wikipedia notes critics see his life as a caution about leverage.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Adjusting size & capital to circumstances

### Q837. Should a chatbot answer "what should I buy now?" using Livermore's adaptability rules?

**A:** It should explain what Livermore's rules say and note that they are historical methods, not personalised investment advice.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — What would Livermore say to…

### Q838. What would Livermore say to a trader who says, "I'm a bull — I never short"?

**A:** That there is only one side — the right side — and a man should not marry one side of the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q839. What would Livermore say to a trader who says, "The market is wrong"?

**A:** That markets are never wrong, but opinions often are.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q840. What would Livermore say to someone who says, "I'll wait until I understand why it's falling"?

**A:** That the reason usually becomes known when it is too late; act on the behaviour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q841. What would Livermore say to a trader who keeps re-entering the same idea and selling in disgust?

**A:** That this is his million-dollar cotton blunder: impatience and anger made him miss the move. Wait for the market to confirm, and don't let disgust drive decisions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q842. What would Livermore say to a trader who wants to be right on every trade?

**A:** That no guide is 100 per cent right; what matters is the net result over time and cutting losses on the trades that go wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q843. What would Livermore say to a trader who says, "This method always worked before"?

**A:** That the mathematician's method also worked until World War I upset its precedents. Past success does not guarantee the conditions still apply.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q844. What would Livermore say to a trader who feels he must trade today?

**A:** That this is the Wall Street fool's mistake; there are times to trade and times not to.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q845. What would Livermore say to a trader who wants to sell everything because one sector peaked?

**A:** That he lost heavily doing the same in the late 1920s; wait for each group to give its own signal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q846. What would Livermore say to a trader who won't sell a stock until it returns to his purchase price?

**A:** To forget the old price and judge the stock by its current behaviour; take the small loss.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q847. What would Livermore say to a trader who blames manipulators for every decline?

**A:** That bear raids do not cause lasting declines; something is wrong with the stock or its market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q848. What would Livermore say to a trader who refuses to reduce a position he cannot sleep with?

**A:** Sell down to the sleeping point.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q849. What would Livermore say to a trader who wants to turn a losing trade into a long-term investment?

**A:** Never let speculations turn into investments; that is how investors take their biggest losses.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q850. What would Livermore say to a trader who copies a friend's trades out of gratitude?

**A:** Noblesse oblige — but not in the stock market. Gratitude must not decide trades.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q851. What would Livermore say to a trader who is proud of being early?

**A:** That early bulls and early bears are common, and being early cleaned him out more than once.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q852. What would Livermore say to a trader who wants a rigid, never-changing system?

**A:** That he himself had no inflexible system as an operator, and kept discovering new rules after forty years.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q853. What would Livermore say to a trader who keeps checking prices every minute?

**A:** That the man from the mountains succeeded by staying away from minor changes and acting only on real movements.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q854. What would Livermore say to a trader who is furious at a sudden loss?

**A:** That getting angry gets a man nowhere; adjust and move on.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII, XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q855. What would Livermore say to a trader who believes one big player controls the market?

**A:** That by 1940, he said, no one man or group could make or break a market.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Frequently asked questions about Livermore's adaptability

### Q856. Was Livermore always adaptable?

**A:** No. He adapted well in campaigns like 1907, 1916 and 1925 wheat, but failed to adapt in episodes like Percy Thomas's cotton, the Williamson years, the cotton blunder and the late-1920s utilities. His books describe both.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX, XII, XIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders"; Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q857. What is the single most important adaptability rule in Livermore's books?

**A:** Arguably: change your opinion, and change it immediately, whenever the market does not act as it should.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q858. Did Livermore think a trader should have a market opinion at all?

**A:** Yes, but he said opinions are worthless unless the market confirms them, and must be dropped when it does not.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q859. How did Livermore balance patience with adaptability?

**A:** He held through normal reactions while the trend lasted, but acted promptly on danger signals. Patience applied to the trend; adaptability applied to its end.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q860. Is switching sides the same as changing your mind often?

**A:** No. Livermore said limiting losses should not breed indecision. He changed sides when conditions changed, not with every fluctuation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q861. Did Livermore prefer stocks or commodities?

**A:** He traded both. In Reminiscences he said commodities rested more directly on supply and demand, and TIME reported a 1925 rumour that he was turning to grain.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · "Business: Nevermore?," *TIME*, June 1, 1925. https://content.time.com/time/magazine/article/0,9171,751361,00.html  
*Theme:* Commodities & different markets

### Q862. Why do some say Livermore failed to adapt at the end of his career?

**A:** TIME said the SEC era made his old style of comeback impossible, and Wikipedia records his 1934 bankruptcy. His own 1940 book admitted the old big-volume speculator had little chance.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/ · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q863. Did Livermore's adaptability come from instinct or study?

**A:** He described hunches but said they come from observation and experience. Dies and Wyckoff both describe intense daily study.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W · Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* Learning from mistakes & evolving the method

### Q864. How do Livermore's 1923 and 1940 books differ on adaptability?

**A:** Reminiscences tells stories of learning to adapt; How to Trade in Stocks turns those lessons into rules, such as trend words, danger signals and changing opinions immediately.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point"; Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q865. Is Reminiscences of a Stock Operator Livermore's own words?

**A:** No. It is Edwin Lefèvre's roman à clef about a narrator called Larry Livingston, widely accepted as based on Livermore. How to Trade in Stocks is his own book.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Preface by Edward Jerome Dies. https://openlibrary.org/works/OL5750694W · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Learning from mistakes & evolving the method

### Q866. Do the sources always agree on Livermore's adaptations?

**A:** No. They differ on the 1906 short's trigger, how long he waited for Bethlehem Steel, the 1929 outcome and the number of bankruptcies. The dataset records the conflicts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI, XIV. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Learning from mistakes & evolving the method

### Q867. Did Livermore think adaptability guarantees profits?

**A:** No. He said speculation cannot be made 100 per cent safe and the unexpected always threatens plans.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII, XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Lessons from Livermore's own adaptations

### Q868. What adaptability lesson does Livermore's move from bucket shops to New York teach?

**A:** A method built for one setting can fail completely in another. He had to change from betting on ticks to anticipating larger moves.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q869. What adaptability lesson does the 1906 earthquake short teach?

**A:** When a new event changes basic conditions, a trader may act before prices adjust — and add if the market has not yet understood.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q870. What adaptability lesson does the Saratoga Union Pacific loss teach?

**A:** Changing position because of someone else's suspicion, rather than the market's behaviour, is not adaptation.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q871. What adaptability lesson does the 1907 panic teach?

**A:** Even after a huge success on one side, a trader should change sides when conditions reach an extreme.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Switching sides: bull, bear & the right side

### Q872. What adaptability lesson does the 1908 cotton loss teach?

**A:** Holding and adding to a losing position under persuasion is the opposite of adapting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Admitting error & changing opinions

### Q873. What adaptability lesson does the 1911–1914 period teach?

**A:** Some markets simply do not suit a method; trying to force it in a directionless market only deepens losses.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q874. What adaptability lesson does the 1915 Bethlehem Steel trade teach?

**A:** With little capital, a trader must be extremely selective and wait for clear confirmation before acting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Adjusting size & capital to circumstances

### Q875. What adaptability lesson does the 1916 market top teach?

**A:** Turns happen group by group. Watch leaders that stop coming back, short them, and wait before turning fully bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q876. What adaptability lesson does the coffee episode teach?

**A:** Outside intervention can change the rules mid-trade; a profit is safe only when banked.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q877. What adaptability lesson does the 1925 wheat campaign teach?

**A:** Watch for broken relationships, like rye lagging wheat, and be ready to switch from buyer to seller at the top.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q878. What adaptability lesson does the late-1920s utilities loss teach?

**A:** Do not assume one group's turn applies to all groups; each must give its own signal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q879. What adaptability lesson does Livermore's cotton blunder teach?

**A:** Impatience and disgust are not adaptation. Wait for the market's timing instead of repeatedly entering and quitting.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q880. What adaptability lesson does the Anaconda 300 trade teach?

**A:** A signal that worked before may not work again; watch the follow-through each time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q881. What adaptability lesson does Livermore's 1934 bankruptcy and the SEC era teach?

**A:** Changes in market structure and rules can make an old style of trading unworkable; a trader must recognise when the environment itself has changed.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Conditions and context

### Q882. Money is becoming scarce and companies are struggling to sell new bonds. How would Livermore read this?

**A:** As a sign of financial strain. In 1906 he took heavy advertising of new railroad securities as evidence of money scarcity and strengthened his bearish view.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q883. Economic news is still good, but the market has fallen for months. How would Livermore interpret this?

**A:** He said the market moves six to nine months ahead of conditions, so it may be anticipating a slowdown the news has not yet shown.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q884. The public is extremely optimistic and everyone is buying. What would Livermore's view of booms suggest?

**A:** That the top is never in sight when hope clouds the view. A trader should watch closely for signs the boom is ending rather than join the crowd.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III, XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q885. A war breaks out. Did Livermore think events like war automatically decide market direction?

**A:** No. He said even a world war cannot stop a bull market when conditions are bullish, or a bear market when they are bearish. Conditions decide.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q886. A trader studies only individual stocks and ignores the economy. What step did Livermore call a promotion in his education?

**A:** Starting to think about basic conditions instead of individual stocks.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q887. Interest rates and credit tighten while stock prices are still high. How would Livermore's approach weigh this?

**A:** He treated money and credit as part of general conditions. Tightening credit is the kind of change that can end a bull market before prices break.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII, XIV. https://www.gutenberg.org/ebooks/60979 · Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

### Q888. A trader thinks the market is too high to buy. What did Livermore say about price levels?

**A:** Stocks are never too high to buy or too low to sell; the direction of least resistance matters, not the price itself.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q889. A trader asks how to tell when a bull market is ending. What did Livermore watch for?

**A:** Leading stocks reacting and failing to come back, and a reversal in general conditions. Bull markets often end long before prices generally break.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q890. A trader is unsure whether a fall is a normal reaction or the start of a bear market. What would Livermore's rules suggest?

**A:** Watch whether the reaction is normal or abnormal for that stock, and whether leaders recover. Abnormal moves and failed recoveries point to a real change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q891. Bankers who were generous with loans suddenly call them in. What did Livermore observe about such a change?

**A:** At the end of the war boom, friends were suddenly asked to repay loans — a sign that credit conditions had turned.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q892. A trader uses only today's headlines to judge conditions. What did Livermore tell Wyckoff about real news?

**A:** That the real news is not in the headlines; a trader must look deeper.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

### Q893. A trader studies conditions only when he feels like it. What routine did Wyckoff describe for Livermore?

**A:** Daily early-morning study of banking, trade, money and credit conditions, with a fresh mind.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Putting the rules together

### Q894. How would Livermore combine trend, conditions and timing before switching from long to short?

**A:** Watch general conditions, see whether leaders stop recovering, begin with a small short, and add only as the new trend confirms — while avoiding being more royalist than the king.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q895. How would Livermore combine test positions and danger signals in a new trade?

**A:** Start with part of the position, add only if it shows a profit, and leave at once if an abnormal move appears.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q896. How would Livermore combine group analysis with a single-stock signal?

**A:** Check the stock's group leader and a related stock. Act strongly only if the group confirms the stock's signal.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q897. How would Livermore combine patience and fast action?

**A:** Wait patiently for the right moment and hold through normal reactions, but act immediately when the market shows you are wrong or the trend has changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q898. How would Livermore combine capital protection with adaptability?

**A:** Keep losses small and set aside profits so that when conditions change, there is still enough capital to act on the next opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q899. How would Livermore combine records with judgment?

**A:** Records show objectively what the market did; judgment interprets general conditions. When records and conditions agree, act; when the market disagrees with your opinion, change the opinion.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q900. How would Livermore combine standing aside with readiness?

**A:** Do nothing in unsuitable markets while keeping records and watching conditions, so you can act quickly when a real move begins — as the man from the mountains did.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q901. How would Livermore combine news with the line of least resistance?

**A:** Expect news to support the trend if you are with it; if news and price diverge, trust the price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q902. How would Livermore combine independence with learning from others?

**A:** Learn from people like Partridge and Keene, but make trading decisions on his own reading — not on tips, persuasion or gratitude.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, XII, XX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q903. How would Livermore combine size and liquidity when exiting a large position?

**A:** Sell into demand when it appears — such as a buying rush or a panic for shorts — rather than when convenient.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — More applied scenarios

### Q904. A stock crosses an important level, but there is no follow-through. What would Livermore do?

**A:** Treat it as a danger signal. When Anaconda failed to follow through above 300, he sold his whole position.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q905. A stock has worked as expected at two previous key levels. Should a trader assume it will work at the third?

**A:** No. Anaconda worked at 100 and 200 but failed at 300. Each test must be judged on its own behaviour.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q906. A trader sold short a stock that is now making new highs. What do Livermore's rules say?

**A:** That the market is showing he is wrong. His rule is to be right by ceasing to be wrong — cover rather than hope — and then judge afresh whether the stock now belongs on the long side.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX, X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q907. A trader is long and a sudden piece of good news gives him a big profit overnight. What would Livermore do?

**A:** Use the opportunity — turning paper profit into money when a kindly fate offers it, especially if the move is unusually large.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q908. A trader's stock lags its group in a bull market for several weeks. What would Livermore suggest?

**A:** Sell or avoid it; a stock that will not follow its group leader is telling you something is wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q909. A trader's short is working, but the market becomes calm and steady. Should he add more?

**A:** Livermore's 1916 caution suggests adding only as the bear trend is confirmed; he built a modest line because the market was not yet definitely bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q910. A trader has been out of the market for months and feels rusty. What did Livermore find when returning in 1908?

**A:** He feared he had lost his skill, but quickly found he had not. Starting small helped him test his judgment again.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q911. A trader sees a stock making a new high after a normal pullback. What did Livermore's 1940 method say?

**A:** That is the time to buy in an upward trend — on a new high after a normal reaction, not on the reaction.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q912. A trader sees a stock fail to rise to its previous high and then fall below a key level. What does Livermore's rule suggest?

**A:** That the upward trend may be over and the trader should change his view.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q913. A trader has a winning position but feels impatient for more action. What did Livermore say about sitting tight?

**A:** That his big money came from sitting tight. He said men who can be right and sit tight are uncommon.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q914. A trader receives a tip from a relative. Does the source change Livermore's view?

**A:** No. He gave examples of tips from family that still lost money. The source does not make a tip reliable.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q915. A trader's stock is falling but he believes insiders are buying. What did Livermore say about insiders' behaviour in declines?

**A:** That insiders buy quietly before good news but say nothing when business worsens. Do not rely on assumptions about insider buying.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q916. A trader closes a trade at a small loss and the stock then rises. Was the exit a mistake under Livermore's approach?

**A:** Not necessarily. He said to close when the stock does not act right and re-enter later if it confirms. Small losses are part of staying flexible.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q917. A trader wants to short a stock simply because it has risen a lot. What did Livermore warn?

**A:** Never sell a stock just because it seems too high; many lost their capital doing this.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q918. A trader has two positions: one rising, one falling. He wants to reduce risk. What would Livermore do?

**A:** Sell the loser and keep the winner.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q919. A trader in a strong bull market fears a correction and sells everything. What did Livermore learn from this in Chapter V?

**A:** He did the same and watched his stock rise ten more points while he waited for a reaction that never came.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q920. A trader wants to buy a stock that has dropped from 100 to 40 because it seems like a bargain. What did Livermore say?

**A:** Never buy just because a stock has fallen a lot; there is probably a good reason, and it may still be expensive.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q921. A trader is long several stocks in different industries. One industry signals a top. What would Livermore do?

**A:** Act on that industry's stocks but keep the others until they give their own signals.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q922. A trader is short and the market crashes on unexpected news. Should he hold for even more?

**A:** Livermore said to use such moments: he covered at once when unexpected news broke the market in his favour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q923. A trader just went bankrupt. What did Livermore believe about getting another chance?

**A:** He said he always knew he would get another chance and would not make the same mistake twice.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q924. A trader is long, and the market shows unusual, violent swings he has never seen before. What would Livermore advise?

**A:** Be very fearful of abnormal movements; they may signal a change in conditions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q925. A trader notices a stock reacting more on bad news than it used to. What might Livermore conclude?

**A:** That the stock's behaviour has changed and conditions behind it may have shifted. A change in how a stock responds is itself information.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q926. A trader wonders whether to trade a market he knows little about because it is moving. What did Livermore's outside-venture losses suggest?

**A:** That moving into an unfamiliar area can be costly; he lost millions outside his own field.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Venue, execution & market structure

### Q927. A trader feels a position is "too big to fail" because he has so much money in it. What would Livermore say?

**A:** That money committed is no reason to stay. The market does not care about a trader's stake.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q928. A trader's long position shows a big paper profit, then begins to stall at the highs with heavy trading. What did Livermore describe in Chapter XVII?

**A:** He sold out at the top when the market showed great power to absorb selling at the end of a move, recognising the end through experience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q929. A trader keeps adjusting his stop farther away so it is not hit. How would Livermore's rules view this?

**A:** As refusing to accept being wrong. He moved stops up with a rising trend, not away from a losing position.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q930. A trader sees a stock fall on a weak bank statement every Saturday. What did Livermore do with a similar pattern?

**A:** At the Hoboken shop he shorted before a weak bank statement and covered before the usual rally, adapting to a predictable pattern.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q931. A trader is unsure whether he is trading or gambling. What distinction did Livermore draw?

**A:** Speculating means acting when conditions and evidence say you should win; gambling means hoping to win when they do not.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV, V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q932. A trader is trading small after losses and finds it hard to stay interested. What did Livermore accept after 1908?

**A:** That rebuilding with small trades would take longer, and that conservative trading was necessary.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q933. A trader's position is right but he exited early from fear. What did Livermore say about fear in a winning trade?

**A:** That fear makes traders take profits too soon. He asked himself why he had feared losing something he never really had.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q934. A trader is long and the market drifts sideways for weeks. Is the trend over?

**A:** Not necessarily. Livermore said a tape that said UP did not lie just because it now says NOT YET. A pause is not proof of reversal.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q935. A trader is about to trade with borrowed money he cannot afford to lose. What was Livermore's closing rule in "Money in the Hand"?

**A:** Never make a trade unless you can do so with financial safety.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q936. A trader has been right for months and feels he cannot be wrong. What did Livermore warn about?

**A:** The swelled head — an expensive disease that has brought down many brilliant traders.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q937. A trader's opinion changes every day with the news. Is that adaptability in Livermore's sense?

**A:** No. He said limiting losses should not breed indecision. Adaptability follows real changes in conditions, not every headline.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III, X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q938. A stock reaches a key price level while the trader is away. Should he rush to buy when he returns?

**A:** Livermore would check the follow-through first. If the stock lacks vitality after crossing, it is easy to stay out or get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q939. A trader is long a stock that hits new highs but on weak buying. How might Livermore read this?

**A:** He judged the character of an advance, not just its direction. A rise without strong buying may not have the force to continue.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVIII, XXIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q940. A trader sees the leaders of a bull market fall sharply in one day, then recover. Should he still be concerned?

**A:** Livermore's 1916 warning sign was leaders reacting and failing to come back. If they recover fully, the warning is weaker; if they fail, it is stronger.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q941. A trader finds a method that suits his temperament. Should he still adjust it over time?

**A:** Yes. Livermore kept improving his records over decades and said he was still discovering rules after forty years.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — How adaptability differs from other labels

### Q942. How is "Adaptability" different from "Timing" in this course dataset?

**A:** Timing asks when to enter, add or exit. Adaptability asks how Livermore changed his stance, method or activity when conditions changed — such as switching sides or revising a failed method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q943. How is "Adaptability" different from "Risk Management"?

**A:** Risk management covers protecting capital — cutting losses and sizing positions. Adaptability covers changing views, sides and methods. They overlap when a trader cuts a loss because conditions changed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q944. How is "Adaptability" different from "Psychology"?

**A:** Psychology covers emotions like hope, fear and pride. Adaptability covers the actions taken when conditions change; psychology often explains why adapting is hard.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q945. How is "Adaptability" different from "Strategy Development"?

**A:** Strategy development describes how Livermore's overall method formed. Adaptability focuses on how he adjusted that method and his positions when markets changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q946. Which questions in this dataset overlap with other labels?

**A:** Questions about cutting losses, waiting and emotions can also fit Risk Management, Timing or Psychology. They are labelled Adaptability here when the main point is changing in response to new conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q947. What is the core idea that ties all Adaptability questions together?

**A:** That a trader's stance, method and activity should follow market conditions, not habit, opinion, loyalty or past success.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Student questions about Livermore's adaptability

### Q948. What are three examples of Livermore changing sides?

**A:** 1907, when he covered shorts and bought at the panic climax; 1916, when he moved from long to short as leaders stalled; and 1925, when he turned from buying wheat to shorting it at the top.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX, XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Switching sides: bull, bear & the right side

### Q949. What are three examples of Livermore failing to adapt?

**A:** Holding and adding to losing cotton under Percy Thomas in 1908; letting Williamson override his judgment; and losing in utilities by assuming all groups had topped in the late 1920s.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII, XIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q950. What are three examples of Livermore adapting to a changed venue?

**A:** Using aliases when bucket shops banned him; returning to bucket shops after losing in New York; and using many brokers to hide large positions in 1929.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I, II. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q951. What are three examples of outside forces changing the rules for Livermore?

**A:** J. P. Morgan's request to stop shorting in 1907, government coffee price-fixing during World War I, and the SEC's new rules from 1934.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q952. What are three examples of Livermore standing aside?

**A:** Staying away from his broker before buying Bethlehem Steel in 1915; going fishing after the 1907 campaign; and going on vacation after his 1927 Mexican Petroleum campaign.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX, XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q953. What are three of Livermore's rules that make changing sides easier?

**A:** Don't marry one side of the market; use Upward Trend and Downward Trend instead of bullish and bearish; and change your opinion immediately when the market does not act right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point"; Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q954. Which Livermore quote best sums up adaptability, according to his 1940 book?

**A:** His instruction to change your opinion — and change it immediately — whenever the market does not act as it should (paraphrased).

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q955. Which Livermore quote best sums up adaptability in Reminiscences?

**A:** That a man does not have to marry one side of the market till death do them part (paraphrased from Chapter XIV).

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q956. Why did Livermore succeed in some regime changes and fail in others?

**A:** He succeeded when he followed conditions and the tape with patience, and failed when he let opinions, people, emotions or old habits override them.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX, XII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q957. Why is Livermore's life both an example and a warning about adaptability?

**A:** He adapted brilliantly at times but also repeated mistakes and, by his final years, faced a market environment his style no longer fitted. Wikipedia notes he is seen both as a great trader and a cautionary tale.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Learning from mistakes & evolving the method

### Q958. What did Livermore mean by having "a prejudice against being wrong"?

**A:** That the only bias he allowed himself was wanting to be right, which meant being willing to change sides whenever he found he was wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q959. Why did Livermore not trust fixed price targets?

**A:** Because nobody can tell how far a stock will rise or fall. He judged by behaviour and changed position when behaviour changed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q960. How did Livermore know when his method needed to change?

**A:** When it kept losing in a new setting, when it made money only part of the time, or when the market behaved in ways his records had not seen before.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, III. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q961. What does Livermore's use of coloured ink tell us about adaptability?

**A:** That he designed his records so trend changes would stand out visually, making it harder to ignore a change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q962. Did Livermore think a trader should never hold a losing position?

**A:** He said to cut losses quickly, and never to add to a loser. A small loss is the price of finding out you were wrong.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q963. How did Livermore treat his own previous successes when conditions changed?

**A:** As irrelevant to the new decision. He said a side that had been generous to him was no reason to stay on it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q964. What was the key change in Livermore's thinking in 1906?

**A:** He began studying basic conditions instead of individual stocks, and gained confidence in his own judgment.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q965. Why might a trader who never changes his mind still make money for a while?

**A:** Because a trend can last a long time. Livermore's mathematician won for years before conditions changed — then lost heavily.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Short-answer applications

### Q966. In one sentence, what should a trader do when the market proves him wrong, according to Livermore?

**A:** Get out at once — be right by ceasing to be wrong.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q967. In one sentence, how should a trader treat a normal reaction in a strong trend?

**A:** Don't fear it; hold, unless the reaction is abnormal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q968. In one sentence, what should a trader do in a market with no direction?

**A:** Trade little or not at all until a clear trend appears.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q969. In one sentence, how should a trader react when an old leader stops leading?

**A:** Stop treating it as a leader and look for the new ones.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q970. In one sentence, what should a trader do after a big loss?

**A:** Clear out, study the record, and come back small and selective.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Rebuilding after ruin & comebacks

### Q971. In one sentence, how should a trader treat a tip that contradicts the market?

**A:** Ignore the tip and follow the market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III, XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q972. In one sentence, how should a trader respond to new regulations?

**A:** Recognise that methods built for the old rules may no longer work, and adjust.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q973. In one sentence, what should a trader do with half of a big profit?

**A:** Withdraw it and set it aside.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q974. In one sentence, how should a trader treat an unexpected event in his favour?

**A:** Take the opportunity to turn paper profit into money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q975. In one sentence, what should a trader do when a stock fails to follow through at a key level?

**A:** Treat it as a danger signal and get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q976. In one sentence, what is the right side of the market?

**A:** Whatever side the market is actually taking.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q977. In one sentence, should a trader buy a stock because it looks cheap?

**A:** No — a low price alone is not a reason to buy.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Regime-change scenarios

### Q978. A market that rewarded buying every dip for years starts punishing it. What would Livermore's approach say?

**A:** That conditions have changed and the old tactic no longer fits. He warned against buying on declines in any case and urged following the current trend.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q979. A trader's short-term strategy stops working as markets become calmer and slower. What did Livermore say about the 1940 market?

**A:** That fewer artificial moves favoured patient traders who wait for the right time, rather than constant in-and-out trading.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders"; Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q980. Volatility suddenly rises and normal daily ranges double. How would Livermore's danger-signal rule apply?

**A:** A move is abnormal relative to a stock's own past behaviour. When behaviour changes this much, the trader should reassess whether old norms still apply.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q981. A trader notices that the stocks leading the market are now in a completely different industry. What would Livermore advise?

**A:** Shift attention to the new leaders; old leaders drop out like old fashions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q982. A bull market seems to continue, but fewer and fewer stocks are rising. How would Livermore read narrowing leadership?

**A:** As consistent with his view that a bull market can end before prices break generally, as leaders stop coming back one by one.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rotating leaders & industry groups

### Q983. Credit is suddenly hard to get across the economy. How would this fit Livermore's idea of general conditions?

**A:** Money scarcity was one of the conditions he watched; he took signs of strain in 1906 as reasons to turn bearish.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q984. A trader has relied on low transaction costs, which suddenly rise. What did Livermore experience in a similar case?

**A:** Bucket shops raised his costs with premiums, wider spreads and margins, shrinking his edge until he had to change venues.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q985. A trader's market becomes heavily regulated and large positions are now reported. How might Livermore have adjusted?

**A:** His 1940 advice was to trade fewer, more selective positions and look before leaping, since large positions could no longer be handled the old way.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q986. A trader sees a market panic and must decide quickly. What did Livermore learn from May 9, 1901 about acting in panics?

**A:** That decisions based on lagging information can be costly. He reversed impulsively and paid far more than expected.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q987. A long uptrend ends and the market goes sideways for years. What does Livermore's 1911–14 experience suggest?

**A:** That a trend trader may face long lean periods. He fell into debt trying to trade such a market and later concluded he should not force trades.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q988. A war begins and some industries boom while others slump. How would Livermore approach this?

**A:** TIME says he bulled and beared his way through the war markets. He would follow which groups conditions favoured and change as they changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Rotating leaders & industry groups

### Q989. A trader is long a commodity, and the government starts investigating high prices. What did Livermore's coffee experience suggest?

**A:** That price-fixing or intervention could follow and remove the profit. Political risk becomes part of the conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Adapting after success

### Q990. A trader just had his best year. What did Livermore warn about following a period of success?

**A:** The temptation to become careless or overly ambitious.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q991. A trader is now famous for one big call. Does that mean he will be right next time?

**A:** No. Livermore said success can bring a swelled head, and that being right before is no guarantee in new conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q992. After a huge profit, a trader wants to buy a large house and yacht. What did Livermore later recommend instead?

**A:** Setting aside profits as a reserve; he regretted not following his half-profit rule throughout his career.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Adjusting size & capital to circumstances

### Q993. A trader keeps making money and stops reviewing his trades. What would Livermore's habits suggest?

**A:** To keep studying. He said he studied winning plays too and found he was not making as much as his rightness deserved.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q994. After a winning campaign, a trader feels he must trade again right away. What did Livermore do after 1907 and 1927?

**A:** He stepped away — fishing after 1907 and a vacation after 1927 — before the next campaign.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q995. A trader's wins came in a bull market, and he believes he is a genius. What does Livermore's view of booms suggest?

**A:** That a boom makes many people look smart; the test is whether he adapts when the bull market ends.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Livermore's adaptability in one-line principles

### Q996. Principle: "Don't marry a side." What does it mean in practice?

**A:** Be ready to switch from long to short or short to long when conditions change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q997. Principle: "The market is never wrong." What does it mean in practice?

**A:** When your opinion and the market disagree, change your opinion.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q998. Principle: "Follow the leaders." What does it mean in practice?

**A:** Focus on today's leading stocks, and expect them to change over time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q999. Principle: "Study conditions." What does it mean in practice?

**A:** Look beyond the tape to money, credit, trade and earnings to judge the market's phase.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IX. https://www.gutenberg.org/ebooks/60979 · Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

### Q1000. Principle: "Don't trade out of season." What does it mean in practice?

**A:** Trade only when conditions suit your method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q1001. Principle: "Size to the situation." What does it mean in practice?

**A:** Start small, add as the market confirms, and reduce when you cannot sleep with a position.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII, X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q1002. Principle: "Weapons change, strategy remains." What does it mean in practice?

**A:** Update tools and tactics as rules and markets change, while keeping principles based on human behaviour.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q1003. Principle: "Keep your own records." What does it mean in practice?

**A:** Objective records let you see changes in trend clearly and improve your method over time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q1004. Principle: "Play a lone hand." What does it mean in practice?

**A:** Make your own decisions so others' views do not stop you from changing course.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I, XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q1005. Principle: "Expect the unexpected but bet on probabilities." What does it mean in practice?

**A:** Base positions on likely outcomes, keep a margin of safety, and act fast when surprises happen.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV, XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

## Part 5 · Applied Adaptability Scenarios (rules applied to situations) — Final review scenarios

### Q1006. A trader asks Livermore's chatbot: "How do I know when to stop being bullish?" What would a source-based answer say?

**A:** Livermore watched for leaders that stop coming back, abnormal reactions, failed follow-through at key levels and changes in general conditions — then shifted gradually.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?"; Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q1007. A trader asks: "Is it weak to change my mind?" What would Livermore's books say?

**A:** No. He said markets are never wrong and opinions often are, and praised Keene for turning around in a twinkling.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XX. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1008. A trader asks: "What if my strategy worked last year but not this year?" What would Livermore's experience suggest?

**A:** Find which conditions the strategy needed and whether they changed, as his bucket-shop method failed when execution changed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q1009. A trader asks: "Should I always be in the market?" What would Livermore say?

**A:** No. There are times to speculate and times not to; a few good commitments a year may be enough.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q1010. A trader asks: "Who should I listen to?" What would Livermore say?

**A:** The market and your own records — not tips, insiders or persuasive personalities.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q1011. A trader asks: "How big should my position be in a new trend?" What would Livermore say?

**A:** Start small and add only as the trend confirms; don't commit heavily before the old trend stops back-firing.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII, VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q1012. A trader asks: "What if regulators change the rules?" What does Livermore's history show?

**A:** That rule changes can make an old style unworkable, as TIME said the SEC did for his comebacks.

*Source:* "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/ · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* New rules, regulation & outside forces

### Q1013. A trader asks: "How do I recover after losing everything?" What does Livermore's history show?

**A:** Clear the mind, start small, be very selective, and protect future profits — as in his 1915 comeback.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rebuilding after ruin & comebacks

### Q1014. A trader asks: "Why should I care about other sectors?" What did Livermore's leadership rules say?

**A:** Because leadership rotates, and signals in one group may not apply to another.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q1015. A trader asks: "What should I do when something unexpected happens?" What did Livermore say?

**A:** Bet on probabilities, keep a margin of safety, and act quickly — using favourable surprises and getting out of unfavourable ones.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV, XV, XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q1016. A trader asks: "Can I trade commodities the same way as stocks?" What do Livermore's campaigns suggest?

**A:** Largely yes — he used the same trend and confirmation ideas in wheat, cotton and coffee — but commodities also depend on supply, demand and government action.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X, XV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Commodities & different markets

### Q1017. A trader asks: "Did Livermore always follow his own rules?" What do his books admit?

**A:** No. He described breaking his rules in the cotton blunder, the Percy Thomas episode and a pre-opening order, and called himself human.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder"; Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q1018. A trader asks: "What is the biggest adaptability mistake?" Which candidates do Livermore's books suggest?

**A:** Holding a losing position out of hope, letting others override your judgment, and assuming one signal applies to the whole market.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X, XII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1019. A trader asks: "Why is adaptability hard?" What did Livermore say?

**A:** Because hope, fear, pride and the urge for action are human, and the trader must work against his own nature.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1020. A trader asks: "What is one daily habit Livermore used to stay adaptable?" What did Wyckoff report?

**A:** Studying world conditions early each morning with a rested mind.

*Source:* Richard D. Wyckoff, *Jesse Livermore's Methods of Trading in Stocks* (interview-based articles, *The Magazine of Wall Street*, 1920s; paraphrased). https://www.goodreads.com/book/show/15895233  
*Theme:* General conditions & regime change

### Q1021. A trader asks: "Did Livermore prefer to be early or late to a new trend?" What do his books suggest?

**A:** Neither extreme. Being early cleaned him out, but waiting for the exact top or bottom was costly; he acted once the turn was evident and added as it confirmed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, VIII, XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q1022. A trader asks: "How did Livermore stay objective?" What did he describe?

**A:** By keeping records of actual prices — "not my prices" — and following them without exceptions.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q1023. A trader asks: "Should I keep my winners or my losers?" What was Livermore's rule?

**A:** Keep what shows a profit and sell what shows a loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q1024. A trader asks: "How do I tell a pause from a reversal?" What did Livermore say?

**A:** A tape that said UP does not lie just because it now says NOT YET; watch for abnormal moves and failed follow-through to confirm a reversal.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?"; Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1025. A trader asks: "Is Livermore's advice investment advice for me?" How should the chatbot answer?

**A:** No. The dataset describes Livermore's historical methods and views; they are not personalised investment advice.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q1026. A trader asks: "What did Livermore think about the future of speculation?" What did he write in 1940?

**A:** That the old-style speculator was giving way to the patient semi-investor who acts only at the right time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q1027. A trader asks: "Did the market change more than Livermore did by the end?" What do the sources suggest?

**A:** TIME argues the SEC-era market no longer fit his style, while his own 1940 book shows him adapting his advice to narrower markets. Both views are part of the record.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q1028. A trader asks: "What does adaptability mean in one sentence, Livermore-style?" What is a fair summary?

**A:** Let conditions and the market's behaviour — not habit, opinion, loyalty or past success — decide your side, size and method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

## Part 6 · Adaptability Concepts & Glossary

### Q1029. Glossary: what is "adaptability" in the context of Livermore's trading?

**A:** Changing one's position, method, size or level of activity when market conditions change, while keeping core principles such as cutting losses and following the trend.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q1030. Glossary: what does "the right side" of the market mean?

**A:** Whichever side — long or short — the market is actually favouring. Livermore said there is only one side, the right side.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q1031. Glossary: what does "marrying one side of the market" mean?

**A:** Staying bullish or bearish out of habit or loyalty after conditions have changed. Livermore said a trader should not do it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q1032. Glossary: what is the "line of least resistance"?

**A:** The direction in which prices move most easily. When it changes, a trader's position should change with it.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q1033. Glossary: what are "general conditions"?

**A:** The broad economic and financial background — money, credit, trade and earnings — that Livermore studied to judge whether the market was in a bull or bear phase.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII, IX. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q1034. Glossary: what is a "bull market" in Livermore's usage?

**A:** A market whose general conditions and price behaviour favour a sustained rise. He advised being bullish in one, not as a permanent belief.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V, VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q1035. Glossary: what is a "bear market" in Livermore's usage?

**A:** A market whose conditions and price behaviour favour a sustained decline. He advised being bearish in one, then changing when it ends.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q1036. Glossary: what are "Upward Trend" and "Downward Trend"?

**A:** Livermore's 1940 replacements for bullish and bearish. They describe what prices are doing now, making it easier to accept a reversal.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Switching sides: bull, bear & the right side

### Q1037. Glossary: what is "inelasticity" in Livermore's usage?

**A:** Rigidity in method — over-specialisation that stops a trader from adjusting when conditions change. He called it highly expensive.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q1038. Glossary: what is a "danger signal"?

**A:** Abnormal price behaviour, such as an unusually large drop, that warns a trend may be ending and calls for stepping aside.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1039. Glossary: what is a "normal reaction"?

**A:** An ordinary pullback within a trend. Livermore said not to fear it — it does not mean conditions have changed.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1040. Glossary: what is an "abnormal movement"?

**A:** Price action a stock has not shown before during its trend. Livermore said to be very fearful of it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1041. Glossary: what does "acting right" mean?

**A:** A stock behaving as its trend and past behaviour suggest it should. When it stops acting right, the trader should reassess.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1042. Glossary: what does "the time was not ripe" mean?

**A:** That a correct idea was acted on too soon. Livermore closed out and waited to re-enter when the market confirmed it.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1043. Glossary: what is a "Pivotal Point"?

**A:** A key price level at which Livermore watched to see whether a move would follow through. Lack of follow-through was a reason to get out.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1044. Glossary: what is "follow-through"?

**A:** Continued movement after a stock crosses a key level. Livermore treated missing follow-through as a sign that conditions had not changed as expected.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1045. Glossary: what is a "test position" or "probe"?

**A:** A partial first purchase used to see whether the market confirms an idea before committing fully.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII, X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q1046. Glossary: what is "buying on a rising scale"?

**A:** Adding to a position only at higher prices as the trend confirms the idea — the opposite of averaging down.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q1047. Glossary: what is "averaging down"?

**A:** Buying more of a losing position at lower prices. Livermore called it one of the greatest blunders because it adds to a position the market is rejecting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1048. Glossary: what is "trading out of season"?

**A:** Trading when conditions do not suit one's method. Livermore blamed it for his first $10,000 loss.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. IV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q1049. Glossary: who is the "Wall Street fool"?

**A:** The trader who thinks he must trade all the time, regardless of conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q1050. Glossary: what is a "dull" or "flat" market in Livermore's account?

**A:** A market without direction, like 1911–1914, in which his trend-following method had nothing to work with.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII, XIV. https://www.gutenberg.org/ebooks/60979 · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Standing aside in unsuitable markets

### Q1051. Glossary: what does "standing aside" mean?

**A:** Holding no position, or very little, when conditions are unclear or unsuitable, and waiting for the next clear opportunity.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Standing aside in unsuitable markets

### Q1052. Glossary: what is a "bucket shop"?

**A:** A business that took bets on stock price movements without executing real trades. Livermore's early method was built for this setting.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q1053. Glossary: what is "execution" and why did it matter to Livermore?

**A:** The actual price at which an order is filled. In real brokerages, execution could differ from the tape, which broke his bucket-shop method.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II, III. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q1054. Glossary: what is "tape lag"?

**A:** Delay between actual trades and printed quotations. On May 9, 1901, the tape lagged so badly that Livermore lost despite being right.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Venue, execution & market structure

### Q1055. Glossary: what is "liquidity" in Livermore's context?

**A:** The market's ability to absorb buying or selling without large price changes. A big operator had to sell when there was demand to absorb his stock.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VII, XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q1056. Glossary: what does "capacity to absorb" mean?

**A:** How much selling (or buying) a market can take before prices give way — a key consideration for large positions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Venue, execution & market structure

### Q1057. Glossary: what is a "corner"?

**A:** Buying up so much of a stock or commodity that short sellers cannot buy it back without paying the cornerer's price.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XI. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* Commodities & different markets

### Q1058. Glossary: what is a "short squeeze"?

**A:** A rapid rise forcing short sellers to buy back, as in the Piggly Wiggly episode reported by Wikipedia and TIME.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* Venue, execution & market structure

### Q1059. Glossary: what are "market leaders"?

**A:** The stocks or groups leading a move. Livermore said they change over time and must be identified afresh.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q1060. Glossary: what is "rotation" among leaders?

**A:** Leadership moving from one group to another. In 1916 Livermore bought new leaders while shorting old ones that had stalled.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q1061. Glossary: what is a "sister stock" or related stock?

**A:** A stock in the same group as another, which usually moves with it. A sister stock that lags is a warning sign.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q1062. Glossary: what does "more royalist than the king" mean in Livermore's usage?

**A:** Being more bearish or bullish than the market justifies — committing fully to a new trend before it is confirmed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q1063. Glossary: what is "the engine back-firing"?

**A:** The old trend reasserting itself just after a trader has committed to the new one. Livermore warned against selling heavily too early.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q1064. Glossary: what is a "kindly fate"?

**A:** An unexpected event that helps a position. Livermore said a trader should use it at once to turn paper profits into money.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q1065. Glossary: what is "the unexpectable"?

**A:** Livermore's word for events no one could foresee, which he ranked high among speculative hazards.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q1066. Glossary: what is a "hunch" in Livermore's account?

**A:** An unexplained urge to act, which he and his friends linked to the subconscious working on observed facts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. VI, XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* News, surprises & the unexpected

### Q1067. Glossary: what is the "subconscious tip-off"?

**A:** Livermore's 1940 term for sensing he was wrong before the market showed it, based on long experience.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q1068. Glossary: what is the "time element"?

**A:** How long price movements take to develop. Adding it to his records let Livermore anticipate important moves.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation"; Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q1069. Glossary: what is the "Livermore Market Key"?

**A:** The recording method in How to Trade in Stocks that tracks prices in trend columns and marks trend changes, designed to show when a trend has turned.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key"; Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Learning from mistakes & evolving the method

### Q1070. Glossary: what is the "Key Price"?

**A:** In How to Trade in Stocks, the combined price of two related stocks used to confirm a trend change and avoid false signals from one stock.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IX, "Explanatory Rules". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q1071. Glossary: who is the "semi-investor"?

**A:** Livermore's term for the patient trader he expected to replace the old-style speculator, trading only at the right time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VII, "The Three Million Dollar Profit". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q1072. Glossary: what is the SEC and why is it relevant to Livermore?

**A:** The U.S. Securities and Exchange Commission, created in 1934. Wikipedia and TIME say its new rules affected how he could trade.

*Source:* "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore · "Business: Boy Plunger," *TIME*, Dec. 9, 1940. https://time.com/archive/6764404/business-boy-plunger/  
*Theme:* New rules, regulation & outside forces

### Q1073. Glossary: what is "government price-fixing" in the coffee episode?

**A:** Official price limits on coffee during World War I, which wiped out Livermore's expected profit.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q1074. Glossary: what does "weapons change, strategy remains" mean?

**A:** Livermore's view that trading methods and rules change while human behaviour, and so the strategy of reading it, stays the same.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

### Q1075. Glossary: what is "selling down to the sleeping point"?

**A:** Reducing a position until one can sleep with it — adjusting size to what a trader can carry calmly.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Adjusting size & capital to circumstances

### Q1076. Glossary: what is a "margin of safety" in Livermore's usage?

**A:** Keeping commitments within one's means so that unexpected events cannot ruin the trader.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q1077. Glossary: what is the "half-profit rule"?

**A:** Livermore's 1940 advice to withdraw half of each closed profit and set it aside as a reserve.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q1078. Glossary: what is "unhealthy money"?

**A:** Livermore's term for very fast gains, which he said disturb a trader's balance and are soon lost.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Adjusting size & capital to circumstances

### Q1079. Glossary: what is a "margin call" in Livermore's advice?

**A:** A demand for more funds. He called it the one sure tip from a broker — a sign you are on the wrong side.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. IV, "Money in the Hand". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1080. Glossary: what is an "unwilling speculator"?

**A:** An investor whose bought-and-paid-for stocks become speculations when conditions change, though he does not watch them.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q1081. Glossary: what is a "tip" in Livermore's usage?

**A:** Advice from others about what to buy or sell. He opposed tips because they leave the trader unable to judge when conditions change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. III, XVI. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q1082. Glossary: what is "inside information"?

**A:** Information from company insiders. Livermore warned against all of it, since insiders seldom tell outsiders when to sell.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VI, "The Million Dollar Blunder". https://openlibrary.org/works/OL5750694W  
*Theme:* Rigidity, tips & outside influence

### Q1083. Glossary: what is "capitalizing experience"?

**A:** Remembering when and how past market events happened so the trader can recognise them when they return.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q1084. Glossary: what does "no diagnosis, no prognosis" mean?

**A:** If you cannot tell what is wrong with a stock's behaviour, you cannot predict it, so you should not stay committed.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. V. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q1085. Glossary: what is a "post-mortem" in Livermore's usage?

**A:** Dwelling on what might have been after a mistake. He said such post-mortems do not pay; learning the lesson does.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. X. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q1086. Glossary: what is the "tuition fee" idea?

**A:** Livermore's view that money lost in the market pays for experience.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Learning from mistakes & evolving the method

### Q1087. Glossary: what does "the reason can wait" mean?

**A:** Act on the market's behaviour now; the explanation usually comes later, often too late to trade on.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I. https://www.gutenberg.org/ebooks/60979 · Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. VIII, "The Livermore Market Key". https://openlibrary.org/works/OL5750694W  
*Theme:* News, surprises & the unexpected

### Q1088. Glossary: what is "crowd psychology" in Livermore's thinking?

**A:** How the public's hopes, fears and beliefs move prices. He studied it because it changes little even when rules do.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIX. https://www.gutenberg.org/ebooks/60979 · "Jesse Livermore," English Wikipedia (accessed Dec. 2026). https://en.wikipedia.org/wiki/Jesse_Livermore  
*Theme:* General conditions & regime change

### Q1089. Glossary: what is a "boom"?

**A:** A period of excessive optimism and rising prices. Livermore said the top is never in sight when hope clouds the view.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XXI. https://www.gutenberg.org/ebooks/60979  
*Theme:* General conditions & regime change

### Q1090. Glossary: what is "demoralisation" in a bear market?

**A:** A sudden collapse of confidence and heavy selling. Livermore said it is a good time to cover shorts.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIV. https://www.gutenberg.org/ebooks/60979  
*Theme:* Switching sides: bull, bear & the right side

### Q1091. Glossary: what is the "Wall Street fool" versus the "plain fool"?

**A:** The plain fool is wrong everywhere; the Wall Street fool trades all the time without regard to conditions.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. II. https://www.gutenberg.org/ebooks/60979  
*Theme:* Standing aside in unsuitable markets

### Q1092. Glossary: what does "look before he leaps" mean in Livermore's 1940 advice?

**A:** In narrower modern markets, a speculator should study a few groups and leaders and wait before committing.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* New rules, regulation & outside forces

### Q1093. Glossary: what does "Noblesse oblige — but not in the stock market" mean?

**A:** Personal obligations like gratitude should not decide trading actions; conditions should.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XIII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q1094. Glossary: what is a "lone hand"?

**A:** Trading on one's own judgment without partners or followers, which Livermore said lets a trader change course freely.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. I, XII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Rigidity, tips & outside influence

### Q1095. Glossary: what does "Rome was not built in a day" mean in Livermore's 1940 book?

**A:** Important movements take time, so a trader should not expect a new trend to complete quickly.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. V, "The Pivotal Point". https://openlibrary.org/works/OL5750694W  
*Theme:* General conditions & regime change

### Q1096. Glossary: what is "follow the leaders"?

**A:** Livermore's 1940 advice to concentrate on the leading stocks of the day, which change over time.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. III, "Follow the Leaders". https://openlibrary.org/works/OL5750694W  
*Theme:* Rotating leaders & industry groups

### Q1097. Glossary: what is a "stale" stock?

**A:** A position that has stopped moving after a good profit. Livermore warned not to let patience become complacency.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. II, "When Does a Stock Act Right?". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1098. Glossary: what does "the market is never wrong" mean?

**A:** Prices reflect what is actually happening; if an opinion disagrees, the opinion must change.

*Source:* Jesse L. Livermore, *How to Trade in Stocks: The Livermore Formula for Combining Time Element and Price* (New York: Duell, Sloan & Pearce, 1940), Ch. I, "The Challenge of Speculation". https://openlibrary.org/works/OL5750694W  
*Theme:* Admitting error & changing opinions

### Q1099. Glossary: what is the "sidestep" in Livermore's railroad image?

**A:** Stepping out of danger quickly, like getting off a track before an oncoming train.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* Admitting error & changing opinions

### Q1100. Glossary: what is "paper profit"?

**A:** An unrealised gain. Livermore said a profit is safe only when banked, since conditions can still change.

*Source:* Edwin Lefèvre, *Reminiscences of a Stock Operator* (New York: George H. Doran Co., 1923), Ch. XV, XVII. https://www.gutenberg.org/ebooks/60979  
*Theme:* New rules, regulation & outside forces

