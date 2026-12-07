from check import *
def fix(i,p=None,k=None,q=None,a=None,s=None):
 for j,x in enumerate([p,k,q,a,s],1):
  if x:rows[i-1][j]=x
def sub(i,x,y):
 r=rows[i-1];assert any(x in v for v in r),(i,x)
 rows[i-1]=[v.replace(x,y) for v in r]
fix(4,'155','cover')
fix(11,k='diagnosis')
fix(14,'113','recovery')
fix(16,'77','general conditions')
fix(19,'291-292','bought back')
fix(20,'77')
fix(22,'324','Bargain hunters',a='A decline can attract buyers who remember higher quotations and consider the new price cheap. In the Consolidated Stove account, Livermore sold the pool’s shares to bargain hunters because an attempt to lift the price first would have attracted competing sellers.')
fix(23,'19-20')
fix(25,'156-158')
sub(25,'a World story','a story in the newspaper The World')
fix(28,'285-286','manipulation')
sub(30,'waiting through the rebound and looking for evidence that recovery has failed','watching whether buyers can produce a rally after a setback')
sub(30,'and the subsequent rally provided a new test','and the advice that follows calls for watching whether a rally develops')
fix(31,'76-77')
fix(35,'120-121','rally','Why could renewed bullish talk coincide with a good time to resume short selling?','In the account of the rally that included Anaconda, public opinion was turning optimistic just as Livermore judged the recovery exhausted. A change in sentiment could lag the price movement. Weakening action gave the earlier bearish view renewed practical importance.','Optimistic talk persisted when the rally appeared spent and short sales resumed.')
fix(39,'115-117')
fix(45,'137-138','rectify')
fix(49,'139')
fix(51,'140')
fix(52,'156','Liverpool','How did Livermore distinguish independent confirmation of cotton strength from the effect of personal buying?','Livermore’s own purchases could explain some of the strength in New York cotton. Liverpool then advanced more than was needed to match New York’s rise. Since Livermore had done no buying there to cause that response, the second market supplied independent confirmation.','The larger than expected Liverpool move supported the upward interpretation without direct buying by the trader.')
fix(59,'141')
fix(61,'200-201')
fix(63,'156','panic','Suppose cotton closes strongly and a second market confirms the rise. Is that enough to sell an unusually large holding at once?','Even with confirmation of an advance, a large holder might still need to wait for enough buying to absorb the contracts. In Livermore’s July cotton example, strength abroad supported the direction, but urgent buying by shorts had yet to appear.','The Liverpool opening confirmed strength before there was evidence of a rush to cover.')
fix(65,'141','opened')
fix(66,'118','310')
fix(69,'94-95','four thousand')
fix(72,q='What warning does the book draw from Hollow Tube’s behavior before its dividend news?',a='Livermore illustrates an early warning with Hollow Tube, which fell while the rest of the market rallied. The divergence suggested unusual weakness in the stock. Only later did the directors announce that they would skip the dividend, explaining the earlier price behavior.')
fix(76,'242-243')
fix(78,'243','Utah','Why did Livermore tolerate disappointing action in Utah Copper longer than the tape warranted?','In the Utah Copper account, confidence in the copper business and the wider bull market encouraged Livermore to retain a disappointing holding. Giving those general expectations too much weight delayed an exit even though the stock had already discouraged further purchases.','The retrospective explains why a bullish industry view delayed the sale of an unresponsive stock.')
fix(81,'156','last ten minutes','Why did Livermore wait until late on Saturday to add to July cotton?','In the July cotton narrative, Livermore wanted to discover how many contracts were still available. Late on Saturday, traders were often short and had little time left before the close. Buying then tested the remaining supply when a strong close would put particular pressure on those sellers.','Four late orders tested available supply just before the trading week ended.')
fix(82,'260','floating supply')
fix(84,'205')
fix(85,s='The distinction between an upward outlook and a premature entry leads into a cotton example of withdrawing after a loss.')
fix(86,'94')
fix(91,'199-201')
fix(94,'187','London','How did Williamson interrupt Livermore’s bearish trade in Chesapeake and Atlantic?','In the narrative, Williamson reported covering Livermore’s short in London and buying for a rise. Livermore accepted a request to postpone further short selling despite bearish evidence from the tape. Personal obligation gave the broker control over the timing of a possible return.','Williamson reversed the existing position and asked for a delay before any fresh short sale.')
fix(97,'40',q='How does relying on a tip for entry differ from using independent judgment throughout a trade?')
fix(100,'240-241')
fix(102,'258-259')
fix(103,'252-253',a='In the Hot Springs account, repeated new highs prompted Livermore to cover a losing cotton short. The next day cotton fell and failed to rebound as it had before. The missing rally gave Livermore fresh grounds to sell short despite the recent loss.',s='A decline without the customary recovery changed the interpretation immediately after covering.')
fix(109,q='Why did Cammack accumulate St. Paul while selling other stocks short?')
fix(110,'216','maximum price')
fix(111,'317-319')
sub(111,'in Stove','in Consolidated Stove')
sub(111,'the Stove narrative','the Consolidated Stove narrative')
sub(111,'held by the bank','held by the bank as collateral')
fix(115,'140')
fix(117,'176','immediate profit','How can trying to pay for a particular purchase distort entry timing?','Livermore describes traders who want the market to pay for a personal purchase. The need for an immediate profit can draw a trader into a position before conditions justify entry. The amount needed and the urgency of the expense say little about the next market move.','The discussion of personal expenses links the demand for immediate profits to trading on hope.')
fix(118,'295-299')
fix(119,'309-310','oversubscribed','What opportunity did the Consolidated Stove organizers miss when subscriptions exceeded the offering?','Livermore argues that the organizers could have filled the excess subscriptions while demand was strong. Selling more shares then would have created a short position that could be covered during later weakness, supporting the market just when new public buying dried up.','The proposed full allotment was a missed alternative. Subsequent weakness explains the value of having room to buy back shares.')

