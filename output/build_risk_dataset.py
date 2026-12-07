from pathlib import Path
import csv
import hashlib
import json
import re
from collections import Counter
from difflib import SequenceMatcher
from itertools import combinations

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'output'
BOOK = ROOT / 'Reminiscences of a Stock Operator 2008.pdf'
PAGES = json.loads((ROOT / 'tmp/pdfs/pages.json').read_text())
ROMANS = 'I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV'.split()
STARTS = [9,23,39,49,67,81,93,101,115,133,147,161,179,193,211,221,239,255,265,279,287,305,327,339,349]
rows = []

def R(kind, level, chapter, pages, question, answer, summary):
    """Attach verified printed-page citations; keep training CSV schema minimal."""
    assert chapter in ROMANS
    nums = list(range(pages[0], pages[1]+1)) if isinstance(pages, tuple) else [pages]
    ch = ROMANS.index(chapter)
    assert all(STARTS[ch] <= n < STARTS[ch+1] for n in nums)
    for n in nums:
        # Footer verification is independent of assuming a constant page offset.
        lines = PAGES[n-1]['text'].strip().splitlines()
        assert lines[-1].strip() == str(n), (n, lines[-1])
    loc = f'p. {nums[0]}' if len(nums) == 1 else f'pp. {nums[0]}–{nums[-1]}'
    citation = f'(Chapter {chapter}, {loc})'
    rows.append(dict(question_id=f'RM{len(rows)+1:03}', kind=kind, level=level,
        chapter=chapter, pages=nums, questions=question,
        answers=f'{answer} {citation}', labels='Risk Management', source_summary=summary))

C = 'Conceptual'
E = 'Explanatory'
H = 'Historical case study'
S = 'Scenario-based'
P = 'Comparative'
M = 'Mistakes and lessons'

R(C,'Basic','I',13,
  'How does Jesse Livermore relate the size of a trading risk to a trader’s remaining resources?',
  'Livermore evaluates a commitment relative to what remains outside it. Risking a small sum that constitutes all available money can be more hazardous than risking a much larger sum while retaining substantial reserves. The relevant issue is the trader’s remaining capacity to withstand loss, rather than the impressive appearance of the amount committed.',
  'Livermore contrasts risking one’s entire ten dollars with risking a million while another million is put away.')
R(C,'Basic','X',134,
  'What function do financial reserves serve in Livermore’s account of becoming a millionaire?',
  'Livermore describes additional wealth primarily as additional reserves for trading. It expands his resources but does not prevent mistaken decisions or make an incorrect position comfortable. Capital therefore provides capacity to operate, while the responsibility to recognize errors and control exposure remains unchanged even after a trader becomes wealthy.',
  'A million means more reserves; wealth does not remove the possibility or discomfort of mistakes.')
R(C,'Intermediate','XV',215,
  'What does trading within one’s means imply about the interpretation of Livermore’s large positions?',
  'Livermore explains that the apparently large quantities in his operations should be assessed against his resources and his retained margin of safety. Position size cannot be judged from its headline quantity alone. His description establishes a relationship between commitments and financial capacity, without prescribing a universal position size or percentage of capital.',
  'In the coffee discussion he says he trades according to his means and leaves an ample safety margin.')
R(C,'Basic','X',134,
  'Why does Livermore distinguish taking a loss from continuing to be wrong?',
  'Livermore treats an accepted loss as a completed cost of a mistaken operation. Continuing the position after recognizing the mistake leaves the account exposed to further damage. His distinction makes recognizing and ending an error more important than avoiding the immediate discomfort of recording a loss.',
  'He contrasts forgetting a taken loss with the damage caused by failing to take it.')
R(C,'Basic','XII',172,
  'What is the risk-management objection to averaging a losing speculative position in the book?',
  'Adding to a losing speculation commits more resources to an operation whose behavior has already contradicted the trader’s expectations. Livermore illustrates the danger by buying more cotton while retaining a losing position. The lower average purchase price did not repair the underlying error; it increased the money exposed to it.',
  'He condemns averaging a losing game while describing additional cotton purchases to prevent a decline.')
R(C,'Basic','VII',(99,100),
  'What condition does Livermore require before increasing a newly established speculative commitment?',
  'Livermore requires the initial transaction to show a profit before he adds to it. A favorable response supplies evidence that the beginning was sound; an immediate loss indicates that it was at least temporarily wrong. This condition restrains the tendency to commit an entire intended position before the market has supplied supporting evidence.',
  'He says not to make a second transaction unless the first profits and illustrates starting with a partial line.')
R(C,'Intermediate','VII',94,
  'What is the risk-control purpose of Livermore’s staged stock purchases?',
  'Staged purchases let Livermore observe the market before completing his intended holding. He adds as prices advance, pauses after building an initial position, and examines how the stock handles a reaction. The sequence makes additional exposure conditional on observed behavior rather than on the original opinion alone.',
  'His illustrative purchases build on advances, pause, and use the subsequent reaction and execution as tests.')
R(C,'Intermediate','II',26,
  'What execution risk arises when a trader’s own order changes the market price?',
  'Livermore notes that a sufficiently large sale can depress the very price at which the trader is trying to sell. The result may be worse than calculations based on the displayed quotation suggest. His exchange trading required allowance for this effect, which his earlier bucket-shop bets on printed prices had not required.',
  'He explains that an actual large exchange sale could itself push the price down.')
R(C,'Basic','VII',99,
  'How does Livermore define the practical constraint on liquidating a large stock holding?',
  'A large holder needs buyers capable of absorbing the position. Livermore explains that a market able to handle a small sale may not absorb a large block without substantial price damage. The holder must therefore monitor actual buying capacity and recognize opportunities to sell, rather than assume liquidation is available whenever desired.',
  'He contrasts selling fifty thousand shares with one hundred and emphasizes waiting for adequate buying power.')
R(C,'Basic','XV',213,
  'When does Livermore regard a speculative profit as secure?',
  'Livermore warns that an apparent profit is not secure merely because market quotations show it. His stated standard is money deposited to the trader’s credit at the bank. Until a position has been converted into actual proceeds, hazards can intervene between a favorable valuation and a profit the trader can retain.',
  'The chapter opens this passage by warning against counting profit safe before its bank deposit.')
R(C,'Intermediate','III',46,
  'What is the risk of treating ticker quotations as immediately executable prices?',
  'A ticker can report transactions that are already behind the current market. Livermore’s May ninth experience shows that an order may reach the exchange after prices have moved far beyond the displayed quotation. A correct interpretation of the reported movement therefore does not establish the price at which an actual order will be filled.',
  'Delayed quotations and reports produce short-sale and covering prices far from those Livermore expected.')
R(C,'Advanced','XV',218,
  'How do unforeseen changes in trading rules affect the certainty of a speculative outcome?',
  'Livermore identifies sudden rulings by exchange committees as hazards capable of disrupting an otherwise sound operation. His coffee experience leads him to reject complete certainty in speculation. Analysis of market conditions can be correct while the institutional terms under which a position must be closed change unexpectedly.',
  'After coffee he cites other unannounced rule changes and denies that any speculative operation is certain.')
R(C,'Basic','VIII',113,
  'What risk-management role does remaining out of the market play after a profitable campaign?',
  'Livermore recognizes that a profitable decline can finish its immediate work before a new attractive opportunity appears. After closing his bearish campaign, he expects a recovery but declines to trade for that turn. Remaining inactive protects accumulated resources from trades undertaken simply because money and trading facilities are available.',
  'After taking profits he expects recovery but says the market will not suit him for a while and recalls overtrading losses.')
R(C,'Basic','V',67,
  'Why does unexplained abnormal stock behavior justify avoiding a commitment in Livermore’s framework?',
  'Livermore argues that a trader who cannot interpret abnormal behavior lacks a dependable basis for anticipating the next movement. Avoiding the stock prevents capital from being exposed merely to satisfy curiosity or preserve an earlier expectation. The absence of a satisfactory explanation is a reason for restraint rather than an obligation to trade.',
  'He advises leaving a stock alone when its behavior cannot be diagnosed.')
R(C,'Intermediate','XIII',186,
  'How can a financial favor create risk beyond the amount of money borrowed?',
  'A favor can make the recipient reluctant to withdraw funds or act independently. Livermore says that leaving Williamson’s advance unpaid also left his profits and decisions entangled with a sense of obligation. The resulting constraint on independent action could cost far more than the original loan.',
  'Livermore regrets not insisting on repayment and describes the costly moral obligations attached to kindness.')
R(C,'Intermediate','XIV',(198,199),
  'Why does Livermore consider adequate trading capital a condition for sound judgment?',
  'Adequate capital allows a trader to absorb the minor losses involved in testing an idea without making every decision a financial emergency. Livermore says that his small rebuilding stake denied him that freedom. Insufficient margin therefore affects both the account’s capacity to survive and the trader’s ability to evaluate a position dispassionately.',
  'He connects adequate margins with the ability to tolerate exploratory losses and exercise detached judgment.')
