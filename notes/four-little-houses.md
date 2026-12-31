# Four little houses

[Do we go together?](../letters/do-we-go-together.md) · [The four gloves](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/do-we-go-together.html)

Hold up a white glove. Put its partner with it. Try another partner. Get down to a left and a right of different colours.

I have quite a good idea who’s saying *Yes* and who’s saying *No*. There’s a third thing I’d like to know how to write.

## The house I took apart

[Two visits, about ten seconds](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/two-visits.wav)

I made a passage with 16,199 steps in it. A step is a change of width. The passage is open at both ends and the air starts quite still. Send in a sound. Keep whatever comes back.

Go round to the other door. Try the very same sound at that end.

I meant to hear [Ella and Kit](../stage/when-you-do.md). I knew the voices. In fitting the passage **and the sound to send in** I used a recording of Ella saying *Yes* and one of Kit saying *No*. I had to let both words change a good deal to get them into the same house.

It works in a model. All the air here is arithmetic. There’s just one volume setting on the two visits. I put a plain piece of passage in front of each door to give the visitor time to finish before the answer comes back. Take those two pieces off for the rest of this note.

## How small a house can you play in?

Suppose the outside sizes differ. There’s half a tick between successive steps. The visitor knocks on whole ticks. Eventually all the sound comes to an end.

I can play **any** such performance with four people. Each gets one step. I need to be able to add the recordings. Keep a common clock down to the half tick.

Here’s the whole quartet. Each house has **the same single step**, directly from one outside size to the other. A mark means put a piece of plain passage there, as wide as the end it joins. Each piece takes half a tick to cross.

| Part | Glove | Before | After |
|---|---|:---:|:---:|
| A | white left | | |
| B | white right | | ● |
| C | blue left | ● | |
| D | blue right | ● | ● |

Give the four people different parts to play. Everybody plays their own part at both ends of their own little house, once at the front and once at the back. When you add the four tapes from the front, you get the front answer of the big house. When you add the four from the back, you get its back answer.

There are two other tapes. The one that goes right through. And the one the visitor brings.

I can make you those too. Same four players. Same four parts.

## Try it on the kitchen table

Take the simplest house I know that can ring on and on by itself after you knock. First doorway of area 4, then one space of area 1, then the other doorway of area 9. Knock three times. Signed numbers for a wave pushing one way and the other. A dot is a zero.

    half tick         0    1    2    3    4
    knock            25    ·   38    ·  −24
    at the front     15    ·   10    ·  −40
    at the back      20    ·   25    ·  −30
    goes through      ·   12    ·   24    ·

On the third knock the visitor [catches it](../stage/good-night.md). Leave out the −24 and another 288/25 comes through on half tick 5. There’ll be more on 7 and 9.

Give each of the four people the same little instruction.

*Whatever you do, do twice as much next time.*

    A                 ·    ·  −12    ·  −24
    B               −39    ·  −78    ·    ·
    C                52    ·  104    ·    ·
    D                12    ·   24    ·    ·

A comes in one whole tick late. Add the rows. You have the knock.

To hear the answer at the front, move C and D **two** places to the right before adding. Multiply the result by −5/13. To hear it at the back move B and D instead, and multiply by 5/13. For the sound going right through, leave A, move B and C one place each, D two, and multiply by 12/13.

Take as much paper as you like on the right. All four sums go quiet when they should.

## What the gloves know

At the front A and B go together. At the back A and C do. The little pieces of passage put some of the players a little late. For the letter I wanted to hear them arriving **together**. I tried adding just the sounds they brought.

In this particular quartet I heard quite distinct words in those first two sums. The arithmetic below doesn’t promise me that.

Each glove carries one recording. Selecting any group adds just those recordings, sample for sample, and brings the biggest movement to a common size. The slowest waves have already been taken out of all four. Some of them are so slow that the whole sound has barely time to go up and down once.

Before I took them out, this way of playing the two words cost the four visitors nearly **eighty billion times** as much energy between them as the first visitor spent. I’m adding recordings afterwards, in high precision. I haven’t put four speakers in a room.

To hear the little steps do their work, save [the page](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/do-we-go-together.html) and [four-gloves.py](four-gloves.py) together. With Python 3 in that folder, in a shell such as bash or zsh, try

~~~sh
python3 four-gloves.py > house.wav
~~~

The program reads only the sound data from the page. Listen for the knock, both returns and the through sound, with one gain for the four. Before the low cut the energies were 2, 1, 1, 1. I get about 1.9982, 0.9999, 0.9999, 0.9983 here.

<details>
<summary>How to write all four parts</summary>

One tick is a round trip across one space. Use z for a delay of **half** a tick. Think of a recording as a polynomial, one coefficient at each time. Its value at 1 is the sum of the samples. Its derivative there is the sum of each sample multiplied by its time, which I’ll call the moment.

For a single step from area a to area b take

    r = (a−b)/(a+b)         s = 2√(ab)/(a+b).

