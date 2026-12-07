from rev import lines as initial
def lines(i):
 L=initial(i)
 def sub(x,y):
  assert sum(x in l for l in L)==1,x
  L[:]=[l.replace(x,y) for l in L]
 def add(k,s):
  j=next(j for j,l in enumerate(L) if k in l);L.insert(j+1,s)
 if i==1:
  sub('Some creditors refused interest.', 'Creditors who had signed releases refused interest. He deliberately paid the particularly insistent $800 creditor last, qualifying his general preference for paying everyone together.')
  add('Repayment and arrangements','# Household affairs, public reputation and other people’s recollections')
  sub('The account below groups them','This account groups them')
  sub('The second man is the subject','This other man is the subject')
  sub('In St. Louis, Livermore can do business briefly at one shop','In St. Louis, Livermore can do business briefly at Dolan’s')
  sub('He reports $2,800 profit at Dolan’s. He returns to New York, repays Fullerton and trades','He reports a $2,800 profit at Dolan’s. Back in New York he repays Fullerton and trades')
 if i==2:
  sub('A pause following persistent selling can have a different significance from the same quotation reached during an advance.', 'He becomes interested in the way a stock behaves before an advance or a decline and looks for repetitions in the sequence.')
  sub('A railway with an apparently firm quotation','A railway stock with an apparently firm quotation')
  sub('rather than inside testimony from the bankers.', 'without independent testimony from the bankers.')
  sub('The favorable outcome is part of the anecdote.', 'He describes selling Atchison and holding the other railway profitably. The favorable outcome is part of the anecdote.')
  sub('This is a synthesis of the account. ','')
  sub('The Stove combination brings','The Consolidated Stove combination brings')
  sub('Later, several large holders might sell into any strength created for Barnes.', 'Later, when Jim Barnes needs to sell the pledged block, several large holders might sell into any strength created for that assignment.')
  add('Why the original short trades','70-78:Partridge;103:balance|Matching the expected movement to the resources required|The turn toward larger movements carries a cost. Livermore needs a sufficient brokerage balance and enough time to support himself while the operation develops. Selling each small profit to buy back more cheaply seems prudent until a sustained advance leaves him behind. The example of Partridge gives holding an analytical basis. Continued conviction about the larger movement can justify declining a smaller transaction that might jeopardize participation. The period a trader can afford to wait consequently affects which movements can form the basis of a workable method.')
 if i==3:
  sub('217-218:committee','216-218:committee')
  sub('before official action changes the outcome','before a price ceiling and a deadline for closing contracts change the outcome')
  sub('The number of stocks and points of profit describe','The number of stocks and the gains in points describe')
  sub('The example illustrates why greater confidence can justify earlier action relative to the visible break once a specific missing piece of evidence appears.', 'He can now distinguish a reason to act from his earlier general expectation of trouble.')
  add('A warning can precede','9-13:Burlington;101-103:conditions|From a remembered sequence to a reason for acting now|The young Livermore compares a coworker’s Burlington tip with his own record of how the stock has behaved before advances. The match gives him a reason to participate on that occasion. Later he looks beyond individual fluctuations to the conditions that could sustain a movement. The common element is preparation before the invitation to trade arrives. An observation becomes useful for timing when the trader knows what sequence it might belong to and can recognize a departure from that expectation.')
 if i==4:
  sub('A separate, legitimate concern','A separate concern')
  sub('He also recounts circumstances interfering with his own plans to realize profits.', 'A change in plans ultimately gives him a profitable opportunity to sell his purchase rights together.')
  sub('He describes representations made by shorts and intervention that prevents him from realizing the gain he anticipated under ordinary trading conditions.', 'He says shorts appeal to officials. A ceiling for raw coffee and a deadline for closing contracts prevent him from realizing the gain he anticipated.')
  sub('A decline threatens the financing','The account specifies a $3.5 million loan against 100,000 shares. A decline threatens the financing')
  sub('His estimate of what wheat might have earned is explicitly a missed possibility.', 'His estimate of what wheat might have earned describes a missed possibility. The reported cotton holding eventually reaches 440,000 bales before he liquidates.')
  add('A planned total remains','18-20:Sugar;247-251:Chester|Leaving before the explanation arrives|The early Sugar exit and the mature account of weak motor and mining shares illustrate the cost of requiring certainty about causes. In Sugar, Livermore feels uneasy before he can identify a threat to his margin. In Chester and Guiana Gold, favorable appearances coexist with a persistent absence of expected buying. He can respond to the discrepancy while the reason remains uncertain. ~ A trader who insists on knowing the private cause of weakness may have to bear the whole adverse movement while waiting for disclosure.')
  add('Orders, agreements','282-286:calls;289-290:trust|Distinguishing an offsetting obligation from an unprotected sale|Livermore sometimes describes himself as technically short during a distribution. His rights to acquire shares under calls matter to that description. He can also use purchases on weak days to take back stock previously supplied to buyers. A reader assessing the danger of the sales needs to know about the rights, stock already available and terms of the assignment. His confidence about particular supporting purchases is conditional on those arrangements. It should not be generalized to a short seller with no corresponding rights.')
 if i==5:
  sub('Livermore describes this change in connection with the interruption of his own plans for realizing profits.', 'The banking interest offers to buy all of Livermore’s purchase rights together. He accepts the profitable offer immediately, changing the way he realizes his gain.')
  sub('Intervention changes the prospect','A maximum price and a deadline for closing contracts change the prospect')
  sub('The connection is interpretive. An operator','~ An operator')
  add('From diagnosing a defect','73-78:Partridge;121:rallies|Learning to hold without treating endurance as obligatory|Partridge’s refusal to risk losing a position gives Livermore a reason to stop routinely selling in anticipation of temporary setbacks. In a later bear campaign he nevertheless covers repeatedly and renews shorts. He connects that departure with the experience of having lost an earlier fortune despite a sound opinion. ~ Learning in this narrative includes a tension between the conduct he values under favorable conditions and the conduct he can sustain after a reversal. Describing him as an uninterrupted holder would erase that tension.')
  add('A change in the terms','154-159:World;169-173:Thomas|When outside information helps execution and when it displaces judgment|In the July cotton operation Livermore takes advantage of demand following a newspaper story whose origin he cannot establish. In the subsequent Thomas episode, outside information has a different effect. Repeated assurances lead him to mistrust his own sources, reverse his cotton opinion and retain the losing commitment even as another market rewards him. ~ Changing a decision after outside news is neither inherently sound nor inherently mistaken. In the first episode he can observe buyers. In the second he lets another person’s authority weaken his response to contrary dealings.')
 if i==6:
  add('A salesman’s success','18-19:uncomfortable;82-85:impulse;240:warning|The difference between uneasiness and knowledge|While short of Sugar, Livermore reports increasing discomfort even as the quotation appears favorable. At Atlantic City he feels a strong urge to sell Union Pacific and cannot supply a reason. Later he wonders whether several slight warnings can sometimes combine below the level of a conscious explanation. The qualification matters. A person can report discomfort accurately without knowing what caused it. Neither the story of a narrow escape nor the later earthquake supplies a dependable power to anticipate particular events.')
  add('Authority can be mistaken','294-299:Prentiss|Anger, reputation and practical reasons to resist a loss|Livermore criticizes people who receive an adverse market movement as a personal insult. Yet his account of John Prentiss also gives practical reasons for resisting a sale below par. A break could damage the stock’s record and complicate loans secured by it. Prentiss wants support where Livermore sees inadequate demand. ~ The dispute illustrates the limits of explaining conduct by temper alone. Anger can accompany a disagreement in which the parties have different obligations and different interests in the quotation.')
 return L