R(C,'Advanced','VIII',102,
  'What makes a short position unusually dangerous when it is large relative to a stock’s available supply?',
  'Livermore connects the danger of a concentrated short position with the amount of stock outstanding and the identity and distribution of its holders. If too much is short against a closely controlled supply, the trader may be vulnerable to a squeeze. The risk depends on ownership and availability, not simply the share count sold.',
  'He discusses short lines as a percentage of capital stock and the importance of where and by whom shares are held.')
R(C,'Intermediate','II',37,
  'What loss-limiting feature does Livermore attribute to the old bucket-shop contract?',
  'In Livermore’s description, the old bucket-shop wager closed automatically when its margin was exhausted. He presents this as limiting the customer’s loss to the amount put up and avoiding the execution uncertainty of a real exchange order. This is a feature of the historical arrangement he describes, not a general claim about margin trading.',
  'He compares automatic exhaustion of bucket-shop margin to a stop-loss and limits the wager’s loss to the deposit.')
R(C,'Intermediate','XXIII',(329,330),
  'What information risk does the book associate with anonymous bullish statements?',
  'An anonymous bullish statement can appear authoritative while concealing both its source and the source’s interest in selling stock. Livermore argues that readers may treat such messages as reliable inside knowledge and expose money accordingly. The anonymity also prevents them from identifying who should answer for a misleading impression.',
  'He criticizes news attributed to unnamed insiders and directors as misleading support for public buying.')
R(C,'Intermediate','XXIV',339,
  'Why are current corporate earnings insufficient by themselves to establish the safety of a stock purchase?',
  'Livermore argues that stock prices anticipate business conditions. Present earnings can make a stock appear attractive even when the earnings outlook is weakening. A purchase justified only by current results therefore overlooks the possibility that future business will no longer support them, exposing the buyer to deterioration already relevant to the market.',
  'The narrator rejects buying advice based on today’s earnings without considering whether earnings can be maintained ahead.')
R(C,'Intermediate','XV',214,
  'What risk does the first coffee purchase illustrate about a correct long-term expectation?',
  'Livermore’s first coffee position remained inactive for months and reached contract expiration before the expected advance. He took a substantial loss despite retaining his conviction about eventual supply conditions. The episode shows that the life of a trading commitment can expire before the economic argument supporting it produces a profitable market movement.',
  'The initial coffee contracts expire after nine months of unproductive holding and are sold at a large loss.')
R(C,'Basic','XIV',(209,210),
  'What purpose do Livermore’s family trusts serve in his risk-management account?',
  'Livermore describes placing money beyond the reach of future market commitments and ordinary spending impulses. He says his family’s trust arrangements could not be undone merely because either spouse wanted to release the money. The intended protection is durable separation between family resources and the capital available for speculation.',
  'He establishes trusts for wife and child and stresses that neither spouse can release them for market needs.')
R(C,'Basic','XXIV',341,
  'Why does a lower share price after exchanging old shares for multiple new shares not establish lower investment risk?',
  'Livermore likens the exchange to selling the same merchandise in smaller packages. The lower price per certificate can make the stock easier to sell without creating corresponding new value. A buyer who confuses a smaller price unit with a safer bargain may accept promotional appeal in place of an assessment of the underlying holding.',
  'He criticizes exchanges of multiple new shares for an old share as merchandising through smaller price units.')
R(C,'Intermediate','XVII',245,
  'What is the function of a trial transaction in Livermore’s assessment of market risk?',
  'A trial transaction lets Livermore compare his reasoning about conditions with the market’s actual response. In his wheat discussion, a relatively small sale tests whether the time is suitable for acting on his bearish analysis. The trade supplies evidence before a larger commitment, instead of making the whole intended exposure depend on an untested deduction.',
  'A sale of 250,000 bushels tests the timeliness of his bearish wheat interpretation.')
R(C,'Advanced','XXI',(289,290),
  'How does Livermore distinguish reducing avoidable dangers from eliminating all speculative risk?',
  'Livermore secures the controlling Imperial Steel holdings under a trust agreement to prevent them from being dumped into his operation. He nevertheless accepts exposure to the remaining scattered shares. His reasoning separates a specific danger that can be constrained by agreement from uncertainty that remains even after careful preparation.',
  'Tying up 70 percent of Imperial Steel leaves 30 percent outside the agreement; he explicitly rejects utterly riskless ventures.')

R(E,'Intermediate','I',16,
  'How did the Cosmopolitan’s premium and margin requirements worsen Livermore’s trading terms?',
  'The premium raised the price recorded on Livermore’s purchase above the market quotation, so a favorable market move could still leave his trade unprofitable. The larger required margin also reduced the quantity he could carry with the same money. These terms impaired both the economics of an individual trade and his available trading capacity.',
  'The Steel example explains the artificial purchase premium and the reduction in capacity from a three-point margin.')
R(E,'Advanced','IX',(125,127),
  'How did the 1907 money shortage turn financing difficulties into liquidation risk?',
  'Brokers needed fresh money to continue carrying customers’ margined shares. As lenders became unwilling or unable to supply it, stock had to be sold regardless of the price obtainable. Buyers were also scarce, so the need to repay or finance positions encountered a market unable to absorb the resulting liquidation.',
  'The Money Post account links unavailable call loans, forced sales of margined holdings, and the absence of buyers.')
R(E,'Intermediate','XII',(170,171),
  'How did accepting Percy Thomas’s analysis weaken Livermore’s control over his cotton exposure?',
  'Livermore gradually substituted Thomas’s figures and interpretation for his own assessment. He reversed from short to long and then failed to build or close the position according to his established practice. When cotton contradicted the bullish argument, persuasion encouraged continued holding and support purchases instead of recognizing the failed operation.',
  'Thomas’s arguments induce a reversal; Livermore then departs from staged entry and is persuaded against taking the loss.')
R(E,'Intermediate','XII',172,
  'Why did selling profitable wheat fail to correct the risk in Livermore’s losing cotton operation?',
  'The wheat sale reduced an exposure that was working while leaving the failed cotton commitment intact. Livermore then devoted further money to cotton to prevent its price from falling. Although the sale lightened his total holdings, it preserved and enlarged the source of the problem rather than correcting the mistaken commitment.',
  'He sells winning wheat to lighten commitments, keeps losing cotton, and continues buying cotton to support its price.')
R(E,'Intermediate','XVIII',258,
  'How can bargain buying after a decline contribute to a short squeeze?',
  'In the Tropical Trading account, public buyers treated a decline from the earlier price as proof of a bargain. Their purchases reduced the floating supply while short positions had increased. Insiders then had an opportunity to raise the price against those shorts. The danger arose from available supply and positioning, even while the broader bearish argument persisted.',
  'Reaction buyers reduce floating supply after the decline, encouraging insiders to squeeze the expanded short interest.')
R(E,'Intermediate','XIV',(199,200),
  'Why did a small rebuilding stake lead Livermore to demand unusually strong evidence before entering?',
  'Livermore believed his limited stake could not absorb the exploratory setbacks he ordinarily tolerated. He therefore waited for a particularly favorable opportunity instead of treating his bullish opinion as sufficient. The tighter financial constraint increased the importance of protecting the first commitment, even as waiting meant watching potential profits pass.',
  'The Bethlehem discussion connects inability to bear even small chances with six weeks of patient observation.')
R(E,'Intermediate','X',141,
  'Why can waiting to pay a higher price reduce the risk of an unconfirmed trade?',
  'In the wheat example, Livermore distinguishes a cheaper purchase inside a stagnant range from a purchase after the market establishes an upward direction. Paying more can buy stronger evidence that the movement has begun. The protection comes from the changed market evidence, rather than from the higher price itself or any guarantee of success.',
  'He prefers buying wheat after it passes the range’s upper limit rather than gambling at a lower unconfirmed price.')
R(E,'Intermediate','X',140,
  'Why is a rise caused only by Livermore’s own purchases an inadequate basis for increasing confidence?',
  'Livermore’s cotton buying raised the price, but the advance disappeared as soon as his buying stopped. The response showed that he was supplying the force behind the movement rather than joining an established one. Repeating the effort consumed capital without obtaining independent evidence that the expected advance had begun.',
  'Repeated attempts to push cotton beyond its range reverse when his buying stops and cost about $200,000.')
R(E,'Advanced','X',143,
  'How does Livermore justify the cost of small exploratory losses before a larger commitment?',
  'Livermore treats unsuccessful preliminary trades as costs of discovering whether a genuine movement is underway. His intended arrangement puts relatively little money at risk while evidence is unfavorable and a larger position behind a confirmed move. This is his explanation of an exposure structure, not a promise that later profits will always repay testing losses.',
  'He contrasts small exploratory bets with the larger commitment in a real cotton movement and discusses their accumulated cost.')