fix(6,'108-109')
fix(14,q='Why might Livermore cover a short yet decline to buy for the rebound?')
fix(21,a='In the Anaconda account, Livermore wanted to sell as soon as the advance failed. Bids were already falling below the price on the tape. A minimum selling price of 300 would have prevented the sale when getting out mattered most.')
fix(29,a='In an anecdote recounted by Livermore, Pat Hearne placed a sell order to close the trade on a setback and raised the exit level as the price advanced. The order limited the wait for recovery. The particular distance belonged to Hearne’s method.')
fix(34,'339','earnings','Why might current earnings be a poor guide to how long a stock can keep rising?','A strong earnings report describes business already done. Livermore asks whether conditions ahead can sustain that earning power. If future prospects weaken, a trader relying on the latest reported profit could stay bullish after the grounds for continued buying have deteriorated.','The discussion of broker advice asks whether today’s earnings can be sustained.')
fix(32,'283','floor traders','What role do floor traders play in the early stages of a public buying trend?','In Livermore’s account of organized advances, active trading attracts professionals on the exchange floor. Their participation can draw in the wider public. This sequence matters to an operator waiting for enough outside demand to begin selling a large holding.','Professional interest in activity can precede broader public buying.')
fix(50,'342-343','explanations','Imagine a long advance gives way to persistent declines and small rallies. Must a seller wait for insiders to explain the change?','A seller could act once sustained declines and weak rallies indicate that the easier direction has turned downward. Livermore observes that informed holders may have reasons to withhold an explanation. Waiting for their account could make the exit considerably later.','A changed price pattern can justify action while informed participants remain silent.')
fix(51,q='Suppose cotton rises during a trader’s purchases and slips whenever buying stops. Has the market confirmed an upward trend?')
fix(53,q='Can a trader use the line of least resistance to anticipate the timing of news as well as market direction?')
fix(58,'141',a='At $1.14, wheat was still inside its familiar trading range. A move above $1.20 would show that buyers had overcome the selling near the upper boundary. Livermore was willing to pay more for that evidence of direction.')
fix(65,a='Livermore decided in advance to buy wheat once it crossed $1.20. Wheat opened at $1.20½, already beyond the boundary, and Livermore bought. The example distinguishes the condition for taking action from the price available when trading resumes.')
fix(66,q='Why would waiting for 310 have been a mistake once Anaconda began to fade?',a='When Anaconda began to fade, Livermore expected a sound advance to have carried the stock straight to 310. Waiting for that price despite the setback would have ignored the failed test. Livermore chose 301 as the point to abandon the trade.')
fix(68,'26','order','How can the size of a sell order affect whether a short-lived decline is still worth trading?','A large sale can push the execution price down while the order is being filled. Livermore explains that when the expected decline is small, the selling itself may consume much of the opportunity that appeared available on the tape.','The Sugar illustration allows for the trader’s own sale depressing the price.')
fix(71,'95-99')
fix(76,'241-243',k='Utah')
fix(79,'99',a='Livermore waits for the first commitment to show a profit before adding. A favorable move gives some evidence that the entry was timely. If the first purchase shows a loss, the trader has reason to question the trade before buying more.')
fix(83,'240-241','Steel','Why did Livermore add to United States Steel while leaving the Utah Copper position small?','The book describes purchases of both stocks under favorable industry expectations. Steel then behaved as Livermore expected and justified successive additions. Utah Copper disappointed from the start, so Livermore kept only the original amount. Each stock had to justify its own increase.','The initial comparison explains why only Steel grew into a much larger holding.')
fix(89,a='Opportunities arrive irregularly. Livermore describes the temptation to earn something every day as though speculation paid wages. Staying out when conditions offer little advantage lets the trader wait for a reason to enter.')
fix(94,q='Why did Livermore postpone another short sale of Chesapeake and Atlantic?')
fix(97,a='A tip may suggest when to enter while leaving the recipient dependent on someone else for the exit. Livermore imagines a tipster named Smith going on holiday just when selling becomes necessary. Independent judgment lets the trader respond as conditions change.')
fix(104,a='In a later Tropical Trading episode, the price rose despite selling by Livermore and others. Buyers kept absorbing the shares. Livermore covered at 153 and went long at 156 even though the general market still looked bearish.')
fix(109,'152-153')
fix(112,a='Livermore expected reduced imports to deplete the coffee surplus, but the first contracts expired before the expected rise developed. In the account, Livermore took a loss and bought again. The supply argument survived even though the first choice of delivery period proved premature.')
fix(116,'171-172',a='In the cotton episode involving Percy Thomas, Livermore wanted to reduce total commitments and sold profitable wheat while keeping losing cotton. Livermore later judged that choice backward. The pressure to reduce exposure had prompted the sale of the position still behaving well.',s='The decision to lighten commitments led to selling wheat while retaining the losing cotton position.')
fix(43,a='The line of least resistance is the direction in which prices move most easily. Livermore watches how prices respond to buying and selling. When one side consistently meets less opposition, the trader has a reason to favor that direction.')
fix(55,'137')
fix(62,'137')
fix(54,'137')
fix(79,k='profit')
fix(87,k='lower level')
fix(96,q='Suppose a war disrupts a price pattern that has worked for years. Why might a trader postpone the next trade?',a='An exceptional disturbance could invalidate the historical pattern behind a planned trade. The book describes a mathematical approach disrupted by war. Under similar conditions, a trader might wait to see how prices behave before relying on the old pattern again.')

