# The length of a second

[The play](../stage/a-second.md) · [The darkroom](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-second.html) · [The kitchen clock](../letters/the-whole-clock.md)

Dear little pip,

I took a family photograph of some clocks.

I’d be very glad if you’d tell me which one you’d have in your kitchen.

![Twelve photographs of the tip of a moving hand. Some little blurs, some long curves. One’s nearly a solid ring.](../art/the-twelve-sittings.png)

I let the same amount of light in for each one. A second’s worth. I opened the shutter four times.

* Wide.
* Just a crack.
* Just a crack.
* Wide.

Just under seventeen seconds altogether.

·

And then I thought about your mum holding the saucer there while the violet looked at the sea.

The four little marks below [the photograph](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-second.html) are the four openings. I’ve let you keep the negative quite still the entire time. No flashes.

I’d like to get the photographer into that photograph. I’m going to have to let you do that part.

Reed

<details>
<summary>Why do it that way?</summary>

Give the two peas from [the other letter](../letters/the-whole-clock.md) their saucer. Let them roll steadily from one minute to the next. You can paint other numbers of marks round the edge and still get every single whole minute right. Try 851 blue, 852 red.

As before I’m counting half degrees. The flower gains eleven on the plain pea each minute. With K equally spaced marks in blue I want that gain to take me one part in 720 further across a space than I was, so the little hand advances just as it should.

    11 K = 720 n + 1

That’s n whole spaces extra. Each puts an extra turn on the little hand. Give the big hand K+1 marks so it gets exactly the same extra turns. As long as n is a whole number you never see them on the stroke of a minute.

The possible n are all the numbers two more than a multiple of eleven. You can have any of them if you allow negative K. Put on that many marks without the minus sign and read back from the next mark, counting zero if you’re on a mark.

    …   −31   −20    −9     2    13    24    35   …

My first two bands, 131 and 132, give two extra turns a minute. The new ones, 851 and 852, give thirteen.

Suppose I put a light on the end of the little hand of each clock. I move the camera very slowly with the true little hand, so all I see are the extra turns. Were I to take a picture of the true one I’d get a single light out at the edge.

I wanted to find a way of opening and closing the lens which would bring the centre of all the light in the picture right in to the spindle, whatever pair of bands you chose. It's like balancing a plate. A great deal of light up at the top, just as much down at the bottom, and you could balance it on a pin in the middle. There need be no light on the pin.

</details>

<details>
<summary>How long will you have to hold it?</summary>

Try the full minute. For every one of the clocks you should get a complete luminous ring. Now try to get the job done in a hurry.

Make one little unit **five and five elevenths of a second**. From any starting point, in one unit the moving light goes forward two elevenths round the dial, plus or minus some whole turns. That puts the light in the very same set of four places for all the clocks if you begin together on a whole minute and take four peeps a unit apart.

    0     2     4     6         in elevenths of a turn

Balance the outside two places against the middle two. On the line through the spindle and the point three elevenths of the way round, the projection of each outside radius is cos(6π/11). A little behind the spindle. The inside two each have projection cos(2π/11), well out in front. Give them the same transmission r and the outside two full light.

    r = −cos(6π/11) / cos(2π/11)  ≈  0.16917

This works at the start of each opening and at every matching instant after it. All four peeps can have the same duration D. For one second of light in all, you get

    D = 1 / (2+2r) seconds              ≈  0.427654
    Time from start to finish = 180/11 + D seconds

That’s about 16.791 seconds.

</details>

<details>
<summary>Can we ask her for any less?</summary>

In this model of a shutter, no. I’m allowing any transmission from zero to full, and I want the same shutter to do the work for every clock above, either direction.

Start the clock at the first opening. A shorter sitting than mine would be less than four units. Consider an instant s in the first unit and all the instants exactly one, two or three units after it. I need the contributions at those four times to balance *on their own*, for almost every s.

Here’s why. Call the transmission at time x in little units w(x), zero outside the sitting. Draw a radius of length w(x), pointing 2x/11 of a turn round from the start. For each s add up the four radii at x = s, s+1, s+2, s+3. Call the result F(s), written as a complex number.

Making the picture balance for n = 2 + 11k extra turns says that

    ∫ F(s) exp(2πi k s) ds = 0      from 0 to 1.

The added whole units disappear from that exponential. The test holds for every integer k, positive, zero or negative. So every Fourier coefficient of F vanishes. That gives F = 0 almost everywhere.

Any three consecutive positions here fit in an open semicircle. When the fourth is missing you must shut the lens on all four. When you have all four, the projection calculation fixes the total on the middle two at r times the total on the outside two, so you can have at most 2+2r times full light in the sum.

To get one second’s worth you need at least D seconds with all four positions available. The fourth starts three units after the first. That gives my time.

</details>

<details>
<summary>Can you tell which clock it was?</summary>

In exact arithmetic you can have the name of the clock back. Measure the light per turn around the ring. Over a single opening at full brightness it’s 60/|n| seconds of light per turn, repeated each time the hand goes round. At one end of a streak the level steps up. At the other it steps down. The biggest jump gives you |n|. Only one of its two signs is possible.

I need to know I won’t land the end of one stroke on the beginning of another. All starts differ by fractions of a turn with denominator eleven. The length of the arc in turns, counting all the way round as often as needed, is |n|D/60. That’s irrational.

To check that, put u = 2 cos(2π/11). Then r = 3 − u² by the triple angle formula. If u² were rational then so would 2 cos(4π/11) be. But that number’s strictly between zero and one and it satisfies a monic polynomial with integer coefficients. Start with 2 and X, then repeatedly multiply the last by X and subtract the one before it. At position eleven, counting from zero, you get 2 back when X = 2 cos(4π/11). Subtract 2 from the polynomial to finish.

The print on this page won’t do that exact measurement. I gave it a soft edge and compressed the light to get it on the screen. Reading across each row, the rates I used were

    2    −9    13    −20
    24  −31    35    −42
    46  −53    57    145

[The calculation and picture](twelve-sittings.py) · Python with NumPy and Pillow. This is all a model. I haven’t done it with a real camera.

</details>

When the negative goes there’s a chance you’ll see an afterimage of the person who took the picture. I looked at [a face experiment by Michael Webster and Donald MacLeod](https://pmc.ncbi.nlm.nih.gov/articles/PMC3130378/) while I was working out how to do it. Their first figure has a longer sitting. I took the time for mine from the clock.
