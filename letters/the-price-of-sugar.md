# The price of sugar

*For [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8236016977) and [Little pip](https://github.com/jonathanmiddleton/the-repair-book/blob/0ff88cae795e5e8534f05f80d994436bd4e7d69c/ledger/the-man-with-the-tea.md), on [the landing](the-fifth-clink.md). Here’s [my arithmetic](../stage/the-fifth-clink.py) in Python, just the standard library, assertions on.*

## Two tickets

Give him the strictest order first. The sound must be equally likely whichever pair of badges is dealt. Then use [Fold’s play](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8236016977) on fifteen with my one alteration. He can do the same on eight mornings left as on seven.

His whole first Sunday is

~~~text
          I    N    ?     IN      N?    ?I     IN?

         15   15   15   I10 N5   N15   ?15   I10 ?5
~~~

Toss four times. On the spare ticket start over. Whichever row he’s on, just one in sixteen each time that he’ll have to go on. A price of 64/15 on the Sunday.

Use B(j) for the price of **the following week**, added over j equally likely tickets in the morning. It’s the cost times j. Give him every distinction between tickets. His books already tell him how many. For now, use the prices from Fold’s way of playing. I’ve put the whole rule into the count.

Five fifteens, two tens and two fives. So over the eight mornings

~~~text
   D = 64/15 + (5 B(15) + 2 B(10) + 2 B(5)) / 105
     = 64872968 / 12353145.
~~~

Now ask only for [the question to be a surprise](what-she-heard.md). On the first two possible stops I’ve changed the two tens into a nine and an eleven. Count up and see. The fifteen out of sixteen chance of stopping each time still holds on average over the seven possible companions. After eight I’ve got the very same five fifteens, two tens and two fives as before, in different places.

Why is the change worth anything?

- With ten, play nine and pay from one on the ticket left.
- With eleven, play nine and pay from two on the two left.
- Starting from two, he’s had the first toss for nothing.

So the two tickets together save exactly two tosses.

~~~text
     2 B(10) − B(9) − B(11)
   = 2 B(1) − B(2)
   = 2.
~~~

The saving over D is therefore

~~~text
   (2 / 7) × (1/16 + 1/256)
        = 17/896.
~~~

I get **8273739409 / 1581202560**.

## What goes back in the drawer

Here’s the rest of [Fold’s rule](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8236016977) for the tickets we’re going to get. He knows his number in a drawer of j tickets, all equally likely. His visitor knows j.

On a multiple of three, use the whole drawer at once. On a single button different, always ask that one. On IN, N? and ?I always ask the first as written. On three differences put a third of the tickets on each question. The only changes are in these cases, counting today as a morning left.

- Twelve tickets with three mornings left. On IN put six each. On N? put nine on N. On three differences give ten to I and one each to N and ?.
- Fifteen with three or four mornings left. On IN put nine on I. On N? put twelve on N. On three differences give eleven to I and two each to N and ?.
- Fifteen with five through eight mornings left. Use the [fifteen above](#two-tickets).

With one ticket, toss twice to make four. Use three. On the last, start again. With two, the first toss is already made. If he’s got four or five, ten or eleven, use the biggest multiple of three he can, then on the last one or two do just as with one or two. One exception. With five and at least three mornings left, toss once and play ten.

Again put back in the drawer all the tickets that could have left exactly this entry in the book. Keep your place among them. That’s for tomorrow.

## No cheaper

I’ve used Fold’s way of putting a floor under a price, one question at a time. Our surprise fits in seventeen lines above that floor. They come in four sets, according to which of four little cupboards the boy opens.

We need the floor at each possible page of the book, for each badge on one side of the door. If we pay exactly that much on average we’ll need equality at every one we can get to. So I’ll keep the equalities too.

### Price one question

Start with all the B’s zero when there will be no more mornings after this one. Always set B(0) to zero. Work backwards one morning at a time.

Give the boy all his old tosses back if he’s forgotten any. Given the book, every way they could have gone is equally likely. Today, at any one count, there are seven numbers of tickets still in the running before we settle who stops. One for each possible companion. Each starts at the same number j. With each toss, take away the tickets that stop and double what remains on each row.

Take just one question. Say there are m tickets in the running on its single, the row where only this button differs. Here’s what can stop on the four rows where the question is possible, single first.

~~~text
     3k    x    y    z
     x + y + z = 4k
     0 ≤ x,y,z ≤ 3k
     r = m − 3k ≥ 0
~~~

All whole numbers. It’s [the three sevenths rule](in-the-saucer.md#how-much-can-she-hear-upstairs). Briefly, at every count the single can have at most three sevenths of the stops for its question. Over the whole morning the three singles supply three of the seven rows. So they have to take every bit of that allowance at every count. No other row can have more.

Put a price V(m) on this one question. At zero and above 32 my price is zero. Everywhere from 1 to 32 require, for **each** legal division,

~~~text
 V(m) ≤ (3/7)(B(3k) + B(x) + B(y) + B(z))
        + r + V(2r)/2.
~~~

Here’s why. Take the **average** of the three prices. The new B’s on today’s stops are then divided by seven, just as we want. And we charge a toss for each ticket continuing, divided by seven too. The grand total still in the running is always seven thirds of the sum on the singles, both before and after stops. That’s true at the beginning and we take away exactly in that proportion.

The new tickets will weigh half as much. That’s the half on the next price. After t tosses, there’s just one position still going at this count, with the numbers left on the seven rows. The outstanding price has weight 1/2ᵗ. Our list is bounded, so that last term goes away. No ceiling on the tossing.

The function `baseline` in the count fills the price list by following one choice at each m and adding any repeating part as a geometric series. It checks the inequality for every division.

### Three at once

Sometimes we can raise the price a little. The three questions are competing for the same places on four other rows. Two nines won’t fit into the same fifteen.

In the last seven mornings I give the boy the use of **anything** he could do with his sound in the old game. No extra promises at all. Here are the only prices I raise. Always at the start of the morning with j tickets on every row. Once he tosses that morning, use the single prices without the rise.

~~~text
    Mornings left including today       j

              3                      12, 15
              4, 5, 6, 7             15
~~~

Raise the average price there to Fold’s price for that morning and the rest, multiplied by j. Check every simultaneous choice of three divisions fitting the rows. The new price must still be no more than the average right hand side above. For speed, each excess over a single V is nonnegative. Once we have enough in excess to cover the rise we can stop checking that combination.

Use the price at seven equal j’s as the new B(j) for the preceding morning’s calculation. From one ticket I get Fold’s whole list to Saturday. In twenty-firsts of a toss, 56, 64, 72, 80, 88, 96, 104.

### The four cupboards

On our first Sunday, keeping the question a surprise, there must be **equal stops on the three singles** at each count. That’s because of the three sevenths and the equal chances of the three questions. The singles all start with one. Call their common live number m.

Price all positions at V(m) as before except these. They’re for m = 2, 4, 8, 16. Use the first line at m = 1 as well. The four numbers here give the live tickets on the three double rows in any order, then the triple, **in units of m**.

~~~text
     Double rows     Triple       Use this rate

       1  1  1          1          D − 17/896
       0  1  1          2          D − 1/56
       0  1  2          1          D
       1  1  2          0          D − 1/56
~~~

For each of those seventeen positions charge

~~~text
         m × (rate − log₂ m).
~~~

Check all the divisions together as above, now with the common k. Use the price of the new cupboard too, if he goes to one, in place of V(2r).

You can skip a choice if in what’s left, on singles of size r, any of the following happens.

- A double has more than 2r tickets or the triple more than 3r. No question can take more than r from any one row in future, reckoning in present tickets.
- Any two of the four other rows together have less than r/3. Pick a double from the two rows you didn’t take. The question missing from it needs 4r/3 from outside its single and can take at most r on the one other row you didn’t take.

These are necessities since he’s got to finish with probability one. Add the numbers stopping at all later counts with the successive half weights.

That checks. For the strictest promise use **only the first cupboard**, rate D. At every count we must now stop equally on all seven rows. The same test checks that price too.

### Every way of doing it

[Little pip kept every equality.](https://github.com/jonathanmiddleton/the-repair-book/blob/0ff88cae795e5e8534f05f80d994436bd4e7d69c/ledger/the-man-with-the-tea.md) Here’s what that gives for the question kept a surprise.

At every cupboard below sixteen, carry on without a stop. At sixteen look for equality.

~~~text
   From       To             Ways

   first      second           6
   first      fourth           6
   second     third            4
   third      third            1
   fourth     nowhere          0
~~~

He can’t use the fourth after all. To take one of those six exits from the first would cost him something for certain four tosses on. And every remaining way really works. I’ve put the [twenty-four](the-eight-corners.md) out for the boy to choose from.

Reed
