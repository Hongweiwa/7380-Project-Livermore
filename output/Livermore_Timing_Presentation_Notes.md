# Jesse Livermore and the timing of a trade

Presentation preparation for a graduate NLP project based on Edwin Lefèvre’s 2008 edition. The first-person passages are suggested speaking notes.

## 1. What I learned

I learned to separate a view about direction from a decision to act. In the coffee account, Livermore expected reduced imports to draw down supplies. The first contracts expired while the expected rise was still ahead. That example made the time available for a judgment to prove itself as important to me as the judgment itself. (Chapter XV, pp. 213–214)

## 2. Main principles

- **Choose a direction.** Business conditions help frame the trade. The line of least resistance describes which way prices currently move more easily. (Chapter VIII, pp. 101–102 and Chapter X, p. 136)
- **Decide what should happen next.** A purchase made in expectation of a rapid advance becomes questionable when that advance fails. (Chapter IX, p. 118)
- **Observe the response to orders.** A large purchase that fills surprisingly easily can reveal more available stock than the buyer expected. (Chapter VII, pp. 94–95)
- **Allow time for a sustained movement.** An ordinary setback can leave the main trend intact. Trying to sell and buy back on every dip can lose a valuable position. (Chapter V, pp. 71, 75–77)
- **Consider who can take the other side.** Large positions often need an exceptional flow of opposing orders to close efficiently. (Chapter XIV, pp. 205–206)

## 3. When to enter, add, hold and exit

| Decision | Evidence in the account | Example reference ID |
| --- | --- | --- |
| Wait | Neither side can move the market beyond its usual range. | 44 |
| Enter | Buyers overcome selling that repeatedly stopped earlier advances. | 58 |
| Add | The first trade shows a profit and further action supports the original view. | 79, 84 |
| Hold | A temporary rally leaves the reasons for a short intact. | 102 |
| Reduce | New buyers can absorb part of a large holding. | 19 |
| Close | Expected continuation fails or the broader trend turns. | 16, 66 |
| Reverse | Fresh evidence supports the opposite direction. Covering alone can also be sufficient. | 14, 104 |

These decisions depend on context. For example, a quick advance mattered to the Anaconda purchase. A long-term holding based on general conditions could tolerate an ordinary reaction.

## 4. Historical examples as portrayed by Lefèvre

| Episode | Evidence available at the time | Decision and lesson |
| --- | --- | --- |
| Wheat, X, p. 141 | Repeated selling had contained prices near $1.20. | Livermore bought after the crossing. The explanation for the demand came later. |
| Bethlehem Steel, XIV, pp. 199–201 | After weeks of waiting, the approach to par looked unusually convincing. | Purchases began just below 100. The watched level guided judgment flexibly. |
| May 9, 1901, III, pp. 45–46 | The ticker was far behind actual exchange prices. | Sale and repurchase orders arrived too late despite a correct broad forecast. |
| July cotton, XI, pp. 155–158 | Shorts had limited time. Later, publicity brought a rush of buying. | The reason to accumulate and the opportunity to liquidate arose at different times. |
| Tropical Trading, XVIII, pp. 258–263 | One rally appeared engineered. In a later operation genuine buying absorbed sales. | Livermore held through the first rally but covered and went long in the later episode. |

## 5. Dataset design

The professor’s Timing category asks when the trader should act. A plan allocated 120 rows across ten topics before drafting. Each item connects an observable condition to a decision and a reason. Personal circumstances or psychology appear only when they change that decision. The reference file provides the evidence for every row. The validation report maps IDs to topics, question forms and difficulty.

All 24 chapters contributed. The design favors relevant passages, so chapter counts vary. The 30 basic, 56 intermediate and 34 advanced questions move from individual signals to competing explanations and execution constraints.

## 6. Why vary the questions?

The 25 conceptual questions define ideas. The 25 explanatory questions ask why a particular observation matters. The 20 historical cases preserve the order in which information became available. The 20 hypothetical applications test transfer to an imagined situation. The 15 comparisons distinguish nearby decisions, such as covering and going long. The 15 mistake questions ask what evidence a trader missed or acted on too soon.

## 7. Names and terminology

Jesse Livermore is the project’s consistent name for the trader portrayed in the fictionalized narrative. Treat anecdotes as Lefèvre’s account. Other traders, including Partridge and Deacon White, keep their own names. Consistent naming helps retrieval connect questions about the same subject and reduces unnecessary vocabulary variation.

A **reaction** is a setback within an advance. A **rally** is a recovery. **Covering** buys back a short position. **Going long** establishes exposure to a rise. Keeping those last two actions distinct prevents a chatbot from turning every exit into an opposite entry.

## 8. Citation verification

The uploaded edition was extracted by PDF page and reviewed for timing evidence across all 24 chapters. Roman chapter openings and printed page footers were checked against one-based PDF positions. The numbers coincide for every cited span. Each QA answer ends with a citation. The parallel reference row summarizes what the passage establishes. For an imagined trade, the cited passage supports the reasoning and the reference summary flags the application.

For a classroom demonstration, open reference ID 58 and turn to PDF page 141. Locate the discussion of buying at $1.14 versus waiting for $1.20. Compare what was known before the purchase with the later explanation. This is a reproducible check a reader can perform.

