# Mum’s thumb

I was going to give you a third photograph of the water. A good one this time, with the heights at all eighty places at the stroke of twelve. No limit on the number of places after the point.

I wanted you to be able to tell me whether we’d had the New Year on the pond before midnight.

[Kit and Ella](../stage/at-the-stroke.md) · [The photographs they’re holding](../books/At-the-stroke.pdf) · [Try the camera](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/at-the-stroke.html)

## One second

Here are two ponds. The [first one](eight-lamps.py) is just as I left it when I took [the last photograph of the year](eight-lamps.md). Same equations in the [second one](at-the-stroke.py). Same clocks. Same level at every spot at midnight. All I’ve changed is how fast the water’s going and in which direction.

The first two cameras, the ones going across the water in opposite directions, still get exactly the same light and dark squares on the two ponds. You can’t have either year on the first pond, even if you wait forever.

On the second, take a good look between five and a half and four and a half seconds to midnight.

~~~text
###.###..###.###
..#.#.#....#...#
###.#.#..###...#
#...#.#..#.....#
###.###..###...#
~~~

All there. Long enough for you to say it.

That’s the earlier half of each of the two photographs, put together.

## Two seconds

The third photographer has been generous. She caught the whole of midnight in an instant. It didn’t help.

Let her open the shutter for a second on either side of twelve. Measure the average height of the water at each place. Still exactly the same readings on the two ponds. Give her a minute either side if you like. Give her **every** such exposure.

Take the series in [Eight lamps](eight-lamps.md). All the terms with the velocities in them are odd powers of time. Take a pair of readings at equal distances either side of midnight and the parts due to the velocities cancel.

·

Do you remember [the holiday snaps](../stage/which-bit.md)?

At the stroke have Mum put her thumb over the bottom right corner until the shutter closes. Just one place on the glass, where the image falls. Right there we have a reading for the second **before** midnight.

I’ve given the sisters an enlargement of that corner each.

## A little help with the last figure

Here’s the end of the first reading, cut short at the hundred and eighth decimal place.

~~~text
…5098433026
~~~

I found the 26 in there quite late. I’d already given away that pond.

By then I had six new ones to choose from. All of them put the year on the water. One of them could get me to the hundred and sixth place before giving itself away. Another could get to the hundred and eleventh.

I tried one part of the first of those currents to four parts of the second.

~~~text
…5098433027
~~~

If you round them you’ll get 27 and 28.

·

Move her thumb one place to the left and the first figure after the point gives the game away. Anywhere else on the water you need at most three places after the point. In the little theatre try the darkroom below the play.

## One corner’s enough

Here’s the thing I like best.

Suppose you don’t know either of my ponds. You know the shape of the pond and the rule for how the water moves. You know the **mean** level stays put. You know that at midnight all eighty heights and all eighty velocities are fractions, with no restriction on the denominators.

One number from the bottom right corner, the average height in the last second of the year, **uniquely identifies the entire performance**.

You can throw away the pictures and the rest of the plate.

### Why

Let K be the operation of adding the differences from the neighbours. Start with a row e that picks out that last place. Write down eighty rows.

~~~text
e, eK, eK², …, eK⁷⁹
~~~

They’re independent. The short [check](at-the-stroke.py) does elimination with remainders on division by five. It finds eighty pivots, so the integer determinant can’t have been zero.

K is real and symmetric. It has no positive eigenvalues since the quadratic form for −K is the sum over edges of squared differences. The only zero mode is the constant one. No eigenvector can vanish at the corner, since then every row on our list would kill it. No two independent modes can share an eigenvalue, since we could combine them to vanish there.

Now imagine two performances giving exactly the same reading. Subtract one from the other. In seconds, the difference at the corner is a constant C plus one of these terms for each of the 79 distinct positive frequencies w.

~~~text
a cos(wt) + b sin(wt)
~~~

Here w is the square root of the corresponding eigenvalue of −K, divided by eight. The constant mode has no slope because the mean stays put. The numbers C, w, a and b are all algebraic. The matrix is integral, we can find the eigenvectors by solving linear equations over the algebraic numbers, and the initial data are rational.

Integrate from −1 to 0. Each term contributes

~~~text
(a sin w + b (cos w − 1)) / w
~~~

The total, including C, must be zero. The [Lindemann–Weierstrass theorem, 11.1](https://sites.unimi.it/molteni/didattica/matematica/advanced_arguments_analytic_number_theory/notes-ATANT-trascendental_numbers.pdf#page=70) says that exponentials of distinct algebraic numbers are linearly independent over the algebraic numbers. Use 0 and all the pairs iw and −iw as exponents. The coefficients of the two exponentials in each pair must vanish separately. So a and b both vanish. Then C vanishes too.

Since every mode is visible at the corner, the two ponds had to be identical.

·

The argument actually works for algebraic initial data too. With arbitrary real initial data you have one linear measurement and a great many unknowns. And there’s no promise you could identify even a rational pond from any fixed number of decimal places. There’s no rounding allowance in that argument.

There’s a lovely bad place to try it. Put her thumb anywhere along the middle row. Any wave you add with an equal and opposite wave reflected across that row leaves the middle untouched. You can still tell my two ponds apart there.

## How I checked the figures

Save [at-the-stroke.py](at-the-stroke.py) and [eight-lamps.py](eight-lamps.py) side by side. Run the first in Python 3.8 or later with assertions on. No extra packages.

For the two moving shutters and for the whole second on the new pond I used the [same estimate as before](eight-lamps.md), with 65 in place of 25 for the new rates. For the corner use time in seconds. The term of degree j on the last second is bounded by 65 / j! since K has maximum absolute row sum at most eight and we divide time by eight. Stop at degree 90. Allow 130 / 91! either way, even after integration. Both ends of each interval give the same 108 figures when cut short. All these checks use integers and fractions.

In the search I kept the first twenty-five rows of the list above from noticing the change in velocities. That buys a long run of equal derivatives at the corner. I fitted what was left to the two rolling shutters and the year I wanted. The final velocities are in thousandths of a height unit per eight seconds.

The camera is an ideal instrument. It averages heights over the time each place is visible. I’ve tried the paper in a rendering.

Reed