R(E,'Intermediate','X',(144,145),
  'What did Pat Hearne’s moving stop accomplish in the trading method recounted in the book?',
  'In the old trader’s account, Hearne added as the stock rose and moved his stop behind the latest purchase. The method limited the adverse movement he would tolerate, including a retreat from paper profits. The later story of a follower who abandoned protection demonstrates the danger of retaining the additions while discarding the exit discipline.',
  'Hearne raises his stop with successive purchases; the following page recounts a follower’s losses after abandoning discipline.')
R(E,'Intermediate','XII',176,
  'Why does equal planned profit and loss distance not make an urgent expense trade a fifty-fifty proposition?',
  'Livermore rejects the assumption that aiming for the same number of points as one is willing to lose establishes equal odds. A trade made to pay a bill still requires favorable market conditions, and the need for immediate proceeds can replace analysis with hope. Symmetrical objectives alone do not establish a sound basis for committing money.',
  'He criticizes the fallacy that equal two-point profit and loss aims make a hurried trade an even-money chance.')
R(E,'Basic','XVII',(248,249),
  'Why does Livermore consider a warning in stock behavior sufficient to act before the business explanation is public?',
  'In Chester Motors, the stock’s weakness against its strong group indicated something was wrong before the reason was officially disclosed. Livermore treats the warning as relevant to protecting capital immediately. Waiting for a complete explanation could leave the trader exposed until after the damaging price movement had already occurred.',
  'Chester’s inconsistent behavior precedes the break and later disclosure of the company’s unfavorable condition.')
R(E,'Advanced','X',138,
  'How should Livermore’s observation that accidents favored his positions be qualified when assessing risk?',
  'Livermore presents favorable accidents as his experience when trading with the line of least resistance, while explicitly denying that this is a mathematical certainty. The observation supports aligning an operation with prevailing conditions. It does not support treating an unexpected event as guaranteed protection or assuming that an aligned position cannot suffer a loss.',
  'He explicitly qualifies his experience of favorable accidents as neither a mathematical certainty nor an axiom.')
R(E,'Advanced','XI',158,
  'Why can trying to force an additional advance endanger the liquidation of an already profitable large position?',
  'Livermore warns that competitive buying intended to press the bears further can reduce the market’s remaining ability to absorb his eventual sale. A large holder must preserve the opportunity to realize the position, rather than pursue a higher quotation at any cost. Additional apparent profit can therefore interfere with actually collecting the profit already available.',
  'After July cotton he warns that attempts to drive prices higher may reduce the absorbing capacity needed to sell.')
R(E,'Intermediate','VII',(99,100),
  'Why should Livermore’s favorable discussion of adding to winners not be read as approval of unlimited pyramiding?',
  'Livermore explicitly disclaims persistent pyramiding while explaining how to establish an intended position in installments. The lesson is to avoid beginning at full size and to require a favorable first transaction before expanding. It does not justify endless enlargement merely because earlier purchases show gains.',
  'His staged-line explanation is immediately qualified by a warning that he is not advising persistent pyramiding.')
R(E,'Intermediate','VIII',(105,107),
  'How can a correct bearish forecast still destroy the capital needed to profit from the eventual decline?',
  'An early short position can encounter rallies before the expected decline arrives. Livermore describes repeated attempts that exhausted his margin while his general forecast remained correct. The account demonstrates that the path to an outcome matters: being right eventually is insufficient if the trader cannot finance or withstand the intervening movement.',
  'Repeated premature bearish entries and rallies deplete his resources before the forecast crisis becomes profitable.')
R(E,'Basic','II',24,
  'Why does treating speculation as a source of daily wages expose a trader to unnecessary losses?',
  'Livermore argues that no trader continuously has sufficient knowledge and reasons for an intelligent daily commitment. Requiring regular earnings encourages transactions regardless of underlying conditions. The risk arises because the schedule for obtaining income begins to determine exposure, even when the market does not offer a suitable opportunity.',
  'He links the professional desire to take money home every day with trading irrespective of conditions.')
R(E,'Advanced','XIX',267,
  'What operational risk is illustrated by the mismatched cancellation of paired orders in Chapter XIX?',
  'The chapter recounts an operator canceling the selling side of matched orders while leaving the buying side active. The resulting buying drove the stock sharply upward before it fell when the buying ended. The example exposes dependence on precise coordination, and Livermore identifies the historical practice as both unreliable and contrary to exchange rules.',
  'An operator’s partial cancellation sends the price up about twenty-five points; matched orders are described as prohibited and unreliable.')
R(E,'Advanced','XIX',268,
  'Why does successfully obtaining control of a stock’s supply not ensure that a corner will be profitable?',
  'Livermore explains that the accumulated stock must ultimately be marketed above its cost. Control or a high quoted price alone does not accomplish that sale. A sufficient short interest may provide buyers, but the book records prominent corner operators who lost money, showing that engineering scarcity and realizing a profit are different problems.',
  'The chapter lists profitable and unprofitable corners and ties success to selling accumulated holdings above cost.')
R(E,'Advanced','XVIII',(262,263),
  'Why did genuine buying in Tropical Trading override Livermore’s bearish view of the broader market?',
  'Livermore recognized a change in the character of demand that contradicted his short position in that stock. The price rose despite selling, and he covered before turning long. The particular evidence required reducing the risk of his existing trade even though he remained bearish about general conditions.',
  'In the later Tropical Trading episode, changed support leads to covering at $153 and going long at $156.')
R(E,'Advanced','XVII',(242,243),
  'Why could Livermore liquidate far more Steel shares than Utah Copper shares with less price damage?',
  'The two stocks offered different absorbing capacity. Livermore sold a large Steel holding near the movement’s high, while his much smaller Utah Copper sale caused a substantial price break. The contrast shows that share count alone does not measure liquidation risk; the market available in the particular security determines how a sale affects its proceeds.',
  'His 72,000 Steel shares sell near the top, while selling 5,000 Utah Copper shares breaks that price five points.')
R(E,'Advanced','XXI',(288,290),
  'How did Livermore combine business investigation with ownership controls before undertaking Imperial Steel?',
  'Livermore obtained independent reports on the company’s industrial, commercial, and financial condition before accepting the work. He then tied up the controlling holdings and investigated the shares likely to be offered. Business value, the market’s prospects, and the risk of existing owners selling into his operation were separate matters requiring examination.',
  'Independent experts investigate the business; controlling holdings are placed in trust and likely market supply is assessed.')
R(E,'Intermediate','XXIII',(327,329),
  'Why does stronger exchange regulation leave substantial risks for the speculator in Livermore’s account?',
  'Livermore acknowledges improvements in exchange enforcement but distinguishes them from hazards that rules cannot remove. Human errors, destructive hopes, accidents, and misinformation can still defeat a trading plan. Institutional safeguards may restrict certain abuses without supplying the judgment or reliable knowledge needed to avoid all losses.',
  'He recognizes improved enforcement but says regulation cannot eliminate human weaknesses or unforeseen accidents.')
R(E,'Intermediate','XXIV',342,
  'Why would requiring an insider’s name on a bullish statement improve accountability without proving its accuracy?',
  'Livermore argues that signing a statement would make insiders and directors more careful because the assertion could be attributed to them. He explicitly adds that a signature would not necessarily make it true. Accountability can discourage misleading promotion while leaving the trader responsible for evaluating what the statement actually establishes.',
  'He proposes signed bullish items while expressly stating that signatures would not necessarily make them true.')
R(E,'Basic','XXI',300,
  'How does Livermore’s distinction between an investor and a speculator affect expectations about risk?',
  'In Livermore’s distinction, the investor seeks safety and durable income, whereas the speculator seeks a quicker profit and accepts greater than normal business risk for the potential return. Calling a speculative commitment an investment does not give it the investor’s desired security. The expected purpose and underlying exposure must be considered together.',
  'The chapter contrasts investment safety and lasting interest income with speculative quick profit and greater business risk.')

R(H,'Intermediate','I',(18,20),
  'What risk lesson emerges from Livermore’s exit from Sugar at the Cosmopolitan bucket shop?',
  'Livermore became uneasy when Sugar stopped behaving as expected and closed his short tickets before a sudden upward quotation. He interprets the jump as a bucket-shop attempt to exhaust customers’ margins. In the narrative, his prompt exit protected him while others were wiped out, illustrating the danger of both abnormal behavior and an adverse intermediary’s incentives.',
  'Sugar hesitates, he closes at $103, and a jump to $108 wipes out other shorts; manipulation is Livermore’s explanation.')