## 9. Preparing for Transformer training and retrieval

The cited QA answers are self-contained passages suitable for retrieval. A system could index each question with its answer, retain the row ID as metadata and use the reference file to locate the source. Historical names, commodities and decision terms help identify the relevant episode.

Python created Training directly from QA by stripping the final citation from each answer. All 120 answer bodies match exactly. Questions can serve as inputs and citation-free answers as generation targets. The shared Timing label supports filtering. Store row IDs separately if shuffling so that citations remain recoverable.

## 10. Limitations

The training text contains 6,476 words and 1,465 distinct word forms under the report’s counting method. A small Transformer could memorize familiar episodes and struggle with new wording. One book limits vocabulary and perspective. Narrative examples offer no estimate of profitability. Difficulty ratings are judgments, and independent human source review remains useful.

A future evaluation could hold out entire episodes and collect unseen questions from students. Source-checked variants could broaden the training language while staying grouped with their original episode. Model performance remains unmeasured.

## 11. Five representative pairs

The following answers reproduce the cited QA fields. The training target in each case is the complete paragraph up to the final citation.

**What does Livermore mean by the line of least resistance?** (ID 43)

The line of least resistance is the direction in which prices move most easily. Livermore watches how prices respond to buying and selling. When one side consistently meets less opposition, the trader has a reason to favor that direction. (Chapter X, p. 136)

**Why did Livermore prefer buying wheat above $1.20 to buying at $1.14?** (ID 58)

At $1.14, wheat was still inside its familiar trading range. A move above $1.20 would show that buyers had overcome the selling near the upper boundary. Livermore was willing to pay more for that evidence of direction. (Chapter X, p. 141)

**When does Livermore consider adding to an initial position?** (ID 79)

Livermore waits for the first commitment to show a profit before adding. A favorable move gives some evidence that the entry was timely. If the first purchase shows a loss, the trader has reason to question the trade before buying more. (Chapter VII, p. 99)

**What persuaded Livermore to reverse direction in a later Tropical Trading operation?** (ID 104)

In a later Tropical Trading episode, the price rose despite selling by Livermore and others. Buyers kept absorbing the shares. Livermore covered at 153 and went long at 156 even though the general market still looked bearish. (Chapter XVIII, pp. 262–263)

**Suppose a profitable stock is sold solely to buy it back on a small dip. What timing problem could follow?** (ID 26)

A rising stock might continue upward without offering the expected cheaper entry. Livermore’s discussion of premature profit taking shows how an apparently successful sale can cost the trader participation in a much larger advance. (Chapter V, p. 71)

## 12. Bibliography and AI assistance

Lefèvre, E. (2008). *Reminiscences of a stock operator*. Wiley Investment Classics. Hoboken, NJ, John Wiley & Sons, Inc. Originally published in 1923 by George H. Doran and Company. Paperback ISBN 978-0-471-77088-6.

The uploaded copy is the sole factual source. The title and publication details appear on PDF pages 3–4.

OpenAI Codex assisted with extracting and reviewing the text, planning coverage, drafting and revising questions and answers, assigning difficulty, mapping passages, writing and running Python validation, and preparing these notes and the script. The project brief supplied the category, counts, naming convention and file requirements. Qualitative review was AI-assisted. Independent student review and model evaluation are outside the work recorded here.

## 13. Suggested content for one slide

**When does Livermore act?**

- **Enter on evidence.** Wheat cleared a ceiling near $1.20.
- **Add selectively.** Look for favorable movement after the first trade.
- **Exit when expectations fail.** Anaconda stalled after crossing 300.
- **Dataset design.** 120 questions across 24 chapters, including 20 hypothetical applications.
- **Two uses.** Cited passages for retrieval and matching citation-free training targets.

*Slide footer — Lefèvre (2008), pp. 99, 118, 141. Small experimental corpus. Generalization remains untested.*

## 14. Suggested two-minute script

What I learned from Jesse Livermore is that deciding which way a market might move is only part of a trade. The harder question is what needs to happen before acting makes sense.

The wheat example helped me understand that distinction. Wheat had been trading between a dollar ten and a dollar twenty. Someone wanted to know why Livermore would wait to buy above a dollar twenty when wheat was available at a dollar fourteen. The higher price gave him information. Buyers had finally overcome the selling that had stopped earlier advances.

Anaconda shows the other side of that reasoning. Livermore expected the stock to keep climbing after it crossed three hundred. When the advance faltered, the missing follow-through became a reason to sell. I learned to ask what a trade should look like if the original judgment is right.

That question shaped this dataset. It contains 120 pairs drawn from all 24 chapters of Edwin Lefèvre’s book. The questions cover entry, adding to a position, waiting, and exiting. Some ask for a concept, others reconstruct an episode, and twenty ask how the reasoning might apply in an imagined situation.

The project uses Livermore consistently for the trader in Lefèvre’s fictionalized account. AI assisted with drafting, source review and preparation of the files. Python checked that every question lines up with its reference and that removing citations preserves every answer.

The cited version lets a reader trace a chatbot response back to the book. The shorter version supplies training targets. With only 120 pairs, a model could memorize the examples. A useful next test would be whether it can explain a timing decision in a genuinely unfamiliar question.