fix(71,'95-98')
fix(29,'144-145',a='In an anecdote recounted by Livermore, Pat Hearne placed a stop order one point below the latest purchase and raised the stop as the price advanced. A sufficient setback ended the trade automatically. That particular distance belonged to Hearne’s method.')
fix(65,a='Livermore decided to buy wheat once it crossed $1.20. Wheat opened half a cent above that boundary, and Livermore bought. The example distinguishes the condition for taking action from the price available when trading resumes.')
fix(114,q='How could Livermore anticipate both a crash and a recovery on May 9, 1901, yet lose the trading stake?',a='In the May 9, 1901 account, the ticker lagged far behind the exchange. Livermore sold after much of the fall had occurred and bought back after prices had recovered substantially. Both orders came too late to capture the moves Livermore had anticipated.')
fix(16,a='Livermore holds through ordinary fluctuations while the main movement continues. Signs that the general conditions supporting the trend are beginning to reverse give a reason to close. In a bull market, that can mean selling before the decline is fully established.')
fix(27,q='Imagine a trader who has sold corn short and now faces a shortage of available contracts. When might quick covering make sense?')
fix(64,'94')
fix(80,q='Why open with only part of an intended position?')
fix(39,q='Suppose credit conditions look bearish but stocks begin a vigorous rally. Must a buyer wait for a new bull market?')
fix(66,q='Why would waiting for 310 have been a mistake once Anaconda began to fade?')
fix(56,a='Follow-through means further movement in the expected direction after a price crossing. In the Anaconda account, Livermore expected a prompt additional rise above 300. Both the speed and the extent of the advance mattered when deciding whether to stay long.')
fix(52,a='Livermore’s purchases could explain some of the strength in New York cotton. Liverpool then advanced more than was needed to match New York’s rise. Livermore had played no part in that move, so the second market supplied independent confirmation.')
fix(100,q='How can a seemingly sudden decision to sell reflect earlier warnings?')
fix(84,q='What persuaded Livermore to double the short positions in 1916?')
fix(13,a='A prospective buyer would need to consider when an active market might develop. Livermore’s discussion of Imperial Steel shows how a seemingly attractive purchase can tie up money for a long period when few buyers are available for a later sale.')
fix(34,s='The discussion of broker advice asks whether current earning power can persist six to nine months ahead.')
fix(94,s='Williamson reversed the existing position and requested a delay. Gratitude explains why Livermore agreed.')
fix(97,k='Smith')
fix(116,s='Livermore sold profitable wheat while retaining losing cotton when the combined commitments seemed excessive.')
fix(120,a='In the Borneo Tin account, Livermore sold at 120. The pool eventually pushed the price to 150, but the broader bull market had faded by then. Waiting for a higher price left the pool trying to sell its remaining shares during the decline.')
fix(41,k='public')
fix(113,a='The book describes an unusually strong impulse that led Livermore to sell Union Pacific short before news of the earthquake. The account supplies no repeatable sign for forecasting such an event. A well-timed sale in one episode cannot establish a dependable entry signal.')