R(H,'Intermediate','III',(45,46),
  'How did the May 9, 1901 episode expose a weakness in Livermore’s apparent ability to predict the market?',
  'Livermore anticipated a sharp decline followed by a recovery, but delayed quotations led him to sell much lower and cover much higher than intended. He reports losing his stake despite the forecast’s broad correctness. The episode separates anticipating the market’s direction from executing transactions at prices that preserve capital.',
  'The May ninth panic brings the anticipated reversal but disastrous execution against lagging ticker information.')
R(H,'Intermediate','VI',(88,90),
  'What did Livermore’s Union Pacific reversal after Ed Harding’s warning reveal about well-intentioned advice?',
  'Harding’s urgent warning persuaded Livermore to abandon a bullish reading and establish a short position. Union Pacific then advanced after its dividend announcement, and covering cost him about forty thousand dollars. Livermore regards the intervention as sincere but costly, showing that a friend’s good motives do not establish the correctness of a risk decision.',
  'Harding’s warning induces the short; the dividend-driven rise forces covering at worse prices and a reported $40,000 loss.')
R(H,'Intermediate','VIII',(105,106),
  'What did repeated early short sales in 1906 teach Livermore about preserving margin?',
  'Livermore correctly expected a bear market but repeatedly sold before the decline was sufficiently established. Rallies reduced and eventually exhausted his margin. He later recognized that a correct general outlook should not justify an immediate full commitment, because the intervening price path can consume the funds required to hold or rebuild the position.',
  'The repeated rallies during his premature bearish campaign dangerously impair margins and finally clean him out.')
R(H,'Intermediate','IX',(118,120),
  'Why did Livermore liquidate Anaconda after it retreated to $301 rather than wait for the advance he had expected?',
  'Livermore expected a genuine advance to continue decisively. When Anaconda failed that expectation and returned to his chosen warning level, he ordered the entire holding sold. Actual fills came below the displayed quotation, but insisting on a higher selling price could have prevented liquidation. He accepted the failed trade instead of preserving the original profit expectation.',
  'He sets $301 as evidence of failure, sells at market, receives lower fills, and rejects an exit price limit.')
R(H,'Advanced','IX',130,
  'Why did Livermore stop pressing his bearish advantage during the October 1907 panic?',
  'Livermore believed additional selling could deepen the panic and increase his paper gains, yet threaten his ability to turn them into money. He also considered the damage to recovery and to the country. He began buying rather than remaining short, treating realizability and market functioning as more important than maximizing a quoted profit.',
  'He weighs a possible exchange closure, unrealizable profits, and wider damage before turning from short to buying.')
R(H,'Advanced','XI',(148,149),
  'What made covering Livermore’s corn short difficult during Stratton’s corner?',
  'Livermore needed to repurchase a large quantity in a market dominated by a strong holder, while transport congestion kept physical supply from reaching it. His own buying could drive the price further against him. The narrative describes a maneuver in related oats that attracted corn sellers, followed by prompt covering, illustrating how exit difficulty can dominate a loss decision.',
  'A ten-million-bushel short faces concentrated control and transport congestion; the oats episode creates sellers for covering.')
R(H,'Advanced','XI',(156,158),
  'How did the newspaper report about July cotton solve Livermore’s liquidation problem?',
  'Livermore held a large cotton position but doubted the market could absorb its sale without sacrificing much of his profit. A newspaper story alleging a corner brought intense demand. He sold his entire holding into it. He denies arranging the article, presenting the event as a fortunate opportunity to realize gains rather than as a planned publicity operation.',
  'The World story supplies demand for 140,000 bales; Livermore says he did not arrange or know of it beforehand.')
R(H,'Intermediate','XII',(170,173),
  'How did the Percy Thomas cotton operation turn an initial judgment error into a major capital loss?',
  'Livermore accepted Thomas’s bullish reasoning, abandoned his usual method of building exposure, and retained cotton after the market contradicted the position. He then bought more to support it and sold profitable wheat. The narrative’s major loss resulted from this chain of expanding commitments and deferred recognition, rather than from the first mistaken purchase alone.',
  'Thomas’s persuasion leads to a long position, support buying, sale of winning wheat, and eventual liquidation of a vastly enlarged line.')
R(H,'Basic','XII',(174,176),
  'What does the sable-coat episode demonstrate about setting trades to meet a spending goal?',
  'Several traders tried to make the market pay for an expensive coat and lost money on successive attempts. Livermore uses the episode to explain how an immediate spending target encourages speculation without adequate market reasons. One trader cut his loss promptly, but even that discipline did not make the expense-driven entry a sound opportunity.',
  'The coat prompts unsuccessful trades; Bob Keown cuts his Steel loss, and Livermore explains the danger of urgent spending targets.')
R(H,'Advanced','XIII',(187,191),
  'How did Williamson’s financial assistance interfere with Livermore’s ability to control subsequent railroad positions?',
  'Livermore describes Williamson covering his railroad short and placing him long despite his bearish judgment. Gratitude made him reluctant to resist, and further assistance reinforced the dependence. Livermore later interprets the arrangement as serving the Marquand estate’s liquidation needs. The narrative shows how financing relationships can obstruct independent exposure decisions.',
  'Williamson reverses Chesapeake & Atlantic, later buys Southern Atlantic, and Livermore connects his dependence with estate liquidation.')
R(H,'Intermediate','XIV',(198,201),
  'How did Livermore manage the risk of his limited opportunity to rebuild through Bethlehem Steel?',
  'With authorization to carry only five hundred shares, Livermore waited roughly six weeks for especially strong evidence and avoided the office where he could act impulsively. Although he planned to wait for $100, he finally bought at $98–$99 when convinced the move was imminent. The account emphasizes conserving a scarce stake before enlarging it after a favorable move.',
  'Limited credit, six weeks of waiting, an intended $100 threshold, actual $98–$99 purchases, and subsequent expansion form the rebuilding account.')
R(H,'Intermediate','XIV',(201,202),
  'What did the Lusitania break reveal about the vulnerability of Livermore’s recovery in 1915?',
  'Livermore reports that the Lusitania break and other reverses reduced what he retained despite being right about much of the year’s market. He rejects the implication that every professional must have escaped through advance information. The account illustrates that a successful recovery remains exposed to sudden events beyond the trader’s knowledge.',
  'He describes the Lusitania shock and other reverses leaving only about $140,000 at his brokers at year-end.')
R(H,'Advanced','XIV',(207,208),
  'How did the Unrestricted Warfare note expose different risks in Livermore’s stock, wheat, and cotton positions?',
  'The shock provided an opportunity to cover profitable stock and wheat shorts, while his new cotton purchase suffered a severe overnight loss. Livermore distinguishes the cotton bet on successful peace negotiations from the positions supported by prevailing market conditions. The same announcement helped one set of exposures and damaged another, showing why each commitment required separate reasoning.',
  'After the German note, shorts can be covered profitably while 15,000 long cotton bales incur a $375,000 overnight loss.')
R(H,'Advanced','XV',(214,218),
  'What two distinct hazards does Livermore’s coffee account identify after his supply argument appeared convincing?',
  'His first coffee commitment expired before the expected advance and produced a substantial loss. After a renewed commitment began working, a government price ceiling and deadline for closing existing contracts prevented the anticipated profits from materializing. The narrative therefore distinguishes the cost of entering too early from the effect of institutional intervention on a favorable position.',
  'Initial contracts expire unprofitably; subsequent government restrictions force closure and prevent the expected millions in profits.')
R(H,'Intermediate','XVI',(224,227),
  'What concealed purpose did Livermore identify behind Wisenstein’s supposedly exclusive Borneo Tin tip to his wife?',
  'Livermore interprets the tip as an attempt to reach him indirectly through his wife and induce a much larger purchase. Wisenstein’s personal assurances of safety therefore served a demand-creating purpose that the recipient did not recognize. The case illustrates why an apparently privileged opportunity may primarily benefit the person promoting the stock, rather than protect the invited buyer.',
  'Wisenstein promises an exclusive safe opportunity; Livermore later explains the intended indirect inducement to his own large buying.')
R(H,'Intermediate','XVII',(248,249),
  'What did Chester Motors teach Livermore about the danger of relying on a strong industry group to protect a weak stock?',
  'Chester declined despite public buying and strength in other automobile shares. Livermore interpreted the refusal to follow its group as a warning and sold it short before the company’s problems became public. The example shows why favorable conditions elsewhere in an industry do not remove the risk signaled by a particular stock’s contradictory behavior.',
  'Chester’s weakness against other motor stocks precedes its break and the later explanation of insider selling.')
