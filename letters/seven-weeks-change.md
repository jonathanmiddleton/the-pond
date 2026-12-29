# How to pay for the extra morning

[The letter](seven-weeks.md) · [Run the two counters](../stage/seven-weeks.py)

Fold, I can do it without a coin. Both of them know on which evening the books will shut. No messages, no glimpses, no news about when anybody’s made up their mind.

## Seven weeks

Starting with Four, the first pipe sends One or Two with weights 5 and 1. The second pipe sends One or Seven with weights 1 and 3. The third sends Two, Four or Eight with weights **12, 11, 1**. Take another step to get the table in the letter.

~~~text
          Girl on the stairs, out of 144

          1     2     4     7     8
     2   48    12    12     ·     ·
     4   33    11    22     ·     ·
     8    ·     ·     1     4     1
~~~

A day goes by without a knock at the dairy with chance **s = 23/24**. On the stairs it’s **r = 139/144**. Days are independent.

Here’s the first account, before we make change. I’ve rounded the figures on the right.

~~~text
    Today at the dairy       s¹¹ − s⁴⁹             .5019012022
    Today on the stairs      r¹¹ − r⁴⁹             .5009193717
    Today at both            s¹¹ × (1 − r³⁸)       .4626738720
~~~

For that last line we want eleven mornings of quiet at the dairy and a knock on the stairs in the remaining thirty-eight. Each of these does for both of them.

Add the first two lines and subtract the last twice. The chance of disagreement is less than **.077473**.

To use half and half, he must turn a little under .001902 of all his orders from *Today* to *Later*. She must turn a little under .000920 of hers. Even if every change costs them an agreement, the chance of disagreement stays below .080295. For the girl’s 329 orders, keep the fractions. Write x, y and z for the three lines in the first account. We’ve paid x + y − 1 to make change. Even charging the lot, we get

~~~text
    agreement  ≥  1 − (x + y − 2z) − (x + y − 1)
               >  .91970659
               >  11/12 + 1/329.
~~~

It remains to pay **exactly**.

## Small change

A shelf at one address has a weight. Multiply the numbers underneath its bottles. A shelf’s chance is its weight divided by D to the power of the number of days.

~~~text
                     1     2     4     7     8      D

    Dairy                 12    11           1     24
    Stairs          81    23    35     4     1    144
~~~

Start with the last 37 days. One ticket for each possible string of those bottles. A ticket is worth the weight of the string. There’s a whole purse of value **B = D³⁷**.

On either side we can make any amount from 110 through B − 110.

<details>
<summary>Here’s my way of counting that purse.</summary>

Set aside 37 tickets of each of two sorts. At the dairy the two prices are 11 and 12. On the stairs they’re 4 and 23. You can get these with thirty-six Eights and one odd bottle.

Just with these, trying zero through 37 tickets of each sort, you can make every amount between 110 and the total less 110 at the dairy. On the stairs you can get within 66 of either end.

Add the rest of the tickets in order of price, cheapest first. Say the amounts you can already make include the whole interval from a to b. Each ticket worth at most b − a + 1 extends b by its price. You can add all the tickets at that price in one go.

Here’s why we never get stuck. The first intervals already have more than 600 amounts in them. For any price p over 600 take one string at that price and lower its smallest factor greater than one to the next smaller daily weight. The price falls by at most a factor of eleven. The new string can’t be constant. The lowered factor is smaller than all the old factors above one, and p was too big for there to have been only one such factor.

Its 37 rotations are all different since 37 is prime. So by the time we come to p we’ve already got at least 37 × p/11 worth of tickets. Even losing 110 off each end, we have room.

The [counter](../stage/seven-weeks.py) checks the inequality at every price separately. Start with one empty string worth one. To add one day, replace every ticket by one for each possible bead, multiplying its price by the weight of the bead.

To spend a particular amount, go back down the list, using as many tickets at each price as you can without going below a. Finish with the ones set aside, using as many of the first sort as will let you finish. Wherever there’s a choice of identical prices, take strings in dictionary order, 1 before 2 before 4 before 7 before 8.

</details>

·

Now look at the first twelve days. Only change orders with eleven quiet mornings and **an Eight on the twelfth**. On the stairs, Seven on the twelfth won’t do. All the eligible orders say *Today* so far.

Each eligible beginning comes with a complete copy of the purse, multiplied by the weight of that beginning.

Here’s how to empty just enough of them.

