# Three ways of getting to the landing

I gave two keepers of [the mathematical pond](water.md) an appointment **before** I worked out what to do with the willow switches.

Here’s [the name I wanted](willow-name.txt), one decimal height at every place on the water. The mean is zero apart from rounding. It’s [the bats’ handwriting](../letters/the-fifth-bat.md), with a much longer foot on the L. I asked for every part of the water to stop moving as well. The last tap has to be at least **144 beats** before the appointment.

Here are [all the taps](willow-score.txt). Start at rest on beat 0, one line per beat. A number is the strength of a push down on the water. No pulling. The last line is beat 16,383. Go up to the landing. Look on beat **16,527**.

There are two places to tap, the corner (0,0) and its neighbour (1,0) on the long side. Number columns and rows from zero.

| Choose | What to play | Effort below |
| --- | --- | ---: |
| Together | First column in the corner, second next door, both on every beat | 0.39 |
| One switch | Third column, moving back and forth, start in the corner | 0.86 |
| Two shifts | Fourth column, first 8,192 in the corner, rest next door | 2.16 |

**Effort** here is the square root of (sum of all squared strengths / 16,384). Count both sticks in full. This measures something about the taps, nothing about the cost of learning to play them or moving a switch.

Each score hits the appointment with errors under one billionth in the height and vertical velocity of every place. The numbers in the table are upper bounds for particular performances. There’s room for better ones.

**Keep one switch in any one place** and it takes more than 14, even if you let that keeper pull as well as push. Same number of beats. Same appointment. Give her a tolerance of one hundred millionth in height and speed at every place. Give her a boat. Let her pick from all 2,048 spots.

It’s important I asked for that much precision. For comparison, in a numerical trial at the corner I dropped the condition on the speed. An effort of about 1.225 got the picture to within two billionths at the appointment. The peak vertical speed was over five. The effort bound is about getting the name **and the stillness**.

[The letter](../letters/a-long-way-under.md) · [The water](water.md) · [The scores](willow-score.txt)

## What the water can tell you

Imagine arriving just as the last switch comes away.

Follow any one of the three scores. From that moment on you see the **same** water, up to small errors. Run the water backwards and you still can’t tell who was there. In fact, let it go forwards past the appointment. For 144 beats you’ll see all the heights you missed on the walk up the bank, in reverse order.

There are two separate reasons.

* At the appointment the velocity is zero. Every free oscillation is then a cosine about that instant. There’s your walk back. Even the edge currents vanish at an exact stop in these performances. They start at zero and every change is a weighted difference of a potential. Zero divergence then gives a potential in the kernel of L, a constant.
* Give me exactly the same heights and velocities at one instant and I have the same free oscillations, both ways, up to the next or previous tap. I can’t recover the taps themselves that way.

This goes beyond what you can tell by looking at a screen, or by rounding off the last few places of a decimal. **There are exact versions of the three scores.** I don’t have a small bound on their effort. I’ll show you how to make them for any mean-zero picture at all. You can specify a mean-zero velocity too.

## One wave at a time

Use 64 columns and 32 rows with w = π/3. Little currents between immediate neighbours, no flow through the walls, no drag. A tap of strength p at a cell kicks an outward current of strength p along each horizontal edge and wp along each vertical one.