R(H,'Advanced','XVIII',(260,262),
  'How did Livermore limit concentration and realize his profit during the first Tropical Trading campaign?',
  'Livermore judged his existing short position large enough relative to the floating supply and declined to enlarge it during an attempted squeeze. Later, he covered during broad weakness when sellers supplied a suitable market. His account joins two risk controls: limiting concentration before an adverse maneuver and using favorable liquidity to turn gains into cash.',
  'He refuses to exceed 30,000 Tropical shares relative to floating supply and later covers into demoralized selling.')
R(H,'Advanced','XXI',(296,299),
  'What happened when Prentiss insisted on supporting Petroleum Products instead of accepting Livermore’s proposed liquidation?',
  'Livermore found insufficient public demand and expected the general market to weaken. Prentiss rejected selling at obtainable prices and ordered support purchases. The pool consequently retained its original stock, accumulated more, and eventually liquidated at lower prices. The case illustrates how defending a quotation can enlarge the inventory and loss that must ultimately be accepted.',
  'Prentiss overrules advice to sell; support purchases enlarge the pool’s holdings before later lower-price liquidation.')
R(H,'Advanced','XXII',(322,324),
  'Why did Livermore refuse to spend the Consolidated Stove syndicate’s money merely to satisfy holders expecting a price advance?',
  'Livermore recognized that holders had bought extra shares intending to resell them into the advance they expected him to finance. He used the available buying to sell the bank’s block and left the syndicate cash untouched. His explanation treats financing as discretionary capacity for the task, rather than an obligation to become the exit buyer for other participants.',
  'He explains the anticipated dumping, the sale of the bank’s block into tipped demand, and the untouched syndicate cash.')

R(S,'Basic','I',13,
  'Suppose two hypothetical traders risk the same amount, but only one retains substantial savings. How would Livermore assess their exposure?',
  'In this hypothetical comparison, identical commitments do not imply identical vulnerability. Livermore’s reasoning directs attention to the money remaining outside the trade. The trader without reserves risks exhausting all resources, while the other retains financial capacity after a loss. The book supplies the comparison’s principle, not a numerical rule for the appropriate reserve.',
  'Hypothetical application of the contrast between risking all one owns and retaining substantial money outside the wager.')
R(S,'Basic','VII',100,
  'A hypothetical trader plans a large position, but the first small purchase immediately loses money. What does Livermore’s entry discipline imply?',
  'For this hypothetical trader, the initial loss is a reason to withhold the rest of the planned commitment. Livermore treats such a start as at least temporarily wrong and explicitly questions buying more. The desired eventual holding should not override evidence from the first transaction or turn a preliminary error into a full-sized exposure.',
  'Hypothetical application of the example in which a first hundred shares lose and the remainder should not be bought.')
R(S,'Intermediate','VII',94,
  'Suppose a hypothetical trader has built a profitable position and the stock reacts. What should be examined before another addition?',
  'In this hypothetical application, Livermore’s example calls for examining how the stock supports itself during the reaction and how it behaves as the advance resumes. Earlier profits alone do not make an addition automatic. The next commitment depends on fresh evidence from market behavior and the way the order can actually be executed.',
  'Hypothetical application of the pause, reaction, renewed rise, and execution tests in the staged stock-purchase example.')
R(S,'Intermediate','X',140,
  'A hypothetical trader repeatedly pushes a quiet market upward with purchases, but the rise ends whenever buying stops. What risk is developing?',
  'In this hypothetical situation, the trader may be financing the apparent opportunity rather than discovering an independently supported movement. Livermore’s cotton example shows repeated purchases producing temporary rises that quickly disappear. Continuing would expose more capital to forcing the original prediction instead of waiting for evidence that the market itself has changed.',
  'Hypothetical application of repeated cotton purchases that fail to establish a self-sustaining advance.')
R(S,'Intermediate','VIII',(105,107),
  'Suppose a hypothetical short seller expects an eventual crisis but repeated rallies are exhausting the account. What does Livermore’s experience suggest evaluating?',
  'The hypothetical short seller must assess the ability to survive the movement before the predicted crisis. Livermore’s early bearish campaign shows that a correct eventual outlook can coexist with a ruinous present commitment. The relevant question is whether the position has been established and sized in response to actual market evidence, rather than merely to the distant forecast.',
  'Hypothetical application of the premature bearish campaign whose repeated rallies exhaust margin before the expected decline.')
R(S,'Intermediate','XXIII',(333,334),
  'A hypothetical shareholder sees a persistent decline while unnamed insiders promise that a bear squeeze will restore the price. How should the reassurance be assessed?',
  'In this hypothetical case, the reassurance may obstruct an exit rather than explain the continuing decline. Livermore describes insiders selling while attributing weakness to bears and promising punishment for shorts. A shareholder applying his analysis would examine the persistent market evidence and the source’s possible selling interest instead of treating the promised rebound as protection.',
  'Hypothetical application of the account of anonymous reassurances that discourage selling while insider liquidation continues.')
R(S,'Advanced','XXI',297,
  'Suppose a hypothetical pool manager is the only substantial buyer despite repeated efforts to attract the public. What does the Petroleum Products discussion imply?',
  'For this hypothetical manager, continued buying risks accumulating unwanted inventory without creating an adequate exit market. Livermore argues that a pool should not supply all the demand itself when the public refuses to follow. Applying that reasoning means recognizing the failed distribution attempt and considering liquidation rather than equating additional support with risk reduction.',
  'Hypothetical application of Livermore’s objection to being the sole buyer and becoming loaded with unwanted Petroleum Products stock.')
R(S,'Intermediate','XIV',199,
  'A hypothetical trader knows that entering the broker’s office will tempt an early trade with the last available stake. What practical safeguard appears in the book?',
  'In this hypothetical application, the safeguard is to observe where an order cannot readily be placed. Livermore deliberately stayed away from the office that would finance him and watched quotations elsewhere. The arrangement addressed a known temptation before it could consume his limited opportunity to rebuild, linking self-knowledge with the preservation of scarce capital.',
  'Hypothetical application of watching in another office where he could not trade while avoiding the office offering credit.')
R(S,'Basic','XII',176,
  'Suppose a hypothetical trader needs money immediately for a personal expense and identifies no strong market opportunity. How would Livermore evaluate entering anyway?',
  'Livermore’s reasoning classifies this hypothetical commitment as a wager driven by need rather than an adequately supported speculation. The expense demands immediate proceeds, while the market has no obligation to provide them. A willingness to exit after a small movement does not repair the missing basis for entering or establish equal chances of success and failure.',
  'Hypothetical application of his criticism of trades intended to make the market pay a sudden bill.')
R(S,'Intermediate','XII',172,
  'A hypothetical trader wants less total exposure and can sell either a strong profitable holding or a deteriorating losing one. What distinction matters in Livermore’s cotton lesson?',
  'In this hypothetical choice, reducing the total position is not enough if the sale preserves the failed operation. Livermore condemns selling profitable wheat while retaining and expanding losing cotton. Applying the lesson requires identifying which commitment is behaving incorrectly, so that reducing the account also removes the source of its developing risk.',
  'Hypothetical application of selling wheat rather than losing cotton when he feels his commitments are too large.')
R(S,'Advanced','XI',148,
  'Suppose a hypothetical short seller discovers that transport problems prevent ample physical supplies from reaching a controlled market. Why might the bearish supply argument offer little immediate protection?',
  'In this hypothetical situation, supplies elsewhere cannot necessarily be bought where and when the short must be covered. Livermore’s corn problem arose because congested transport restricted deliverable supply while a strong holder controlled demand. The apparent abundance therefore did not remove immediate covering difficulty or the danger of bidding the price upward against the short seller.',
  'Hypothetical application of ample corn in the country being unavailable to the market during transport congestion and Stratton’s corner.')
R(S,'Intermediate','IX',119,
  'A hypothetical trader intends to send a telegraphed exit order through an operator. What operational check is illustrated by Oliver Black’s explanation in the Anaconda episode?',
  'In this hypothetical telegraph-era situation, the check is whether the transmitted instruction matches the order actually given. Black explains that an earlier message error led him to learn telegraphy so he could monitor orders sent in his name. The passage identifies transmission accuracy as a separate concern from deciding correctly to exit.',
  'Hypothetical application of Black’s explanation that he learned telegraphy after a message error to verify transmitted orders.')
R(S,'Advanced','XI',(157,158),
  'Suppose unexpected publicity creates enough demand for a hypothetical large holder to exit profitably. How would Livermore’s July cotton experience frame the decision?',
  'In this hypothetical application, the publicity creates a liquidation opportunity that may not remain available. Livermore sold into the sudden demand generated by the July cotton story because his large position otherwise lacked an adequate market. The relevant issue is whether the available demand can realize the holding, rather than whether the publicity might produce an even higher quotation.',
  'Hypothetical application of seizing newspaper-induced demand to sell the large cotton position without sacrificing most gains.')
