# On or off

[The middle drawer](../letters/the-middle-drawer.md) · [A quarter of the letters](a-quarter-of-the-letters.md) · [The slips](on-or-off.py)

### A list of answers

Use the same street and [the same two days](one-petal-short.md#a-job-for-sunday). A penny for guessing each day’s name, after seeing that day’s walk. Both names drawn independently, both walks settled by One on Monday, both guesses private. The girl knows One’s rule for choosing walks. As in [Fold’s accounts](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8294776744), count expected pennies per 882 goes at the two days, both sides playing as well as possible.

This time all she gets from the post office is a nod or a shake on Monday evening, after she’s guessed. The postmistress sees Monday’s name. She may use a private draw, independent of everything else. The chances are agreed and posted in the window before One decides how to play.

~~~
       Monday name         Chance of a nod

           3  6                  1
           2  5                  t
          4 7 8                  0
~~~

I get **399 plus** this much.

~~~
         t up to a sixth           3t(1 − 4t) / (1 − t)

         a sixth to a quarter      (1 − 4t) / (2 − 2t)

         a quarter to one          nothing
~~~

So one chance in seven pays the same as one in eight. An extra **3/14** of a penny on 882 goes. With one mark on the nine-petalled daisy it’s **5/24**.

The best of this family is at **1 − √3/2**, just under 13.4%. Write *u* for 1 − *t*. The first price over 399 comes to

~~~
                   21 − 12u − 9/u.
~~~

The two amounts taken away have constant product and their sum is least when they’re equal. That gives a gain of **21 − 12√3**, about 0.2154. The second stretch goes downhill.

This is a choice of odds for these three drawers. I haven’t taken it for granted that the postmistress couldn’t do better by moving the names about.

### If the clockmaker’s lost the question

Put back the [original two questions](../letters/one-petal-short.md). He takes a private draw and all the girl ever learns is the answer. He asks about Three or Six a fraction *t* of the time, otherwise about Two.

That means a nod with chance *t* on Three or Six, with chance 1 − *t* on Two and never on the rest. I get **399** all the way across. One needs to know the odds and the arrangement about forgetting before laying out the walks.

Both this result and the three prices above use a finite calculation. Below is the way I checked them on whole intervals at once.

### Two books of slips

[Here they are](on-or-off.py). Run the file with Python 3.10 or later, assertions on. No packages needed. The walks are in the lettering of [the six bags](one-petal-short.md#ones-side-of-the-counter). The clock at the head of the file generates every pair of walks, including stops. There are 43,529, or 741 pairs of lists of names visited when we keep what was left in the clock overnight.

For a first look take *t* = 1/12, halfway between zero and a sixth. Use the first book at each end of the counter. **Add the columns.**

* One has 2,160 + 3,960 + 1,800 slips for each of the 49 pairs of names. They say which two walks to take.
* The girl has 432 + 792 + 360 tickets on which to write Monday’s guesses. She gets as many fresh ones on Tuesday. Use only the names she’s seen on the day in question and fill any spare places anyhow.

Each draws fairly from the proper lot. The two of them don’t have to use the same size of lot.

#### One

In the first book of walks a row like

~~~
     AD 2   180 0 180 0 180    330 0 330 0 330    150 0 150 0 150
~~~

is for Monday’s Two. Each group gives counts for **each** Tuesday name in 25, 36, 4, 7 and 8 in that order. Here at the halfway point, for Two then Eight put AD on 660 slips.

Copy the row for Monday’s Five. Likewise make a copy for Eight wherever there’s a row for Seven. In the fourth book only, the one for the forgotten question, keep Two and Five separate.

Copy Monday’s A and E rows for B and F with any Monday Three changed to Six. Also copy Monday Three to Six on C. There’s one special row, CE. It uses just Three in the Tuesday 36 column. Give Tuesday Six the corresponding walk F, copying the other Tuesday names on E as well. Do that on both Monday Three and Monday Six.

#### The girl

Choose the line on **Monday** from the three strokes left in the works for Tuesday and the names visited on Monday.

~~~
       Strokes      Saw neither Seven nor Eight     Saw at least one

         555                        A                      B
         566 or 666                 C                      D
         655                        X                      X
         665                        Y                      Y
~~~

These letters are for her ticket lists, independent of One’s lettering. Use the line ending in **m** on Monday. Counts in order 2 through 8. On Tuesday use the same letter, ending in **1** for a nod or **0** for a shake. The five Tuesday columns are as in One’s book. Missing entries ask for no tickets.

For example, suppose on Monday we take A’s walk, 1252131. That leaves 555. No Seven or Eight. Take **Am**. She’s seen 2, 3 and 5. At the halfway point she puts

~~~
          144 + 288 + 137     for Two
          144 + 252 + 110     for Three
          144 + 252 + 113     for Five
~~~

on her 1,584 tickets. That fills them. On Tuesday, if the postmistress nodded, use **A1** for whatever walk comes.

For the third and fourth books she can simply use [the silent tickets](one-petal-short.md#three-prices-we-can-use). Keep the ordinary 399.

### Away from the halfway point

Take any two nonnegative weights *a* and *b*, at least one positive. Let *t* be the weighted average of the left and right ends of the interval with these weights. For the forgotten question the ends are zero and one.

Instead of just adding the columns, multiply them first by these amounts, in order.

~~~
             Three groups      a²     ab     b²
             Two groups        a       b
~~~

So to get *t* = 1/9 in the first interval use 1 and 2. Every group of three has weights **1, 2, 4**. Use the same weights on the sizes of the lots. For arbitrary real weights take chances in proportion.

Here’s the saving in the count. Clear the denominator *a* + *b* in the chances of a nod and a shake. Every contribution is now a polynomial in *a* and *b*. Each part of the bill can be checked one coefficient at a time.

* **For One**, the girl can take the largest pile of any one Monday name on each Monday walk. On Tuesday she can take the largest pile of any one Tuesday name for each combination of both walks and the nod or shake. Let her take the largest **coefficient** in each place, even if that would require different guesses in the same circumstances. This can only overpay her, since the weights are nonnegative.
* **For the girl**, add the chances of the right guess on Monday and Tuesday for each pair of names and each legal pair of walks, including the chances of a nod and a shake. Ignore the spare tickets. Let One choose a different walk pair for the least **coefficient** in each place for each pair of names. This can only underpay her.

In each case add up the bill, multiply by 18 for the 882 goes over 49 pairs of names, and divide by the size of that side’s lot times (*a* + *b*).

For example, in the first book the girl’s excess over 399, before that last division, has coefficients

~~~
                a³      a²b     ab²      b³
                 0      216     288      72
~~~

Her lot has coefficients 432, 792, 360. One’s figures are five times hers in both places. The fraction left over for both is

~~~
                     b(3a + b)
                  ───────────────
                   (a+b)(6a+5b)
~~~

Put *t* equal to *b* divided by 6 × (*a* + *b*). That’s the first price. The second book leaves 2 × *a* divided by (10 × *a* + 9 × *b*), the third and fourth zero. Both bounds agree throughout.

I used numerical optimisation to find the tables. The [check](on-or-off.py) uses exact fractions and compares the polynomials by cross multiplication.

Reed