details="""1 Livermore describes becoming bullish after studying conditions and warns that owning shares can lead people to reason backward.
2 The notebook pairs a prediction for a coming session with the actual movement, allowing the young trader to check the timing of a pattern.
3 Livermore allows buying at high prices and selling at low ones. Subsequent action determines whether the commitment should grow.
4 July cotton attracted widespread short selling even though little time remained to buy back the contracts. That imbalance drew Livermore to the buying side.
5 A proposed joint purchase of Burlington prompted Livermore to consult the notebook for evidence that a rise was due.
6 Installment terms on railway subscriptions signaled unusual competition for cash. Livermore saw a reason to sell immediately despite Harding’s concern about rallies.
7 Tropical Trading rose in a weakening market. Livermore suspected insider support and began selling short, then checked the company’s prospects.
8 After observing Union Pacific for a couple of days, Livermore interpreted the orderly buying as accumulation and started purchasing around 160.
9 Reading held firm while other stocks weakened. Livermore expected tighter credit to undermine the pool’s ability to carry stock.
10 Freight delays threatened to concentrate two wheat supplies in the same period. Trial sales tested whether weak buying already justified a short.
12 Livermore held Northern Pacific long against other shorts because its tape still indicated an advance.
13 Imperial Steel appeared valuable, yet its inactive market made the time needed to realize that value a separate consideration.
14 Livermore judged that the decline had already reflected immediate conditions. An expected recovery justified taking profits but looked insufficient for a long trade.
15 Livermore bought on Borneo Tin’s debut and later chose the active issue for a short sale when general conditions looked unfavorable.
18 An operator with a large line watches for enough buying power to sell. Waiting for a preferred quotation can sacrifice that opportunity.
19 Livermore supplied traders with Imperial Steel during the rise and repurchased shares when disappointed buyers sold.
22 After the recent peak in Consolidated Stove, lower quotations attracted enough bargain hunters to absorb the pool’s holdings.
24 With bids vanishing even in Union Pacific, Livermore feared an exchange closure and began buying before receiving the banker’s appeal.
25 A newspaper report of a supposed July cotton corner brought enough demand for Livermore to sell the large holding soon after the opening.
26 Livermore recalls taking a small profit, waiting unsuccessfully for a dip and watching the stock climb further.
27 When the sudden flow of corn sales ended, Livermore bought back the balance at market despite the price impact.
30 The peace-related break allowed large purchases to cover shorts. The subsequent discussion places a fresh sale after a setback that fails to draw a rally.
31 Livermore credits holding through the main movement with the substantial gains and describes the cost of trying to capture each fluctuation.
33 Former leaders fell back and failed to regain their highs while other groups advanced. Livermore began preparing for a broader decline.
36 A bull market helped Keene distribute Amalgamated Copper. Public purchases continued even after the insiders’ block had been sold.
37 Livermore began shorting former favorites while other stocks still justified purchases. A wider decline came later.
41 Insiders can hold through prosperity and begin selling while favorable publicity continues. Public buying can therefore arrive late.
42 Livermore argues that genuinely cheap shares should attract informed buying unless financial conditions prevent it. Persistent weakness challenges a simple raid explanation.
43 Livermore describes prices moving more readily in the direction that encounters less opposition. Tape reading seeks to identify that direction in time to act.
44 The illustration places effective buyers near 120 and sellers near 130. Neither side has established a sustained advantage inside those bounds.
49 Livermore was short when Germany’s submarine announcement arrived unexpectedly and used the resulting opportunity to cover that day.
54 Repeated turns near the boundaries catch traders who chase each fluctuation before the range gives way.
56 Livermore expected Anaconda to move promptly through 300. The stock’s hesitation called the premise of the purchase into question.
58 Livermore declined to recommend wheat at $1.14 inside its range. Crossing $1.20 indicated that the old ceiling had given way.
59 The wheat purchase followed the crossing. Only afterward could Livermore explain the role of European demand and reduced available supply.
61 Livermore anticipated a crossing of par and obtained the first Bethlehem shares at 98 to 99 after watching the approach.
62 In the range example, sellers eventually overwhelming buyers at 120 would clear the way for a downward movement.
64 The stock illustration waits for a setback and renewed buying before placing a larger order during the recovery.
65 Wheat opened half a cent above the selected boundary. Livermore could respond to the crossing even though the opening skipped the exact level.
66 After the rebound faded, Livermore selected 301 as the exit because a convincing advance should already have been heading directly toward 310.
70 Chester Motors weakened despite favorable circumstances. The explanation arrived after the break, making the earlier price warning relevant to timing.
71 White sold twice to test demand. Continued strength led to a purchase large enough to cover and leave a long position.
72 Hollow Tube fell three points against a rally. The subsequent dividend omission explained why waiting for public news could delay action.
73 An arranged transaction produced a sharp rise that disappeared when buying stopped. Apparent activity can overstate genuine interest.
75 A bucket-shop customer could act on a displayed price. Actual exchange orders could reach a market that had already moved.
76 Selling a large Steel position proved easier than selling a smaller Utah Copper holding. The latter sale drove its price down five points.
79 The second commitment is conditional on a profit in the first. Livermore calls for observation between transactions.
80 The fractional entry and staged cotton purchases illustrate how a trader can wait for evidence before committing the full amount.
82 Livermore judged the existing Tropical Trading short large enough relative to the shares in circulation and resisted increasing it during the rally.
84 A broad fall coincided with gains of at least four points in each of twelve shorts. Livermore doubled the commitment at that stage.
86 Livermore proposes selling a thousand shares as a test if a much larger purchase fills too easily at one price.
90 Partridge declines to sell Climax Motors for an expected dip because a continued bull market could make the position hard to replace.
91 With a limited opportunity to restart, Livermore stayed away from the office to avoid using the available purchase before Bethlehem approached par.
93 Expected pressure around the bank statement favored a short trade. Livermore closed before the usual final minutes of covering.
99 Livermore advises allowing a setback to occur and watching for the absence of a rally before selling.
100 The discussion of sudden impulses suggests that several individually inconclusive warnings may combine before the trader consciously identifies them.
101 Weakness and missing insider buying appeared while Guiana Gold still paid dividends. Reports of barren rock later explained the earlier selling.
102 The rally in Tropical Trading appeared designed to squeeze shorts. Livermore judged that the original bearish conditions persisted.
104 In a later operation, buying absorbed sales by several participants. Livermore first covered at 153 and then bought for a rise at 156.
105 The New Haven example describes reassuring impressions while informed holders continued selling through a long decline.
106 The Intervale Oil pool sold near 50 and blamed the subsequent weakness on outside selling. Holders waited for a recovery on a misleading premise.
107 Harding’s warning prompted a reversal. New highs around the dividend news then persuaded Livermore to abandon the short and buy again.
108 Livermore attributes the delayed sale and loss of part of the paper gain to assuming insiders would act as Livermore would.
109 When Rockefeller’s supply ended, Cammack sold the accumulated St. Paul block to help existing short positions elsewhere.
110 A ceiling on raw coffee prices and a deadline for closing outstanding contracts restricted how long holders could wait.
111 A surprising advance allowed Livermore to begin selling bank collateral. The explanation for the sudden buying arrived after sales were underway.
112 The first coffee contracts expired after months of inactivity. Livermore accepted a loss and renewed the commitment because the supply outlook still appeared favorable.
114 The ticker fell behind during the rush. Short sales executed well below the observed prices and covering purchases cost more than anticipated.
115 Cotton slipped back whenever Livermore stopped buying. Repeated attempts ended before the independent advance finally began.
118 Prentiss resisted the proposed liquidation when outside buying disappointed. The pool subsequently sold at considerably lower prices.
120 Livermore sold at 120. By the time the pool reached 150, the bull market had faded and distribution had to continue on the decline."""
for line in details.splitlines():
 i,s=line.split(' ',1);fix(int(i),s=s)