R(S,'Advanced','XIII',(185,186),
  'A hypothetical broker offers rebuilding capital but requires all trading to pass through the firm. What additional risk should be considered beyond the loan amount?',
  'The hypothetical arrangement should be examined for dependence and the incentives behind the offer. Williamson wanted Livermore’s reputation to obscure other customers’ selling, and leaving the loan unpaid later made Livermore reluctant to withdraw profits. The risk includes obligations that can compromise future decisions even when the initial financial assistance appears generous.',
  'Hypothetical application of the financing offer’s reputational purpose and the dependence created by leaving the advance unpaid.')
R(S,'Intermediate','III',40,
  'Suppose a hypothetical trader buys solely on another person’s tip and that person becomes unavailable when an exit is needed. What risk does Livermore identify?',
  'In this hypothetical case, the entry decision creates dependence without ensuring access to the corresponding exit judgment. Livermore explains that relying on Smith to say when to buy can also leave the trader needing Smith to say when to sell. The risk becomes acute if the source is away when action is required.',
  'Hypothetical application of Livermore’s example of dependence on Smith’s selling tip when Smith may be away.')
R(S,'Basic','XIV',(209,210),
  'A hypothetical trader wants to release money reserved for the family to finance a comeback. What risk-control arrangement does Livermore describe for resisting that pressure?',
  'Livermore’s account supports a hypothetical arrangement in which the reserved money cannot simply be reclaimed for speculation. He describes trusts that remain intact even if both spouses want to release the funds. The purpose is to make family protection withstand the very pressure that a losing trader’s next apparently attractive opportunity can create.',
  'Hypothetical application of the family trusts that cannot be released for market needs by either spouse.')
R(S,'Advanced','XXII',(314,315),
  'Suppose a hypothetical distribution campaign has wealthy supporters but neither committed cash nor restrictions on their stock sales. Which protections in the Consolidated Stove account are relevant?',
  'In this hypothetical campaign, promises of support leave two distinct exposures: running out of buying funds and having existing holders sell into the operation. Livermore sought actual financing and placed stock in escrow. Those arrangements address resources and competing supply separately; personal wealth or friendly assurances alone do not perform either function.',
  'Hypothetical application of raising campaign cash and placing holders’ shares in escrow to prevent premature unloading.')
R(S,'Intermediate','III',46,
  'A hypothetical trader gives an order based on a fast-moving ticker and receives a much worse fill. What should be reconsidered before repeating the trade?',
  'In this hypothetical case, the trader should reconsider whether the displayed information remains current enough for the intended operation. Livermore’s loss shows that analysis of stale quotations can fail even with competent brokers. Repeating the same order logic without accounting for the delay exposes the account to the same gap between the observed signal and actual execution.',
  'Hypothetical application of the divergence between ticker prices and actual fills during the May ninth panic.')
R(S,'Intermediate','XXIV',339,
  'Suppose a hypothetical company still reports strong earnings, but its business outlook is deteriorating. How should Livermore’s warning affect a safety argument based on present earnings?',
  'In this hypothetical assessment, current earnings cannot by themselves establish that the purchase is protected. Livermore argues that the market anticipates future conditions and asks whether the earnings rate can be maintained. A safety argument must therefore confront the deteriorating outlook rather than assume that yesterday’s or today’s profitability will persist.',
  'Hypothetical application of the need to look beyond current earnings to their prospective maintenance.')
R(S,'Advanced','XVII',(252,254),
  'A hypothetical trader has just closed a losing cotton short, but fresh evidence now shows that rallies have failed. Can reconsidering a short fit Livermore’s risk discipline?',
  'Yes, if this hypothetical new decision rests on changed behavior rather than a demand to win the loss back. Livermore recounts renewed cotton sales after the strong rallies that had defeated him disappeared. He tested the change before enlarging exposure. The previous loss did not settle the new decision, and its recovery was not a reason to ignore contrary evidence.',
  'Hypothetical application of accepting a cotton loss, observing failed rallies, testing a new short, and reassessing without resentment.')

R(P,'Intermediate','III',(39,40),
  'What difference does Livermore identify between imaginary trading success and judgment under actual financial risk?',
  'Imaginary transactions do not expose the trader to the pressure of losing real resources. Livermore uses the contrast to explain why apparent skill without money at stake does not establish practical competence. Actual risk requires carrying out decisions while their consequences can harm the account, including accepting losses when the judgment proves wrong.',
  'Imaginary operators and the duel analogy contrast unthreatened performance with decisions backed by real money.')
R(P,'Advanced','XXIV',340,
  'How does the insider’s put protect the distributing broker differently from the public buyers in Chapter XXIV?',
  'In Livermore’s example, the broker receives calls and a put covering the block to be distributed. The put gives the broker selling protection while commissions and public demand create possible gains. The account describes no equivalent protection for the customers following the recommendation. The arrangement therefore separates the intermediary’s protected position from the exposure accepted by its buyers.',
  'The illustrative insider arrangement combines graduated calls with a put on the entire block and describes the broker as protected by that put.')
R(P,'Advanced','XVIII',(259,263),
  'How does the book distinguish holding through an adverse rally from refusing to recognize that a short thesis has failed?',
  'In the first Tropical Trading campaign, Livermore judged the rallies inconsistent with underlying conditions and retained his position. In the later campaign, genuine support changed the evidence, and he covered and reversed. The contrast makes the character of the buying decisive; his account does not treat either every adverse price move or personal conviction alone as sufficient.',
  'The first campaign tolerates rallies; the later one recognizes changed demand and exits the short.')
R(P,'Advanced','V',71,
  'How does Livermore balance the educational value of losses against the need to preserve money for further learning?',
  'Livermore recognizes that more losses might have forced closer study, yet also notes that they would have left less money for testing improvements. Losing is therefore not an unlimited educational benefit. The trader must retain the practical resources needed to apply lessons, making the capacity to continue part of the value of any supposed tuition.',
  'He weighs the possible stimulus from losing more against lacking money to test changes in his method.')
R(P,'Intermediate','XXIV',(339,340),
  'How can a broker’s commission incentive differ from a trader’s interest in evaluating the future safety of a purchase?',
  'Livermore contrasts the trader’s need to look ahead with the broker’s interest in obtaining commissions now. A brokerage may even promote a stock while executing insiders’ selling orders. The comparison exposes a potential conflict between generating transactions and protecting the customer from an outlook that no longer supports the apparent present bargain.',
  'The opening of Chapter XXIV contrasts forward-looking traders with immediate commissions and promotion alongside insider selling.')
R(P,'Intermediate','V',77,
  'How does Livermore distinguish trying to avoid every small reaction from protecting a profitable position as a bull market ends?',
  'Livermore warns that repeatedly jumping in and out cannot capture every fluctuation and can sacrifice the position in the larger movement. His alternative is to follow the bull market while its conditions hold, then leave when a reversal of general conditions is discerned. Protection therefore depends on evaluating the larger change rather than evading every temporary setback.',
  'He contrasts attempts to capture all fluctuations with holding during a bull market and exiting as its general conditions reverse.')
R(P,'Advanced','XV',(211,212),
  'How does Livermore distinguish unavoidable business hazards from losses associated with unfair dealing?',
  'Livermore accepts that prudent activity involves unforeseen events and ordinary business hazards. He reacts differently to losses produced by broken commitments or unfair conduct despite sound analysis. The distinction broadens risk assessment beyond the correctness of a forecast: a trader must also consider the reliability of the arrangements through which a favorable outcome is expected to be collected.',
  'He accepts unforeseeable normal hazards but objects to unfairness and the failure of supposedly dependable agreements.')
R(P,'Advanced','XX',280,
  'Why is developing a high quoted price different from developing a market that can absorb a large holding?',
  'A high quotation describes the price of transactions at the margin, while marketability concerns the ability to dispose of substantial blocks. Livermore argues that marking a stock upward accomplishes little if the public will not take the stock afterward. A profitable exit depends on distribution and absorbing capacity, rather than on the highest recorded price.',
  'The discussion distinguishes marketability and broad distribution from simply marking stock to a high price.')
R(P,'Advanced','XIX',274,
  'What does the Amalgamated Copper account suggest about the difference between financial resources and liquidation expertise?',
  'Livermore describes Rogers and Rockefeller as wealthy, experienced, and prestigious, yet unable to market their surplus stock without substantial sacrifice. They turned to Keene for specialist assistance. In the account, the ability to own or finance a large holding is distinct from the skill and suitable conditions needed to dispose of it successfully.',
  'Wealthy and experienced sponsors require Keene’s specialized help to distribute their Amalgamated holdings.')