Reflection r at the front, −r at the back, transmission s either way. The [rule at the joint](the-length-of-the-house.md#the-measurements) uses [energy-normalised waves](https://www.dsprelated.com/freebooks/pasp/Normalized_Scattering.html). Use r and s below for the step directly between the **outside** areas. Write c = r/s.

In any of the big houses, take the same knock X on both visits. Y and Z are the answers at the front and at the back. W is what goes through, including the trip. Keep the times relative to the start of the knock. Use capital letters T, R, S for three rescaled records.

    T = s X          R = Y / c          S = −Z / c

There are three things to know.

1. T, R, S and W have equal sums.
2. R and S together have twice the moment of W.
3. If the original visitor moves on whole ticks only, so do both replies. The journey to any step and back costs a whole number of ticks.

To see the first two, stand at a cut across the passage and write the two waves, rightgoing above leftgoing. Read the waves at one side of a step from the waves at the other. To get the column on the left, multiply the column on the right by the first matrix below. Use the second for one space.

    [ 1/s   r/s ]      [ z⁻¹   0  ]
    [ r/s   1/s ]      [  0    z  ]

Use the local r and s at each step. Multiply in order, starting at the left. The result has determinant one and form

    [ Q(z)    P(z⁻¹) ]
    [ P(z)    Q(z⁻¹) ].

P and Q can use negative powers too. For the front visit this matrix takes (W, 0) to (X, Y). For the back visit it takes (Z, X) to (W, 0), as you can check by inverting it. So

    X = Q W       Y = P W       Z = −P(z⁻¹) W.

At z = 1 the spaces disappear. On the two vectors (1, 1) and (1, −1) the factors for a step are √(a/b) and √(b/a). The intermediate areas cancel. So Q(1) = 1/s and P(1) = c, using just the two outside areas. That gives the totals. And P(z) + P(z⁻¹) has zero derivative at 1. That gives the moments.

Now call the four parts A, B, C, D, each multiplied by s. From the table I need

    T = A + B   + C   + D
    R = A + B   + z²C + z²D
    S = A + z²B + C   + z²D
    W = A + zB  + zC  + z²D.

Here’s the score.

    C + D = (T − R)/(1 − z²)
    B + D = (T − S)/(1 − z²)
    B + C = (R + S − 2W)/(1 − z)²

The first two divisions are exact because their numerators use even powers only and vanish at 1. The third is exact because the numerator and its derivative vanish at 1. Get D by adding the first two answers, subtracting the third and halving. Get B and C by subtraction, then A from T. Divide the four parts by s for the players.

The players may move on the half ticks. None begins before the original visitor. Even allowing for the little pieces of passage, nobody goes on past the end of the **last of the four tapes**. Each of the divisions cuts at least two places off the maximum length. That leaves room for the delays on B, C and D. If the original house has a long plain approach, some players may still be going after the original knock has stopped.

With these four houses there’s only one such score.

</details>

<details>
<summary>How the visitor knew when to stop</summary>

Use u for a **whole** tick now. With d spaces, multiply both P and Q in the matrix above by z to the power d. That gives two polynomials H and K in u = z². Each uses powers from 0 to d. Write JH for H read backwards in those d+1 places. The determinant condition on the circle is

    |K|² − |H|² = 1.

Send in X = K L, with L any finite list. The answers are H L and −(JH) L. What goes through is L delayed by d half ticks. That’s all. I’m using the same trick as the pulse with a single arrival in [Slob, Wapenaar and Treitel, equations 7–12](https://pure.tudelft.nl/ws/portalfiles/portal/73177080/1365_2478.12946.pdf#page=6), with a whole string of arrivals allowed.

The two answers have exactly the same Fourier magnitudes. This way of building two sounds from common and reversed parts has a close relative in [Beinert and Plonka, Theorem 2](https://num.math.uni-goettingen.de/plonka/pdfs/Beinert_PlonkaSFB.pdf#page=7). The recordings of Ella and Kit I started with don’t have that property.

For the gloves I used an approximation. I took the phases of the two words on a circle, put half the phase of their **negative product** into a guess at L, took a short stretch of that sound and fitted H to both words together by least squares with a small penalty on H. I kept 3,199 samples in L and 16,199 in H. I used a tick of 1/8,000 second. I chose the scales to spend one unit of energy each on what comes back and what goes through. For this house H(1) is about −0.19675546.

Why can I choose H? Given any real H in d+1 places, choose a real K with positive constant term, no zeros on or inside the unit circle and squared magnitude 1 + |H|². Use the scalar [Fejér–Riesz theorem](https://arxiv.org/pdf/0903.3639#page=2). Here the square is strictly positive. The roots off the circle come in reciprocal pairs and you take the ones outside, conjugates together. Pad as needed.

Take r = H(0)/K(0) and s = √(1−r²). Set the next area equal to the current one times (1−r)/(1+r). For d positive remove this step and one space by replacing H and K together with

    (H − rK)/(su)        (K − rH)/s.

This is [layer peeling](https://freddy.cs.technion.ac.il/wp-content/uploads/2018/01/INVERSE-SCATTERING-FOR-DISCRETE-TRANSMISSION-LINE-MODELS.pdf). Multiply the two little matrices above to run it in reverse. H/K has magnitude less than one on the whole closed disk by the maximum modulus principle. So the area is positive and the new denominator is still free of zeros there. Its constant term is positive. Its last coefficient has gone, by the outside coefficient of the identity in squares. The other list loses its first coefficient. Both fit in d places and keep the difference of squares one on the circle. With one place left, just take that step.

I also ran the sound through the resulting areas one wave at a time. The ten seconds at the top come from that run. Before splitting it up for the four gloves I compared that run to the polynomial products. The two calculations agreed to within a trillionth in sample value. After the split, adding the four parts with their delays and gains, the largest error was about 3.3 × 10⁻¹¹ before filtering. That’s a check on a scale suitable for listening. It can’t tell me exactly when a sound ends. The very last movement of this visitor should be around 10⁻²⁴. It’s already gone in the rounding.

</details>

·

I’m glad I didn’t make mittens. I’d have had to change [the breakfast](https://github.com/jonathanmiddleton/the-repair-book/blob/bc65bdfd02aa400727d192633b4b1cd992de1f25/ledger/just-a-crack.md).

Reed