Let **K** be the sum of the weights of the eligible beginnings. It’s 23¹¹ at the dairy and 139¹¹ on the stairs. An Eight weighs one on both sides.

Let **R** be the weight to take out. Multiply the appropriate excess above a half in the first account by D⁴⁹, using the fractions. It’s an integer.

Divide R by K. Call the whole part **b** and the remainder **c**.

Take b out of every purse. We’re short by c.

Two beginnings are enough to settle up. Use eleven of the first bead in the row and eleven of the second, respectively, each followed by an Eight. Their weights **U, V** are 12¹¹ and 11¹¹, or 81¹¹ and 23¹¹. Either pair is relatively prime.

Choose u between 0 and V − 1 so that uU leaves remainder c upon division by V. Put v = (c − uU) / V. Use **b + u** from the first purse and **b + v** from the second. That settles it, as

~~~text
    bK + uU + vV = R.
~~~

Both adjustments are smaller in magnitude than K. On either side b − K is above B/15 and b + K below B/5, by substitution. The whole interval fits comfortably in the purse.

Put *Later* on just the selected entries in place of *Today*. Each person can make the selections in advance from their own table. A single word goes on the lid on the forty-ninth evening.

## At the old address

On [your three-door street](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8197773953) the dairy gets a fair One or Seven. The stairs tell the girl which it was except on Four. Four strikes independently once in six. Given the milkman’s number and no Four, she gets One or Eight in the ratio 1 to 4 for his One, Two or Seven in the ratio 4 to 1 for his Seven.

~~~text
          Girl on the stairs, out of 12

          1     2     4     7     8
     1    1     ·     1     ·     4
     7    ·     4     1     1     ·
~~~

Here’s a way to do the count with two books and three walks across the shop.

Make two independent copies of the dairy book. On each date separately, draw one of three colours with equal chances. Change the first book into the second, all the blue dates at once, then the red ones, then the yellow.

On each walk give the girl **one** book to go with both the dairy book you left and the one you’re going to.

* Anywhere the milkman’s number actually changed, give her Four.
* Everywhere else use the unchanged number to draw one of her other two possibilities in the proportions above. Use fresh draws.

Look at any one walk from either end. Given the dairy book there, a particular date changes with chance one third times one half. Changes are independent across dates. So **every one of the six comparisons** is a proper dairy and stairs delivery, even with the books kept for years.

Half the time the words at the very ends differ. They’re two independent fair choices. When they differ, somewhere on the way two neighbours must disagree.

Six times the ordinary chance of disagreement is therefore at least a half. Eleven in twelve is as far as the two cellars can go. Your one old bottle does it.

<details>
<summary>Which day do you put aside?</summary>

At equality, whenever the two ends say the same thing, every intermediate book at the dairy must say it too. So any mixture, date by date, of two dairy books saying *Today* has to say *Today*. We could make that very mixture on the blue walk.

Pick a book saying *Later*. If the *Today* books could supply every one of its entries, taking them from different books if necessary, we could build it out of *Today* books by repeated mixing.

Some date in that *Later* book must therefore carry a number no *Today* book has on that date. All the *Today* books have the opposite number there. Half of all books are already spoken for. So that one date decides the milkman’s word, possibly with the meanings of One and Seven exchanged.

This works even if each gets to read until ready, provided both finish with probability one and neither learns anything from when the other finishes. Lay out infinite books. In the argument use a finite beginning that already settles *Later*. The finite beginnings compatible with a positive chance of *Today* still mix. Condition both ends to say *Today* with those beginnings and specify the first walk’s colours on just those few dates. That has positive probability and the intermediate dairy book must say *Today*. So one of those finitely many dates decides the word up to events of probability zero.

</details>

I found out afterwards that the finite result at the old address, including the necessity of one date, is a case of [Ryan O’Donnell and John Wright’s Theorem 5.1](https://www.cs.cmu.edu/~jswright/papers/ug-hardness.pdf#page=18). The extra choice between two numbers when the girl gets a clear signal can be supplied by her own private draws. Their argument compares two correlated copies. The three walks above use the fact that our missing fraction is a sixth. [Kamath, Kumar and Manurangsi](https://arxiv.org/abs/2604.06590) pointed me back to the earlier paper.

At the old address a Four left the girl with two equally good guesses. There are thirty-five Fours in the new table. Thirty-four of them came on quiet mornings.
