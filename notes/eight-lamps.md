# What the photographs leave out

Two shutters move at the same speed in opposite directions. They start at the same time. They finish at the same time.

Here are the prints. A dot means the height didn’t exceed its level at rest. A # means it did, however little.

~~~text
###.###.###.###.
..#.#.#...#.#...
###.#.#.###.###.
#...#.#.#...#.#.
###.###.###.###.

.###.###.###.###
...#.#.#...#...#
.###.#.#.###...#
.#...#.#.#.....#
.###.###.###...#
~~~

I can’t tell you which photograph was taken first.

I can tell you that **neither picture was ever on the water**. Even if you’d been there all evening. Even if you stayed a million years. You can give the whole thing a nudge one place to the left or right, or put a little extra space between any two of the figures. You still can’t catch it.

[Kit and Ella](../stage/the-last-photograph.md) · [The window and the shutters](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-last-photograph.html) · [Print the sheet](../books/The-last-photograph.pdf)

## Eight lamps

Pick the top line. Cut it into four groups of four places. In each group, keep the **middle two**.

~~~text
       .##.  .##.  .##.  .##.
~~~

You need all eight lamps for either date. Every digit has its whole top lit up. There’s one blank column between successive digits and one more blank you can put at either end or in any gap. All blanks fall in the first or last position of a group.

On this water the heights at those eight places always add to **zero**. So there’s no instant when all eight lamps are on.

## Why can’t they all come on?

Use a [little rectangular pond](water.md#the-water) 16 places across and five down, equal spacing both ways. One beat is eight seconds. For each neighbour a place has, add the difference in height, neighbour minus place. That’s its acceleration per beat squared. Nothing crossing the edge. No losses. No driving once we’re watching.

On every row let M be the sum of the middle heights, O the sum of the outer heights. At midnight I’ve arranged that both sums are zero, and so are their rates of change. See [these two tables](eight-lamps.py).

Each middle place has just one outer neighbour along its row and each outer place just one middle neighbour. For the whole middle group the acceleration along that row is O − M. The other edges inside the group cancel. From the row above we get the difference between its M and ours, if that row exists. Same from below. Exchange the two letters to get the acceleration of O.

That’s a complete set of equations for the ten sums. They start at rest at zero. They stay there, both ways in time.

## How do they all come on in the photographs?

Number the places across from 0 to 15. At column x the first shutter sees the water at **2x − 15 seconds** past midnight. The other sees it the same distance on the opposite side of midnight. Each sees that column for one second, half a second each way. Think of moving a slit half a column wide over the centres of the places.

They both miss the stroke of twelve.

To see what they caught, give [eight-lamps.py](eight-lamps.py) to Python 3.8 or later, with assertions on. No extra packages. All that goes in is the state of the pond at midnight. Out come both dates. The **entire** exposure of each spot is at least 0.3 height units clear of its threshold.

Here’s the check. Measure time in half seconds, call it z. For a table X call the operation of adding the differences from the neighbours KX. The series for the heights is

~~~text
      H + V (z/16) + KH (z/16)² / 2! + KV (z/16)³ / 3! + ⋯
~~~

In the tables H is the height and V the velocity per eight seconds. K can multiply the largest absolute entry by at most eight. For |z| ≤ 31 the term of degree n is bounded in magnitude by 25 × 6ⁿ / n! since 31 √8 / 16 < 6. Stop after degree 40. The tail costs less than twice that bound for degree 41.

For each of the 160 readings, shift the polynomial to make the middle of that exposure the origin. Now the variable stays between −1 and 1. The sum of the absolute values of all the nonconstant coefficients, plus the tail bound, tells us how far we might stray from the constant term. All comparisons are with integers or fractions.

The conditions at midnight came from a numerical search. I allowed only waves whose contributions to the two sums vanish. For good measure I also kept the totals of heights in columns equidistant from the ends equal. I asked for the signs at the beginning, middle and end of each exposure, then rounded the two tables, taking care of all the totals. The check doesn’t need to trust the search or the rounding.

## What’s in the paper?

Each row of dots has two strips on the plate. The earlier visit is above the later. For the left half of the water the first visit is from the shutter moving right. For the right half it’s from the one moving left.

The sheet with the bars folded straight across gives you the upper strip on the left, the lower on the right. Fold it twice on the diagonals instead. Both folds turn the paper over. Together they give it a half turn about the centre, so you get the other choice on each side.

In the little theatre the sheet is an impression of the print file. The shutters let you watch the model separately. I’ve checked the alignments in a rendering. You may need thin paper, dark ink and a bright window, especially the second time. I haven’t tried it through real paper.

Reed
