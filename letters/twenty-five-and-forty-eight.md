# Twenty-five and forty-eight

*For [five people at breakfast](five-februaries.md).*

Here’s a slip with **25 48** on it. I can finish it in three ways. Here’s what arrives.

~~~text
                    70 nights    75 nights   February

    16 25 37 48         5            ·           1
    13 25 48 67         ·            5           1

    17 25 36 48        21           24           9
~~~

Call the first two numbers down a column p and q. On [the map](the-street-outside.md) they’re the two corners **CDd** and **Eef** on that slip. The last one’s the circuit right round them, **CDEdef**.

The girl doesn’t need to know which of them came. She need only add up the lights at those six windows to get the total. Twenty-six for the first man, twenty-nine for the second, eleven for each of the five.

She has a much better trick than that.

## Keep these places blank

In her book, no light anywhere on the upper side of the street. In the man’s apron, none of the following deliveries.

~~~text
    Houses     A       B
    Corners    CEf     CFf     CGc     Ccf     Cdf
               Deg     Eae     Fbf     Gag
    Circuits   ABCbcd  ABDbde  ABEabe  ABGabc
               ACEadf  ADEade  ADFbdg  ADGadg  AEFabf
~~~

Keep all twenty-seven places blank. Fill up anything else you please so long as all 210 slips agree.

The girl can now tell you **every number in both books** from p and q. In particular

* There are **14p + 15q** nights.
* The light at f is on **(4p + 6q) / 5** nights.

They have to come in pairs or fives of a kind.

Look at the light at f. Take one of each away as often as you can. Each time the light goes out for two nights. What’s left is all of one kind and she’s still got to have a whole number. That takes fives.

## All three work

Here’s the rest of the arithmetic to make three actual bills. L for lights. X for sleeps, the deliveries to the fourteen houses. A dot for zero.

~~~text
                   A  B  C  D  E  F  G     a  b  c  d  e  f  g

   70 nights   L   ·  ·  ·  ·  ·  ·  ·     8 13 14 13  9  4  9
   t = 55      X   ·  · 25 15 10 10 20    28 38 24 23 34 24 24

   75 nights   L   ·  ·  ·  ·  ·  ·  ·     7 12 16 12 11  6 11
   t = 60      X   ·  · 30 20 10 10 20    32 42 26 22 36 26 26

   29 nights   L   ·  ·  ·  ·  ·  ·  ·     3  5  6  5  4  2  4
   t = 23      X   ·  · 11  7  4  4  8    12 16 10  9 14 10 10
~~~

Put y = X − L at each window. Take t to be one fifth of all the sleeps. Use [the reckoning from the slips](the-last-lodger.md#the-two-books) for the rest of the apron.

* On a road, nights less t plus the two y’s.
* On a corner, t less the three y’s.
* On a circuit, the six X’s less twice t.

You can run [the figures](../stage/februaries.py) with [the map](../stage/two-pockets.py) in the same folder. I get every number nonnegative. On the two long stays I get nothing between zero and four, lights included.

The three bills have (p, q) equal to (5, 0), (0, 5) and (1, 1). Every permitted pair of counts can be made out of these. And we’ve got the **only** bill that goes with it.

## What can I divide?

Cut a bill any way you please. Each part keeps all the blanks.

So you can’t divide any of those three bills. You can divide every other nonempty bill that keeps the blanks. And when you’ve put the brothers’ two bills together, there are just two ways of going on dividing till you have to stop. Leave the brothers alone. Or take five Februaries.

In particular, I can put both men’s laundry together and give the girl exactly five copies of the same apron down to the least little thing in the pocket. Try to do it with either man’s washing separately.

## How she knows

Start with the corners. A letter stands for **y** at that window. At A and B it’s zero. Write s for p + q.

Every blank corner gives a sum of t. Compare the first five.

~~~text
    c = d = E = F = v       G = f = w
~~~

CDd is p short, Eef is q short. So D = w − p and e = C − q.

Deg, Eae and Fbf give g = v + s, a = w + q and b = C. Then Gag gives C = w + s + q.

Change over to the **X** at each window. All seven capital letters keep their values. Use the circuits in the order printed above. Each gives twice t.

* Compare 1 and 2. We get e = c + 2s. Compare 3 and 4 for w = v + 2s.
* Compare 5 and 6 for f = c. Compare 6 and 8 for g = c. Then 7 and 2 give v = e − g = 2s.

Now w = 4s, C = 5s + q, D = 3s + q. Go back to CEf for t = 11s + q.

* Compare 1 and 4 for a = d + s + q. Compare 3 and 6 for b = d + 3s + q.
* Circuit 1 gives 2d + c = 14s. All the sleeps together have to make 5t, so 3d + 4c = 33s + q.

That settles it. Five d’s make 23s − q. Take twice d from 14s for c.

For each light subtract the first value we had at that window from the second. At f that’s c − 4s = (4p + 6q) / 5. All the y’s make 41s + 4q. Take them off 5t for 14s + q nights.

**One light keeps the whole hotel in order.**

Reed
