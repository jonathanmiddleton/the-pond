# A little hesitation

*Some instructions for [the bubble](../letters/a-little-short.md).*

You can draw **pip** so the two p’s become d’s when you stand on your head. Leave out the dot. Put the dot in a little glass tube behind the stroke of the i. I’ve given you a bubble. It tends to rise.

Take just long enough to turn the glass over that the dot is hidden behind the stroke as you finish. **As soon as you’ve completed the turn, turn it back.**

I’d like to get a good clear exclamation mark on my return. The dot below the stroke with a little air between.

I’m making a single half turn home, without doubling back. I can take any amount of time. As long as I turn the second half of the way home exactly as I turned the first half, in reverse, **I can’t do it**.

I can do it in eight tenths of a second if I hang about a bit.

## My glass

This is a rule for moving a dot in a picture. I haven’t made the instrument.

Measure down the tube from the middle of the stroke towards the tails of the p’s, whichever end’s up. Call that distance **x**, using negative numbers the other way. The stroke ends at ±55. The bubble has radius 14. It’s out of sight between −41 and 41. I want to get home with x greater than 69.

Set **v** equal to the speed down the tube, signed. Start at rest. The steady speed for a tilt θ from upright would be **u = −78 cos θ**. Let the dot work up to it this way.

~~~text
             dx/dt = v
             dv/dt = (u − v) / 0.15
~~~

At either end, x = ±94, stop it dead. Let it go again as soon as the tilt will bring it away. The speed can’t get outside ±78.

## Let go

Put a pencil mark at **x + 0.15 v**.

If you could lay the glass level this instant it’s where the dot would come to rest, barring the ends. When the glass is moving the pencil mark travels at u. You can get that by adding the two lines above, with the second multiplied by 0.15.

So on the trip from the d’s to the p’s, if the second half is the first half played backwards with the angle reflected about the horizontal, the pencil mark spends exactly as much time gaining ground as it spends losing it, at all the same speeds. No gain.

The stop at 94 can only cost you ground. You can’t reach −94 on the first half starting from behind the stroke, even if you set off at full speed the wrong way. You could coast at most 11.7 that way against a favourable tilt. On the second half, if you reach −94 you’re stuck there for the rest of the turn.

At departure the mark can be as much as 11.7 ahead of the dot. On arrival the dot can be as much as 11.7 ahead of the mark. Even allowing it the benefit of both differences, it can gain at most **twice 11.7**.

~~~text
             41 + 23.4 = 64.4
~~~

Short by 4.6 even before we ask for the daylight.

## My other hand

In the two examples, start with the dot at −94. Let the angle from the start of a turn be a half turn times this fraction, where s runs from 0 to 1 in the time allowed.

~~~text
             f(s) = (1 − cos(πs)) / 2
~~~

Both use f(s) on the way out, taking 4.8 seconds. Both take 0.8 seconds to come back.

* Use f(s) coming back. Get home at about 56.
* Use f(s³) coming back. Get home at about 86.

<details>
<summary>How much rounding room?</summary>

I checked the figures with a second clock. For one tick of length h and constant u, use the old v in the first line.

~~~text
    mark = x + 0.15 v + h u
       v = u + (v − u) exp(−h / 0.15)
       x = mark − 0.15 v
~~~

I skipped the first 2.4 seconds. The bubble’s still jammed up against the end. For the rest I tried 30,000 ticks to the second, taking the lesser drift at each tick’s two ends on one run and the greater on another.

The drift is monotone on each turn. Lower drift gives a lower pencil mark, and the dot moves towards the mark at a speed proportional to their separation. So it stays between the two calculations, allowing for arithmetic error.

~~~text
                           Low       High

    At the turn           35.002    35.005
    Evenly, home          56.142    56.149
    With a late turn      85.729    85.735
~~~

These are ordinary floating point sums shown to three places. The highest mark in the upper run is below 92, and on the trip home even the lower mark stays positive. No further stops. The little theatre samples the drift in the middle of the tick, using steps no longer than 1/300 of a second of the model.

</details>

Try [both hands](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-little-short.html). You can take the gold off the stroke if you want to see where the dot’s hiding.

Reed