In a [cosine picture](water.md#separate-the-ripples) of angular frequency u, let E be its entry at the cell you tap. Use the pictures of norm one. A tap on beat k contributes

~~~text
     height at T       −u E p sin(u(T − k))
     velocity at T     −u² E p cos(u(T − k)).
~~~

The constant picture stays zero. The other 2,047 pictures have u greater than zero and less than π. At every cell, every E is nonzero. In a row a zero would require i(2x+1) to be an odd multiple of 64 for 0 ≤ i < 64. The same argument works down a column with 32.

## Enough time to write anything

Take **8,192** tapping times with equal spacing b, either one beat or two. One place. An initial state you know. Subtract what that state and any other planned taps would do on their own. You now have two real numbers to make up in each nonconstant picture.

Package the strengths in a polynomial P, one coefficient per tap, beginning at power zero. At each of the 2,047 points exp(−ibu), the real and imaginary parts of P specify the cosine and sine sums in the formula above, after a rotation by the angle from the first tap to the appointment. All multipliers you need to divide by are nonzero.

The points and their conjugates are all distinct. Below I give an integer check. Specify the required complex values, and the conjugate values at their reflections in the real axis. Interpolate through all 4,094 points. There’s a unique polynomial of degree at most 4,093, since the difference of any two would have too many roots and the linear system is square. Reflecting and conjugating gives another solution, so the coefficients are real.

Now for the **downward** pushes.

Fold each angle bu to θ in (0,π) by letting a conjugate pair share its positive angle. Take d to be the first whole number for which dθ exceeds π. In these cases (d−1)θ is strictly below π. At both points of that pair this polynomial is zero, by the sine subtraction formula.

~~~text
     sin θ  −  sin(dθ) z^(d−1)  +  sin((d−1)θ) z^d
~~~

All three displayed coefficients are positive. Multiply these little polynomials together.

| Spacing | Degree of product | Largest d |
| --- | ---: | ---: |
| One | 5,322 | 65 |
| Two | 5,213 | 33 |

Fill the remaining degree up to 8,191 with a factor 1 + z + ⋯ + z^r. Now **every** coefficient is positive. Start with this last factor and multiply by the little ones in any order. The two end terms alone give overlapping blocks of positive coefficients at every multiplication.

Add enough of this completely silent score to the interpolating polynomial to make all the strengths positive.

This proves the claim for all three arrangements. Fix any positive taps you like on one of the two places. That leaves at least 8,192 evenly spaced appointments on the other. Extra taps can be fixed in advance too. In particular the second keeper can do this with any known water the first one leaves, subject to conservation of the mean.

That is an extravagant way to do it. The actual numbers in the drawer are much smaller.

## How I found the scores

Centre time on t = (16,384 − 1)/2. At a fixed cell write

~~~text
     C = sum pₖ cos(u(k−t))        S = sum pₖ sin(u(k−t))
     a = u(T−t)                    A = −u E
     C = (sin(a) H + cos(a) V/u) / A
     S = (−cos(a) H + sin(a) V/u) / A
~~~

The last two lines specify what I need for a height H and velocity V in this picture.

This is a real linear system with 4,094 rows, two per wave. For a second cell multiply that tap’s entry in each row by the ratio of the E’s, second cell over first. Make one column per permitted tap. Call the matrix F and the right side g. I tried the solution with the smallest sum of squared strengths

~~~text
     p = Fᵀ (F Fᵀ)⁻¹ g.
~~~

It has the right moments and it’s perpendicular to every change that leaves them intact. I used linear solves, with a correction for residual error in the two single-switch scores. To turn pulls into pushes I projected a constant row of taps off the row space of F. In these cases I got positive taps everywhere. With two simultaneous switches I could do this separately at the two places. I mixed in a little more of this silent score than I needed to get rid of the last pull. For the trial allowing movement I used just the rows for the heights themselves and the same projection trick.

None of the bounds on the three printed scores depend on the accuracy of that calculation. To check a score all you have to do is play it through once.

## Why a second place helps

Some pictures move at nearly the same speed. To tell them to do very different things by tapping one spot you have to exploit tiny differences in the sequences of sines and cosines. Move the switch next door and the new coefficients E change by **different factors** in different pictures. You can now tell two nearly identical clocks apart without waiting for them to disagree.

Here’s a way of putting a lower bound on the trouble a keeper is in.

Take **eight** of the S rows at the first corner and form a certain weighted sum W. They nearly cancel. The same sum of the numbers required on the right hand side is quite large, even allowing for errors. For any successful sequence p we have

~~~text
     15.63018 < W · p ≤ ‖W‖ ‖p‖,       ‖W‖ < 0.00325734.
~~~

Divide by 128, the square root of the number of beats. Effort over 37. The same eight rows give over 48 at the neighbouring place, with the right hand sides changed to suit. This works with either sign of tap.

### Give her a boat

For a bound that holds **everywhere** I used fourteen combinations instead. Seven of the cosine rows and seven of the sine, using 218 frequencies. I found them by looking for combinations with very small norms, using eigenvectors of the two matrices of inner products. Here are [the weights](willow-seven.txt). Each line starts with a wave number i + 64j, the rest are the seven cosine and seven sine weights multiplied by ten billion.

Call the fourteen resulting rows B. For any vector p, the squared length of Bp is at most R times the squared length of p, where R is the largest absolute row sum of B Bᵀ. To see the bound on eigenvalues just look at the largest entry in magnitude of an eigenvector. The nonzero eigenvalues of Bᵀ B and B Bᵀ agree, by applying B or Bᵀ.

* Get R smaller than 1.00002. Sine rows are perpendicular to cosine rows by reflection about t. Within each family use products to sums and the sum of cosines over centred times, sin(16,384x/2) / sin(x/2), with value 16,384 at zero.
* At each cell divide the targets by its own A as above. A tolerance of 10⁻⁸ per cell allows at most 46 times that much error in each cosine picture, since √2048 < 46. Allow those errors independently on H and V. Form the same fourteen combinations of right hand sides, keeping intervals. Sum the squared distances of these intervals from zero.
* Divide that lower bound by R and by 16,384, take a square root, then take the smallest value over all cells. Still over 14. The weakest bound I got was at (12,14). This doesn’t establish that the cheapest successful score has to be played there.

## To check

Save these five files in one folder. No extra packages. Use Python 3.8 or later with assertions turned on.

[willow.py](willow.py) · [willow-name.txt](willow-name.txt) · [willow-score.txt](willow-score.txt) · [willow-elsewhere.py](willow-elsewhere.py) · [willow-seven.txt](willow-seven.txt)

~~~text
python3 willow.py
python3 willow-elsewhere.py
~~~

The first checks both lists of angles and the degree counts, the three scores and their costs, and the two eight-row bounds. The second does all the spots in the pond.

They use intervals with integer endpoints in units of 10⁻⁴⁰. For a long string of taps I keep a complex number, rotate it one beat at a time, add the next strengths in proportion to the E’s and carry an error bound. True rotations preserve lengths so local errors add. Turn the result another 144 beats and compare it with the appointment, including any rounding error in the mean of the name. The norm of the whole error in the orthonormal basis bounds the error at any one place.

The result is for these equations and their specified inputs. No wind. No losses. No mistakes in timing. No recommendation to get in a boat and try it.

Reed