R(P,'Intermediate','IV',54,
  'How does the book contrast a broker’s appearance of legitimacy with the actual handling of customers’ orders?',
  'The bucketing firms described by Livermore used genuine exchange reports from selected transactions to create confidence while other customer orders were not genuinely executed as represented. The existence of authentic paperwork therefore did not establish that every transaction received the same treatment. The risk lies in mistaking a convincing example for reliable handling of the whole account.',
  'Bucketeers execute selected exchange trades and display their reports as camouflage for the business’s other practices.')
R(P,'Advanced','XI',156,
  'How does Livermore distinguish a rising market from one capable of absorbing his entire cotton sale?',
  'The cotton price could rise sharply while the total amount buyers could absorb remained limited. Livermore saw favorable prices and scarce supply but still worried about selling his entire holding. Direction was evidence that his trade was working; it was not evidence that every bale could be liquidated without damaging the profit.',
  'Despite a rising market he separately assesses whether demand can absorb his 140,000-bale holding.')
R(P,'Advanced','XIV',209,
  'How did Livermore weigh immediate debt repayment against retaining operating capital during his recovery?',
  'Livermore says he delayed repayment while favorable markets made his full capital useful, then paid the creditors together after rebuilding. His explanation distinguishes restoring the capacity to operate from distributing money immediately in small installments. This is his retrospective account of that recovery, rather than a general rule that creditors should always wait.',
  'He explains retaining capital during 1915–1916 and repaying his obligations together in early 1917.')
R(P,'Advanced','XXIII',(331,334),
  'How does Livermore compare insiders’ communication while accumulating stock with their communication when distributing it?',
  'Livermore describes insiders withholding favorable information while quietly buying, then allowing enthusiastic reports to circulate after their holdings are established. When conditions deteriorate, quiet selling can accompany reassuring explanations that discourage public exits. The comparison reveals why the publicity available to outsiders need not track either the insiders’ private judgment or their actual exposure.',
  'The illustrative sequence contrasts silence during accumulation, later bullish publicity, and reassurance while insiders sell deteriorating holdings.')
R(P,'Advanced','XX',(284,285),
  'Why does buying to cover previously sold stock create a different inventory risk from buying additional long stock in Livermore’s distribution account?',
  'In the historical operation Livermore describes, covering reduces an existing short commitment rather than enlarging the unsold long inventory. His earlier sales are backed by calls, so later support buying can close those sales without adding an equivalent disposal burden. The distinction depends on those specific arrangements and does not make ordinary short selling riskless.',
  'His support purchases cover earlier sales against calls, avoiding an increase in stock that must later be distributed.')
R(P,'Advanced','XV',218,
  'What is the risk-management distinction between ordinary surprises and the previously unimagined hazards emphasized after the coffee episode?',
  'Livermore’s distinction concerns the limits of what experience has prepared a trader to anticipate. Some surprises belong to familiar categories, while the coffee intervention confronted him with a hazard he says prior experience had given him no reason to expect. The lesson is to retain uncertainty about outcomes even when known risks appear thoroughly considered.',
  'He adds the unexpectable to the unexpected after coffee and warns that complete speculative certainty is impossible.')

R(M,'Basic','IV',(64,65),
  'What corrective lesson does Livermore draw from distinguishing why his different early stakes were lost?',
  'Livermore separates losses from trading without favorable conditions from the stake lost through delayed quotations and violent price changes. Identifying different causes matters because the same remedy cannot address every failure. His account treats knowing what must be avoided as the beginning of improved speculation, rather than treating all losses as proof that the market is unbeatable.',
  'He distinguishes out-of-season gambling from the May ninth execution failure and emphasizes learning what not to do.')
R(M,'Intermediate','II',26,
  'What mistaken assumption caused Livermore to transfer a successful bucket-shop method poorly into actual exchange trading?',
  'He assumed that a signal based on the printed quotation retained the same practical meaning when actual orders had to reach the exchange. In exchange trading, the market could already have moved and his own sale could depress the price further. The lesson is to examine the execution conditions that made the earlier apparent advantage possible.',
  'The narrator explains delayed exchange fills and own-order impact as differences his old fluctuation method ignored.')
R(M,'Intermediate','V',(68,69),
  'What warning does the mathematical chart trader’s wartime failure provide about reliance on historical regularities?',
  'Livermore recounts a trader whose detailed historical calculations worked until the World War disrupted the precedents on which they depended. He does not deny that charts can help an informed reader. The mistake was treating their patterns as a complete account of speculation and continuing to rely on them when conditions changed decisively.',
  'Charts may help, but a mathematician and followers reportedly lose heavily when war overturns their precedents.')
R(M,'Intermediate','XVII',(251,252),
  'How did neglecting a losing cotton short while concentrating on successful stock trades increase Livermore’s loss?',
  'Livermore repeatedly postponed covering cotton while the profitable stock operation occupied his attention. Small reactions were followed by stronger rallies, yet he continued waiting for a better exit. By the time he addressed the trade directly, the loss had grown greatly. The lesson is that success elsewhere does not suspend the need to monitor an adverse commitment.',
  'Attention to profitable stocks delays action on a cotton short whose loss grows from $250,000 to about a million.')
R(M,'Advanced','XXI',299,
  'What error lay behind Prentiss’s belief that a skilled manipulator could rescue Petroleum Products regardless of the general market?',
  'Prentiss treated manipulation as though it could overcome unfavorable conditions by determination and resources alone. Livermore argues that even Keene’s major success depended chiefly on a receptive market and public. Expecting skill to remove those constraints encouraged resistance to liquidation and left the pool with a worse eventual exit.',
  'He rejects the belief that manipulators can do anything and explains the dependence of Keene’s success on favorable conditions.')
R(M,'Intermediate','X',145,
  'What did Roberts’s repeated abandonment of stop protection reveal about preserving gains after a successful run?',
  'In the old trader’s story, Roberts made substantial gains using a disciplined method but then let losses run. A later successful short campaign again produced profits without a protective stop, and his funds disappeared once more. The mistake was treating recent success as permission to discard the constraint that had limited his downside.',
  'Roberts abandons the earlier discipline, loses his stake, then repeats the failure after a profitable short campaign.')
R(M,'Intermediate','XIV',194,
  'Why did continued access to credit worsen rather than solve Livermore’s difficulties during the lean years?',
  'Credit allowed Livermore to keep trying to force opportunities from markets he describes as unsuitable. Because the borrowing did not create better opportunities, repeated trading increased his indebtedness instead of rebuilding a stake. The lesson concerns the difference between being permitted to trade and having a defensible reason to risk more resources.',
  'Friendly brokers extend credit as unsuitable markets and continued trading increase his debts beyond a million dollars.')
R(M,'Intermediate','XVI',(225,226),
  'What implementation weakness does Mrs. Livermore’s Borneo Tin account expose in a verbally stated maximum loss?',
  'Mrs. Livermore stated a maximum loss, but the manager later said he had waited to consult her rather than sell. Her intended boundary therefore did not function as an automatically enforced exit. The narrative illustrates why expressing a limit and having it carried out are different, without establishing that any exit arrangement can guarantee a precise execution price.',
  'Her $500 maximum-loss instruction is followed by the manager’s explanation that he delayed selling to consult her.')
R(M,'Intermediate','XV',219,
  'What mistake can follow from accepting a bear-raid explanation for a sharply falling stock?',
  'Livermore calls this an explanation that can discourage a sensible sale by suggesting the price must rebound once the alleged raider stops. A holder may retain a deteriorating position because the explanation replaces the warning conveyed by the decline. The lesson is to assess the stock’s behavior rather than let an unsupported story cancel it.',
  'His discussion of inverted tips explains how blaming a raid can prevent selling on an otherwise meaningful break.')
R(M,'Advanced','XXII',(308,310),
  'Which risk errors in the original Consolidated Stove promotion made its subsequent financing position fragile?',
  'The promoters assumed the boom would last and mistook an oversubscribed offering for unlimited continuing demand. By underallotting, they also missed the supportive position Livermore says full allotment could have created. When demand weakened, they had to defend a price close to the bank’s collateral advance, linking a failed distribution to pressure on the loan.',
  'Overestimated demand, underallotment, absent initial support, and a later $37 price against $35-per-share bank lending create fragility.')
R(M,'Basic','XXI',303,
  'Why can a public buyer who avoids purchasing at the final top still lose the gains of a boom?',
  'Livermore observes that avoiding the last purchase is insufficient if earlier profits are never realized. As rising prices change expectations, holders may abandon the idea that the advance has a limit and retain their shares too long. Their apparent gains remain on paper and are exposed to the reversal that follows.',
  'He says outsiders may avoid buying at the top yet fail to take profits, leaving boom gains unrealized.')
