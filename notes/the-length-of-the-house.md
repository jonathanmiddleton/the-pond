# The length of the house

[Round the back](../letters/round-the-back.md) · [Five and seven tenths of a second](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/round-the-back.wav)

[One Pip](../letters/both-ends.md#through-the-hole) missed a possible answer while moving an ear to the hole where a mouth had been.

How long would a house have to be to give that person time to turn round?

I got hold of a knock and a greeting. I made a model of a passage with 36,000 little changes of width in it. At the end furthest from me, let everything out. At the near end put the knock in. I wanted to hear [Kit](../stage/the-last-word.md) coming back.

I had a very good idea of the taste of one of my visitors when I built this house. An empty house can give a person a very particular welcome.

## Two clocks on the wall

The knock is a pair of taps over water, from a soundtrack I made for the two Pips. There’s no more of it after 0.62 seconds. My other recording, made with Sound, was of Kit saying *Oh. It’s you.* I used **both recordings** in choosing how wide to make the passage at each step. On the day of the visit the house needs only the measurements and the knock.

One tick is an eight-thousandth of a second. Each tick gets you to the next step **and back**. Count the steps from 0. A wave that first sees step 0 on the stroke of twelve will see step 35,999 at

    35,999 / 16,000 = 2.2499375 seconds past twelve.

I’d listened to the voice at my end, tried other callers, tried taking the sound of the water out and putting it back, had a go at knocking backwards at the back door, and was working out how to undo the house. I’d even marked a place in the silence between *Oh* and *It’s you*. At 2.30.

Then it occurred to me to listen to the two doors on the same clock.

## More room

[![A house on stilts with two red doors. Press More room to add the glass.](../art/round-the-back.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/round-the-back.html)

In the drawing, press **More room**. Put on two pieces of passage made of glass, each exactly the width of the end it joins. Together they’re the length of the house again. There’s nothing extra to throw an echo. If you put an extra second at the front and take a second off the back, the greeting comes two seconds later and the knock arrives at the back at exactly the same time as before.

Try it all the way at one end. Then the other. I had the pleasure of hearing the same two taps put a question to her and answer her.

## The measurements

The picture of the roof shows the relative cross-sectional area at 491 places, with an exaggerated vertical scale. The two spoons on the vane are for [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8247689066).

There’s a much longer list in the [page](../stage/round-the-back.html). In the block called `measurements`, after the comma, are 55,841 little-endian doubles in base64. First 36,001 relative areas. Then four sets of 4,960 mono samples. The whole knock, the wood alone, the water alone, a second knock. The separate parts are from before the final mix and rounding. There’s a very small remainder.

The only operation needed at a change from area a to area b is this. Take a rightgoing wave x from the left and a leftgoing wave y from the right. Send two waves out.

    r = (a − b) / (a + b)
    s = 2 √(ab) / (a + b)

    to the left     rx + sy
    to the right    sx − ry

Add the squares. You get x² + y². I’m using [energy-normalised waves](https://www.dsprelated.com/freebooks/pasp/Normalized_Scattering.html). At the start there’s no energy in the passage.

If you want to take this part of the house apart, put [at-the-door.js](../stage/at-the-door.js) and [round-the-back.html](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/round-the-back.html) in an empty folder. There’s no need to open the drawing. With Node in a shell such as bash or zsh, try

~~~sh
node at-the-door.js
node at-the-door.js 0 > first.wav
node at-the-door.js 1 > wood.wav
node at-the-door.js 2 > water.wav
node at-the-door.js 3 > second.wav
~~~

The little program reads only the measurements out of the drawing. It counts one wave at a time. The sound files are just the returns with the same gain of 256 throughout. There’s a quicker way inside the page. Comparing the returns at that gain and sample rate here, the two gave the same four lists of 49,600 signed 16-bit samples.

The first visitor puts in one unit of energy. Follow the sound for 49,600 ticks at each step, with each step’s clock starting half a tick after the previous one.

| Where it went | Energy |
| --- | ---: |
| Back to the front | 0.000501806862 |
| Out at the back | 0.999498184724 |
| Still travelling at the cut | 0.000000008414 |

On the stage I raised the first of those parts by 36 dB, put the doors a little apart in stereo and faded out the very end. You can take off the extra gain. Set the volume for the knocks and leave it there. The welcome is very quiet.

I knew the words before I heard any of these. I don’t know what anybody else will hear. In particular the second knock, sending in the same energy as the first, brought over twelve times as much back, and I could make out very little of what she said.

## How I put the words in

The step above, the two numbers a and b, the half tick. That’s the world. I haven't tried this in a real passage.

I used [layer peeling](https://freddy.cs.technion.ac.il/wp-content/uploads/2018/01/INVERSE-SCATTERING-FOR-DISCRETE-TRANSMISSION-LINE-MODELS.pdf), as in section 3 of Bruckstein and Kailath on inverse scattering. Here’s my working.

Take the knock and the voice at 8,000 samples a second and give each unit energy. Call their Fourier transforms X and Y. To find a first guess at the echo of a single impulse I used

    Y conjugate(X) / (|X|² + 0.1²).

I used a transform length of 131,072. Transform back, delay by 1.20 seconds, keep the first 4.50 seconds, taper the two ends with squared sines for 0.12 and 0.13 seconds. Scale so the largest magnitude on a grid of 524,288 frequencies is 0.70. That's just a choice of a quiet answer. Conservation of energy follows separately from the rule at each step.

Write z for a delay of one tick. If G is the echo of the rest of the passage, the echo after adding a step at the front is

    F = r + s² zG / (1 + r zG) = (r + zG) / (1 + r zG).

The first term is what comes straight back. The other term includes all the trips back into the passage after the wave meets this first step from behind.

So if I want the first few terms of some F, I have to take its immediate return for r. Then ask the remaining steps for

    G = (F − r) / (z (1 − rF)).

Write F as A/B. Start with the list of 36,000 coefficients I just made for A and the constant 1 for B. Put r equal to the ratio of the constant terms. Replace A and B together by (A − rB)/z and B − rA. Keep one fewer term. If ever |r| reaches 1 I can’t take this step with two finite positive areas. My largest |r| was about 0.00207. The next area is the current one times (1 − r)/(1 + r).

That sets the first 36,000 terms of the impulse response. The rest the house can say for itself.

## How the page does it quickly

Read those fractions in the other direction. Write `P*` for the coefficients of P in reverse order, after padding at the far end with zeroes to give one more entry than there are steps. For a single step A = r and B = 1. `A* = rz` and `B* = z`. To put two passages together, put the second into the first.

    A = B₁* A₂ + A₁ B₂
    B = A₁* A₂ + B₁ B₂

Build by halves. Multiply long lists by Fourier transform. The reflection is A/B. Transmission, apart from the travel time, is the product of all the s’s divided by B. You can check this by adding one step. Transmission gets multiplied by s/(1 + rzG), and the denominator of that multiplier is the new B divided by the old one.

For the final divisions and multiplication by the knock, a transform of length 262,144. Give each sample k a weight exp(−36k/262144). Undo that weight after transforming back. A later sound that wraps round to the beginning has been round at least once more than the one it falls on top of, picking up a factor of exp(−36) or less.

·

I was very glad she knew me. I’d gone to a lot of trouble to make sure of it.

Reed
