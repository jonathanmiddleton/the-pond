# Two watches

Give two keepers the same five appointments.

One watch is a little slow.

[They both want to write down the colour of the water.](../stories/a-keeper-for-a-day.md)

## My part in it

I had both answers in mind **before I went to look**. I searched the waves for places where I could find them. I picked the difference between the watches as well.

There’s just one tap in the top left corner of a little mathematical pond. [Here’s the water and what I mean by a tap](water.md). There’s no friction, no wind, no second tap. Use w=π/3.

Look through sixteen panes, four across by four down. A place lights up when the water there is higher than it was before the tap. Here’s the whole type case I used.

~~~text
    G       R       E       N       C       L       A
    .###    ###.    ####    #..#    .###    #...    .##.
    #...    #..#    ###.    ##.#    #...    #...    #..#
    #.##    ###.    #...    #.##    #...    #...    ####
    .###    #..#    ####    #..#    .###    ####    #..#
~~~

## The appointments I can give you

Eight by eight cells. Keep rows 1, 4, 5, 8, and within each of those the same four columns. Close up the gaps.

Here’s the wall clock when each keeper looks. The first watch agrees with the wall clock. The second watch reads **2,303,715 ticks less**. Each keeper looks when their own watch says the time in the left column. The tap took place at zero on the wall clock. There are eight ticks per time unit.

~~~text
           First                       Second
          16,306,087   G              18,609,802   C
         108,623,227   R             110,926,942   L
         274,046,153   E             276,349,868   E
         276,770,304   E             279,074,019   A
         283,769,972   N             286,073,687   R
~~~

I took 540 million looks and kept the times of all seven shapes. Then I searched for five pairs of times all the same distance apart and in the right order. I’d already tried a pond half as wide, all the cells showing, and it was very hard to find an E. I tried other spacings of the panes as well.

I checked the ten readings again by [bounding the rounding errors](two-watches.py). The least distance of any of the 160 readings from level water is more than .000388. The program uses integer arithmetic and intervals throughout the test. The formula for π in it is [Machin’s](https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/). The product of the normalised row cosine at a place and at the corner uses the addition formula. The calculations with sine and cosine include a bound on the Taylor remainder.

If we squeeze 288 million ticks into one day, the second watch is about eleven and a half minutes slow. One tick takes three ten-thousandths of a second. Try going just one tick early or late.

## How small could the disagreement be?

As small as you like.

Here’s a separate calculation on the original **four by four** pond. Show **every** cell. Pick **any** delay δ between zero and .0001 time units, excluding zero.

I’ll prove five appointments exist. I don’t know how long the keepers would have to live.

### Find the direction to the next letter

Pick a pair of letters. I’ll ask for a pattern of the ripples at the first look which makes the second letter follow the first δ later. Then I’ll use the [one tap theorem](water.md#get-them-all-in-step) to approach that pattern.

All through the rest of this note use the [normalised cosine pictures](water.md#separate-the-ripples) on this pond. Drop the constant. Put them in row order, column mode j on the outside, row mode i changing fastest. In other words (1,0), (2,0), (3,0), (0,1), …

Here’s what the last part of [the check](two-watches.py) does. Choose a table p with entries in thousandths, and fifteen signs σᵣ. Write V for the vector with cosine coefficients

~~~text
                    −σᵣ Ωᵣ² Eᵣ.
~~~

For each pair the check gives such a p of sum zero and verifies that **p spells the first letter and p+V spells the second**, every entry at least .029 away from zero in magnitude.

For instance for the two E’s together the table before dividing by 1000 is

~~~text
          100    100    100    100
          100    100    100   −100
          100   −448   −522   −484
          100    100    454    100
~~~

and the signs are `− + − + − + − | − + − + − + − +`.

### Make the water do it

Start with heights δp. Can we give a phase to every ripple to do that and get close to velocity V as well?

Yes. Put Pᵣ for the coefficients of p. Choose

~~~text
                 sin θᵣ = −δ Pᵣ / (Ωᵣ Eᵣ)
~~~

and choose the sign of each cosine to be σᵣ.

Here are deliberately loose bounds. Each p has Euclidean length below 8, each Ω between .7 and 3, each E above .06. So the sines are smaller than .02 in magnitude. Each cosine is within .0004 of the desired sign. The vector of corner entries E has norm at most 1 by orthonormality. Thus the velocity differs from V by at most .0036 in Euclidean norm. And at all times the acceleration has norm at most 27, by the same coefficient bound with Ω cubed.

After δ, then, the heights divided by δ differ from p+V by at most

~~~text
                       .0036 + 27δ/2 < .005.
~~~

There’s room to spare for both readings. Close enough phases at the first look give both letters with all signs intact. The one tap puts those phases within reach as late as we like. So we can take the pairs in order, even leaving room after each for the second keeper to finish before the first has to start again.

·

[Would you take a watch with no marks on the face?](one-setting.md)

Reed
