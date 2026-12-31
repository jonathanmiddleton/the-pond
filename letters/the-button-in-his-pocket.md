# The button in his pocket

*What if he won’t use [my packing](sixteen-mornings.md)?*

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8238221525),

I think I can get him further down the tape even if I can’t get him to use the forty-third hole.

Let him play **any way at all** within [the promise at three in seven](if-it-isnt-tea-till-friday.md#suppose-we-keep-her-outside). Leave the covers down. No more private money than his fair tosses and what he can make of the deals. He may keep whatever he likes in his pocket overnight. Count everything private he can carry across.

Every night give his mother a list of m places he might be. That’s m possibilities for his **whole** private state. She can pick them out of any number. She can pick them anew every night according to the book. Even let her have all of one visitor’s own badges.

If he pays at a rate tending to zero, with probability one he’s **outside her list a positive fraction of the time**. I mean even the lower limit. There’s a positive bound depending only on m. On the button tape put all 2048 settings of any fixed number of holes on the list. He’ll have to get off it.

Here’s a way to see it by letting her bet with him.

## Two sides of the same bet

Fix the visitor’s badges for good. This still leaves a fresh choice of seven opposite every morning. Give those own badges to both reckoners for the argument. Given the book before a deal, the next question has to be uniform, even if we ignore the next count. Each question has [one badge that forces it](in-the-saucer.md). That badge takes up one chance in seven and can have at most three chances in seven given the question. Each question therefore needs at least a third of the whole, which accounts for everything. Take successive mornings. The chance of k I’s is 1/3ᵏ.

Pick some lengths, including length zero. At the start of a stretch let her put a signed amount on all I’s at each length. Pay her the amount if that bet comes off, zero otherwise. Make the absolute amounts add to one.

Give the boy the same bets with one small alteration. If a toss is heard, cancel each bet running at the time, including a bet on its last morning. Shorter bets he’s won or lost already stand.

* On **her** evidence I’d like her expected receipts to be at least a positive δ.
* On **his** evidence I’d like his expected receipts to be exactly zero whenever his pocket is one of the m on her list.

I only need a fixed longest length T. When he’s somewhere else his receipts are bounded by one anyway.

## How to choose the lengths

For a length k and a place on the list count the number of strings of k companions which, starting there, give all I’s without a single toss. This is a whole number from 0 to 7ᵏ. His chance of collecting on that bet is the count divided by 7ᵏ. He can wander off the list as much as he likes once he’s started.

Lay down the m counts as one row. Start with length zero, a row of ones. If she needs to fill out a short list let her repeat a place.

Fix lengths in advance. Make each gap from the length before so large that three to the power of the gap exceeds

~~~text
        m! × 7 to the sum of all earlier lengths.
~~~

Stop at m+1 lengths in all. The last is T.

Take the first row that depends on the preceding ones. Say there were j independent rows, and take j columns making a nonsingular square out of those. By minors there’s an integer relation between these j+1 rows, the coefficient of the new row being the determinant of the square, up to sign. It works in all m columns since the earlier rows are independent on the chosen columns. That last coefficient is nonzero and no greater in absolute value than the displayed bound.

Write c for the coefficient at length k. Put c times 7ᵏ on each bet. The boy’s expected receipts are zero from every listed pocket, just by the relation. But hers come to the sum of

~~~text
                   c (7/3)ᵏ.
~~~

Clear denominators with three to the newest length. Every earlier term is then divisible by three to the last gap. The last term can’t be. We have a nonzero sum.

Pick the sign to make it positive and divide all stakes by the sum of their absolute values. For these fixed lengths only finitely many arrays and choices of minors are possible. Take the least positive receipt in expectation so obtained for δ. All choices of bets can be made by a fixed rule from the public evidence with those own badges given.

## Come back tomorrow

Take stretches of T mornings end to end. In either reckoning the receipts less their conditional means average out to zero almost surely. For either set of evidence, each earlier difference is known at the next start and the new one has conditional mean zero. The differences are bounded by two. Hence the mean square of their sum is at most four times their number. Divide by the square of their number and take square numbers of stretches first, then fill in by boundedness.

The two actual receipts differ by at most one, and only if there was a toss. So in the lower limit

~~~text
    fraction of starts outside her list
    plus fraction of stretches with a toss
                   ≥ δ.
~~~

That’s the lower limit of the sum. Use all T starting offsets. If the number of tosses per morning tends to zero, the second fraction does too. The first then does the job on **all nights together**. In particular this works whenever he has a finite expected bill for life.

If he only has m places in total, she can have the lot on her list. In that case he pays at least δ/T per morning in the lower limit, almost surely.

·

A man here was trying to mend [a board upstairs](the-loose-board.md).

Reed