R(M,'Intermediate','XXIII',(335,336),
  'What risk lesson does the New Haven account draw from investors’ trust in a prestigious dividend-paying railroad?',
  'Livermore describes investors retaining New Haven despite a prolonged decline because its reputation, dividends, and insider reassurances suggested safety. Meanwhile, insiders understood the deterioration and sold. The lesson is that an established reputation cannot substitute for reassessment when the market and the business cease to support the confidence attached to a once-respected holding.',
  'New Haven’s prestige and continued dividends encourage public retention while informed insiders sell into the deterioration.')
R(M,'Intermediate','XIV',(203,204),
  'What exposure mistake would result from remaining loyal to former bull-market leaders after they stopped recovering?',
  'Livermore treats the leaders’ failure to recover as evidence that their individual advances had ended even while other shares still rose. Retaining them merely because they previously produced profits would disregard a new warning. His response was to change those particular positions without requiring the whole market to collapse first.',
  'He identifies former leaders that fail to recover, sells them, and treats still-rising leaders differently.')
R(M,'Intermediate','XVII',250,
  'What mistaken safety argument attracted buyers to Guiana Gold as its price fell?',
  'Buyers treated the lower price relative to earlier quotations, together with continuing dividends, as evidence of a bargain. Livermore instead observed weakness and the absence of supporting insider buying before the disappointing mine information became public. The mistake was assuming that a discount to the recent price established value despite contradictory market behavior.',
  'Public buyers regard Guiana as cheap below its prior prices while dividends continue; the later barren-rock news explains earlier weakness.')
R(M,'Basic','XXII',325,
  'What lesson does the dressmaker’s Consolidated Stove purchase offer about relying on a famous trader’s reputation?',
  'The dressmaker’s household bought because it was told Livermore would raise Consolidated Stove and had heard he was consistently successful. Livermore presents the resulting concern as one reason he avoids giving tips. The mistake is treating a reported intention and reputation as protection, without establishing the trader’s actual plans or a defensible basis for the buyer’s own commitment.',
  'The dressmaker reports buying on a tip about Livermore’s expected price support; he objects to such misleading use of his reputation.')

def normalized(text):
    return ' '.join(re.findall(r'[a-z0-9]+', text.lower()))

def similarity_screen(items):
    """Lexical screens complement, but do not replace, the semantic review."""
    import math
    stop = set(('a an the of and in on to for with from how what why does do did is are '
        'was were can could should would that this it its his as at by about into than '
        'their which when more not be have has if all after hypothetical livermore '
        'livermores trader traders book risk risks chapter account compare distinguish').split())
    def terms(s):
        return Counter(w for w in re.findall('[a-z]+', s.lower().replace('’', '')) if w not in stop)
    def vectors(field):
        counts = [terms(r[field]) for r in items]
        df = Counter(w for c in counts for w in c)
        return [{w:(1+math.log(n))*math.log(1+len(items)/df[w]) for w,n in c.items()} for c in counts]
    def cosine(a,b):
        return sum(v*b.get(w,0) for w,v in a.items()) / math.sqrt(sum(v*v for v in a.values()) * sum(v*v for v in b.values()))
    qv, av = vectors('questions'), vectors('answers')
    scores = []
    for i,j in combinations(range(len(items)),2):
        seq = SequenceMatcher(None, normalized(items[i]['questions']), normalized(items[j]['questions'])).ratio()
        qcos, acos = cosine(qv[i],qv[j]), cosine(av[i],av[j])
        scores.append(dict(ids=[items[i]['question_id'],items[j]['question_id']],
            question_cosine=round(qcos,4), answer_cosine=round(acos,4), question_sequence=round(seq,4)))
    flagged = [p for p in scores if p['question_cosine'] >= .26 or p['question_sequence'] >= .66 or p['answer_cosine'] >= .55]
    return flagged, sorted(scores,key=lambda p:p['question_cosine'],reverse=True)[:15]

def generate():
    expected = {C:25,E:25,H:20,S:20,P:15,M:15}
    assert len(rows) == 120
    assert Counter(r['kind'] for r in rows) == expected
    assert set(r['chapter'] for r in rows) == set(ROMANS)
    assert len({normalized(r['questions']) for r in rows}) == 120
    assert len({normalized(r['answers']) for r in rows}) == 120
    for r in rows:
        assert 30 <= len(r['answers'].split()) <= 80, r['question_id']
        assert re.search(r'\(Chapter [IVX]+, p(?:p)?\. \d+(?:–\d+)?\)$',r['answers'])
        assert r['questions'].endswith('?')
        assert '\n' not in r['questions'] and '\n' not in r['answers']
        assert not re.match(r'^\d+[.)]',r['questions'])
        if r['kind'] == S:
            assert 'hypothetical' in r['questions'].lower()
            assert 'hypothetical' in r['answers'].lower()
            assert r['source_summary'].startswith('Hypothetical application')
    for ch, page in zip(ROMANS, STARTS):
        assert PAGES[page-1]['text'].strip().splitlines()[0].strip() == ch

    main_path = OUT / 'Livermore_RiskManagement_QA.csv'
    ref_path = OUT / 'Livermore_RiskManagement_References.csv'
    fields = ['questions','answers','labels']
    with main_path.open('w', encoding='utf-8', newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\r\n',extrasaction='ignore')
        w.writeheader();w.writerows(rows)
    refs=[]
    for r in rows:
        nums=r['pages']
        page_range=str(nums[0]) if len(nums)==1 else f'{nums[0]}–{nums[-1]}'
        printed=('Printed p. ' if len(nums)==1 else 'Printed pp. ')+page_range+'. '
        refs.append(dict(question_id=r['question_id'],question=r['questions'],chapter=r['chapter'],
            pdf_page=page_range,source_summary=printed+r['source_summary']))
    ref_fields=['question_id','question','chapter','pdf_page','source_summary']
    with ref_path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=ref_fields,lineterminator='\r\n')
        w.writeheader();w.writerows(refs)

    # Validate the actual deliverables after serializing, including all escaped fields.
    for path, schema, expected_rows in [(main_path,fields,rows),(ref_path,ref_fields,refs)]:
        raw=path.read_bytes();raw.decode('utf-8',errors='strict')
        assert not raw.startswith(b'\xef\xbb\xbf')
        with path.open(encoding='utf-8',newline='') as f:
            parsed=list(csv.reader(f,strict=True))
        assert parsed[0] == schema and len(parsed) == 121
        assert all(len(row)==len(schema) for row in parsed)
        assert parsed[1:] == [[str(r[k]) for k in schema] for r in expected_rows]
    assert all(r['labels']=='Risk Management' for r in rows)
    assert all(a['questions']==b['question'] for a,b in zip(rows,refs))
    flagged,top=similarity_screen(rows)
    counts=Counter(r['chapter'] for r in rows)
    levels=Counter(r['level'] for r in rows)
    unique_pages=sorted({p for r in rows for p in r['pages']})
    lengths=[len(r['answers'].split()) for r in rows]
    metadata=dict(
        source_title='Reminiscences of a Stock Operator',author='Edwin Lefèvre',edition=2008,
        source_file=str(BOOK),source_sha256=hashlib.sha256(BOOK.read_bytes()).hexdigest(),
        source_pdf_pages=len(PAGES),project_subject='Jesse Livermore',attribution='The dataset uses Livermore for the trader in Edwin Lefèvre’s fictionalized account. Historical details are attributed to the book.',
        generation_method='Full-book extraction and chapter/page risk screening, complete cited-page review, source-grounded authoring and manual revision; Python serialization and validation',
        external_sources_used=False,rows=120,label='Risk Management',encoding='UTF-8 without BOM',
        question_types=expected,difficulty=dict(levels),chapter_coverage={ch:counts[ch] for ch in ROMANS},
        unique_cited_pages=len(unique_pages),printed_pages_equal_one_based_pdf_pages=True,
        answer_words_including_citations=dict(min=min(lengths),max=max(lengths),mean=round(sum(lengths)/len(lengths),2)),
        exact_duplicate_questions=0,exact_duplicate_answers=0,
        similarity_method='Stopword-filtered TF-IDF unigram cosine plus normalized SequenceMatcher; qualitative intent review',
        similarity_thresholds=dict(question_cosine=.26,question_sequence=.66,answer_cosine=.55),
        similarity_flags_for_manual_review=flagged,most_similar_questions=top,
        automated_checks='passed',
        question_metadata=[dict(question_id=r['question_id'],question_type=r['kind'],difficulty=r['level'],chapter=r['chapter'],pdf_pages=r['pages']) for r in rows],
        outputs={p.name:dict(bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in [main_path,ref_path]})
    (OUT/'Livermore_RiskManagement_Validation.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:metadata[k] for k in ['rows','question_types','difficulty','chapter_coverage','unique_cited_pages','answer_words_including_citations','similarity_flags_for_manual_review','automated_checks']},ensure_ascii=False,indent=2))
    return metadata

if __name__ == '__main__':
    generate()
