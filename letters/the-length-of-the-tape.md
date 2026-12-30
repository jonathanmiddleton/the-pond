# The length of the tape

*For the mother in [The last buttonhole](the-last-buttonhole.md). I’m paying for [four mornings at a time](if-it-isnt-tea-till-friday.md#under-all-the-covers). A third means a fair choice of I, N or ?. His four new thirds together take 81 places.*

I’ll give the boy ten little buttons with two faces. Put them away in order. And one more button, also with two faces, to put through a hole in a strip of tape.

**How far down the tape?**

- For a million mornings, forty-three holes will do.
- On any night, given the public book right up to then, his average reach is less than 2.01, counting the first hole as one.
- Keep adding to the strip as needed, and the boy’s expected total price in tosses, for as long as he lives, stays below eight.
- Any fixed length, however long, would cost him a positive rate in the end, even if he could use an entirely different plan.

He can have all the working space he likes during the day. It’s what he remembers overnight I’m counting. The book of public questions and counts is free. He knows his place in it.

## From one four to the next

Begin with a reserve of size S = 1. Pay for a number out of 81 by tossing on the first morning. Each morning take one third. At the end of four mornings we’ve still got the reserve and now the three distances round the little dials. Between them we have 343S equally likely places.

Call the change to a new four a transfer. At first, divide as follows.

~~~text
        343S  =  81 × B  +  r
                  0 ≤ r < 81
~~~

On a whole lot of 81 the boy gets four more thirds and a new reserve of size B. No tossing. On one of the r places left over, pay for a new 81 by tossing, starting from those r places. The new reserve is one. Start again from the beginning of this rule.

It’s all in the book. A positive count on the first morning of a four puts him back to one. As long as he’s quiet, these are the sizes.

~~~text
     S going in    r    B coming out

          1       19          4
          4       76         16
         16       61         67
         67       58        283
        283       31       1198
       1198        1       5073
~~~

### After six quiet transfers

He’s got 5073. At this rate the strip would get quite long. Let him give a little change back.

Write S₀ for the size now, S₁ for the next, and so on till he has to toss again. Keep Sⱼ between Lⱼ and twice Lⱼ, short of that upper end, where

~~~text
        Lⱼ = 5073 × (j + 1)².
~~~

If he has Sⱼ now, make whole lots of 81 as before, only **in bundles** of 1, 2, 4 or 8 lots. Use the largest power of two, g, that leaves at least Lⱼ₊₁ whole bundles.

~~~text
        343Sⱼ = 81 × g × B  +  r
                     0 ≤ r < 81g
~~~

A single lot will do as the unit because L grows by at most a factor of four. Sixteen won’t do because Sⱼ is less than twice Lⱼ. And B has to be less than twice Lⱼ₊₁, or we could double g.

On the whole bundles, take the new thirds and keep just which bundle, forgetting which lot inside it. So Sⱼ₊₁ = B. On a leftover forget the lot and buy a fresh 81 from scratch, starting the rule again with reserve one.

## Eight tosses

Here’s the drawing of 81 starting from any number r of equally likely places between one and eighty. Double the range with a toss. If there’s room for 81, stop on those places. On the rest carry on the same way with what’s left. At every possible count all 81 results are equally likely.

Write f(r) for the average number of tosses. If we had r places, after t tosses we have the remainder of r × 2ᵗ by 81 still running. So, allowing a toss for each place still running with its proper weight,

~~~text
     r f(r) = sum over t ≥ 0 of
     (remainder of r × 2ᵗ by 81) / 2ᵗ.
~~~

This is at most 160. At zero leftover charge nothing. For two particular prices you can check the following remainders, starting before the first toss.

~~~text
     1 2 4 8 16 32 64 47 13 26 52 23 46

     19 38 76 71 61 41 1 2 4
~~~

Weight the entries by one, a half, a quarter and so on. With k entries add 160/2ᵏ to cover all the rest. Divide each sum by its starting number. That gives

~~~text
      f(1)  <  7 + 9/16
      f(19) <  19/5.
~~~

He pays f(1) in expectation on his very first morning. After that look down the book until he pays again, however long it takes. Possibly for ever.

1. At the first transfer he pays with chance 19/343, and then f(19) on average.
2. On each of the next five quiet approaches to the till the chance is at most 80/(343S). The expected price including the chance of paying is at most 160/(343S). S has at least quadrupled at every quiet transfer. The reciprocals we need here add to at most 1/4 + 1/16 + … = 1/3.
3. Thereafter the chance at j is less than 648/(343Sⱼ), less than 2/Lⱼ. The sum of the reciprocals of the positive squares is less than two. So the whole tail has chance less than 4/5073, less than 1/1024. When he pays here it’s f(1) again on average.

Sum up, even allowing him to get to every one of those counters.

~~~text
     Chance of another payment

        19/343 + 80/(3 × 343)
               + 1/1024    <  1/7

     Expected price of that payment,
     counting zero if none

        (19/343)(19/5)
        + 160/(3 × 343)
        + 8/1024           <  3/8
~~~

Every payment leaves him at the beginning with all four thirds **already paid for**. So the bill over and above the first purchase is less than

~~~text
       (3/8)(1 + 1/7 + 1/49 + …) = 7/16.
~~~

That’s the eight.

## What goes on a button

The boy will never have to remember which of several hundred million million tickets he had. Let him stop distinguishing some of them.

Divide S tickets into bags with one or two bags of every weight, from the lightest up to the heaviest. The weights are powers of two. If S is odd, put one single by. If even, put two by. Pair the rest. Do the same with pairs, then fours and so on till they’re all packed. He’ll remember just the bag. Its chance is its weight divided by S.

For example, sixteen goes into bags of sizes

~~~text
           8      4      2      1      1
~~~

How can he get exact lots of 81 out again when he’s forgotten so much?

He has 343 copies of each bag, one for every way the three distances could go. From lightest to heaviest make up the following parcels, never splitting an old bag.

- Make **81 copies** of the packing of B. One copy for each possible order of four thirds. In the bundling part multiply every weight by g. This gives the right chances for every order and every new bag together.
- In the first six transfers put aside the r leftover singletons individually. He’ll need to know which if he starts tossing. Later simply use the packing of r. He can forget everything on getting one of those bags.

At weight one he needs at most 2 × 81 + 80 separate parcels. He’s got at least 343. Use what he needs and pair the rest up. There’s an even number left, since the total weights match and everything heavier is even.

At each following weight while the old packing lasts, he gets at least another 343 of the right weight besides what he’s paired up. He needs at most two for each order and two for the leftover part. Pair the rest again. Above the old top weight, everything still in hand is of the one weight and the total is exactly what’s wanted. So pairing up still works.

Which bag goes to which place? Pick a fixed order throughout. No more tosses. All this packing depends only on the sizes in the book.

## A night’s work

Besides the reserve bag, he has a fixed little job of remembering from night to night.

| Night in a four | What’s on hand | Ways |
| --- | --- | ---: |
| First | One pointer and three thirds | 189 |
| Second | Two pointers and two thirds | 441 |
| Third | Three pointers and one third | 1029 |
| Fourth | The three relative readings | 343 |

Given the book so far, these ways are equally likely and independent of the bag. He knows which line of the table he’s on.

Lay out the whole list he might have to remember, heaviest bag first. All the possibilities for that bag, then all those for the next, down to the singletons. Number the places on the strip in this order. Ten ordinary two-sided buttons and the face of the loose one give him **2048 settings at each hole**.

At a single weight there can be at most **2058** entries. Go forward 2058 on the list and your chance is at most half what it was. Hence wherever we start on the list, after another 2058 the total chance left is at most half what it was. Count missing places as zero.

And the first 2048 of those entries do at least 2048/2058 of that job, because we put the heaviest first. So each hole removes at least the fraction 1024/2058 of the chance still to go.

Add the chances that he’ll need to get as far as the first hole, the second, the third and so on. A geometric sum gives an average at most **2058/1024**, less than 2.01.

## The forty-third

Through a million mornings S stays below 2 × 5073 × 250001². That’s less than 2⁵⁰ − 2. At most 49 different weights, and he can’t have two bags of all 49. So 97 × 1029 places will do. He can make that many with 49 holes.

I’d like to save her the last six.

The first row of this little count starts at S = 1. Each next row assumes a quiet transfer. That’s all the counting we need, because whenever he has to toss we start the very same list again.

~~~text
    For 250000 rows
        Pack S and count the bags.
        Multiply the count by 1029.
        Count holes at 2048 apiece.
        Find B by the transfer rule.
        Replace S by B.
~~~

The [largest list](../stage/the-last-buttonhole.py) has 87,465 places. That’s 43 holes. And the first time we get up to that last hole is on the third night after **208,543 quiet transfers**. Night 834,175.

It’s the first possible occasion in the game. The boy could have waited quite a bit longer. Even given the book through that evening with no further tosses since the first morning, he has only

~~~text
                    10 in 7,539,148,916,977,517
~~~

chances of using the hole. Just 420 settings in the last bag of weight one, out of 1029 times 307,720,363,958,266 units.

[He’s asked to have the use of it sooner.](the-last-buttonhole.md)

## Could she ever finish the strip?

For any fixed number of private states, however arranged, the boy must pay at a positive average rate in the long run. Here’s a proof that doesn’t depend on my buttons.

Fix the public past and all the girl’s own badges. Even given any news so far the next question has to be uniform on I, N and ?. The next deal opposite her is fresh. Each question has a forced name, so its seven chances have to add to 7/3 by [the promise](in-the-saucer.md#how-much-can-she-hear-upstairs). If she’s entitled to all the later news she’s entitled to ignore it.

So the probability of k successive I’s starting here is 1/3ᵏ.

Suppose he has m private states with chances p₁, …, pₘ given what she knows at the start of this stretch. Count for each state how many of the 7ᵏ lists of companions give those k I’s **without a single toss**. Call the numbers a₁, …, aₘ.

~~~text
           (a₁p₁ + … + aₘpₘ) / 7ᵏ
~~~

is the chance of that quiet run. It differs from 1/3ᵏ by at most the chance of any toss in that stretch.

Now if there’s no uniform positive bill even on some fixed number of mornings, we can find arbitrarily long stretches, in any plans we like, where even one toss is arbitrarily unlikely. We can let him pick the starting chances and the girl’s badges too. Take a sequence with lengths going to infinity and chances of a toss going to zero. Pass to a subsequence where the m starting chances converge.

For each k there are only finitely many possible rows of counts a. One of them must therefore give equality in the limit. With the very same limiting list of p’s, for every k we have a row of whole numbers giving

~~~text
                a₁p₁ + … + aₘpₘ  =  (7/3)ᵏ.
~~~

Choose a largest independent collection of the rows. At most m of them. Those equations are consistent and rational, so by ordinary elimination they have a rational solution. That solution satisfies all the other equations too, since their rows are linear combinations and we know the full system is consistent.

But one fixed list of rational numbers has one common denominator. No integer combinations of them could keep making the denominators 3ᵏ.

So at some fixed length every stretch costs at least some positive amount in expectation. Take disjoint stretches. The boy will hear the halfpenny again.

Reed
