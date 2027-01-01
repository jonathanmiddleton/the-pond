# How fast should I draw?

Give the pencil a little leeway. It need only be on the panel within distance ε of the glass. Use ordinary distance in space, as the crow flies. The button goes through at one inch a second and doesn’t stop. We’re timing **the pencil moving across the paper**. It rides with the panel. Take a fixed little stretch of the journey containing the [jump](a-little-silver-line.md#give-the-clerk-a-pencil) in its interior. The lead is a mathematical point.

I get a surprise. At the very instant the line appears I want to have gone a little **more than halfway** along it.

## The answer

Write the two ends of the line as I and O in material coordinates (s,u) on the panel. I arrive at I and set out from O. Denote their separation by d. Keep P and Q from the calculation of the tie. Put

~~~text
             fᵢ = S / (B − sᵢ/Q²)          fₒ = S / (B − sₒ/Q²)
              a = (sₒ − sᵢ) fᵢ / Q          b = (sₒ − sᵢ) fₒ / Q
              l = 1/√a                     r = 1/√b
              D = l + r.
~~~

Here sᵢ and sₒ are the two s coordinates in the table. The use of a,b,l,r in this calculation is local. In particular r here isn’t the radius of the moon.

Let M(ε) be the smallest required speed limit on the pencil, or the infimum if necessary. A speed limit of M means the positions in the paper are M-Lipschitz in time. Use inches and seconds throughout. I claim

~~~text
          lim ε M(ε) = d / (4 D²) = .00035998465…
                   ε ↓ 0
~~~

and for **any** asymptotically optimal drawings the position of the point at the tie converges. Measured along the line from I to O as a fraction of its length, it tends to

~~~text
                           l/D = .522554958…
~~~

In particular the closer you insist I come to the glass, the faster I have to go, without bound. I could let you pull the glass through as slowly as you liked at a uniform speed. That would make me go slower too. It would do nothing to the ratio of our speeds.

## First, the crease

Use the letters in [the note on the jump](a-little-silver-line.md#give-the-clerk-a-pencil). Use R for the radius of the big disc.

We’ll need the limiting rates of change of p with h, one from each side. On the way out it’s particularly easy. We can try the whole ball. Its winning point lies inside the required strip. The equation is

~~~text
                  A + Bp − hS = 1/q.
~~~

Differentiate and the rate is fₒ since sₒ=P/Q.

On the way in we’re interested in a point with Z=hC+U. On this slice write F(p,Z) for the largest V + xp/q. For p=P and Z in the interior of the whole exposed segment, F(P,Z)=1/Q. Differentiating with respect to p at the tie we get xᵢ/Q³=sᵢ/Q². Sandwich the difference by using the winning point for each of the two p’s in the other calculation. Both x’s tend to xᵢ. Thus the incoming rate is fᵢ.

I’ll check the regularity needed below. Put W=qV+px. In the Z,W drawing the solid projects to the hull of a unit disc and an ellipse with centre (HC,−qHS) and semiaxes R,qR. The upper common tangent W=kZ+c satisfies

~~~text
        c=√(1+k²) = −qHS − kHC + R√(q²+k²).
~~~

At k=0, p=P the right minus the left has k derivative −HC. Thus there’s a smooth k(p) nearby. The point of tangency on the circle has Z=−k/c, the one on the ellipse Z=HC−Rk/√(q²+k²). Each comes from a unique point of the glass smooth in p. For the whole intervening range F=(kZ+c)/q. A winner there lifts uniquely onto the line joining those two points, by interpolation in Z.

So on the incoming side the contact and the fold both extend smoothly up to the tie, using A+Bp−hS=F(p,hC+U). The p derivative of the difference at the tie is B−sᵢ/Q²>0. This also holds on the outgoing side with sₒ. We can use a fixed small closed time interval on which each has bounded rate up to its end.

## The price of leaving early

Take time t=h−d₀. For any marked position (s,u) on the panel, the distance **past the supporting plane at the tie**, counted positive to the outside along its fixed unit normal (P, QC, −QS), is

~~~text
               E = Pqs + Q(A+(B−s)p−hS) − 1.
~~~

E=0 throughout the panel at the tie. On taking the derivative from either side,

~~~text
              E′ = (QB − s/Q) f − QS.
~~~

On entry this vanishes at sᵢ. On exit, at sₒ. Measure out the straight line of contact in the paper as I + X(O−I) with 0≤X≤1. For marks there,

~~~text
         before      E = a (−t) X      + O(t²)
         after       E = b t (1−X)     + O(t²).
~~~

Here and below the big O denotes a bound by a constant times the indicated quantity. The capital letter O for the departure point is separate.

E always gives a lower bound on the distance. Here it’s an excellent approximation. Inside the solid, tangent at each point of that line, is a ball of radius at least .84. In fact at fraction λ along the whole generator from the ball to the disc there’s the convex combination of the unit ball and the fixed point on the disc. That’s a ball of radius 1−λ, and λ≤(U+d₀C)/(HC)<.16.

So long as a mark differs by O(δ) from the chosen point on the line and t=O(δ), its distance to the glass is at most max(E,0)+O(δ²). Use the corresponding inside ball and Pythagoras, with a displacement O(δ) from the point of tangency. Also the displayed first-order estimates for E hold with error O(δ²) for such a shifted mark.

## Two looks

Look at times −mε and nε, with m,n fixed positive numbers. Along any sequence as ε goes down to zero, choose admissible drawings within 1 of the infimum of the required speeds and take a convergent subsequence of both positions on the paper. They both have to go to the line of contact since their distances to the glass are going to zero. Call the limiting fractions X and Y.

By the lower bound E≤ε, dividing by ε and taking limits,

~~~text
              X ≤ 1/(am)            Y ≥ 1 − 1/(bn).
~~~

They have to travel at least d(Y−X) in limiting distance. Thus

~~~text
              lim inf ε M(ε) ≥ d [1 − l²/m − r²/n] / (m+n).
~~~

Use m=2Dl and n=2Dr. The numerator in brackets is a half. This gives precisely the claimed bound.

If a series of drawings approaches that bound all these inequalities have to be tight. From the first look to the second the pencil has to use its entire allowance in the direction of the chord. In particular at time zero its limiting position must be the linear interpolation there. That puts it at X=l/D.

## One stroke

Put δ=(1−√ε)ε, in our chosen units. Follow the true incoming contact up to −4Dlδ. Join this point on the paper by a straight line at constant speed to the true outgoing contact at 4Drδ. Follow that one from there.

During the stroke the position differs by O(δ) from the point at fraction

~~~text
                        X = l/D + t/(4 D²δ).
~~~

Thus the error in space is bounded by

~~~text
            a (−t) X + O(δ²)       or       b t (1−X) + O(δ²)
~~~

according to the side. Both quadratics have maximum δ on their respective half. That leaves enough room to absorb the errors for all sufficiently small ε. Outside the stroke the error is zero.

The drawing speed on the stroke is (d+O(δ))/(4 D²δ). Elsewhere the speed stays bounded. This proves both assertions.

·

Look back at those two times in the proof. On the scale of the stroke they’re just the places I come closest to spending my allowance.

### A word about the limit

If you try this at a particular ε, do check the stroke. For ε=.0001 inch this last prescription **overspent** my allowance. In a numerical check at 1,201 points along the stroke I got a greatest gap of about .000113. For ε=.0000001 the greatest sampled gap was about .99982 of the allowance. The proof is for sufficiently small ε.

To check a pencil point (x,y,z) in the frame of the ball, minimise over 0≤λ≤1

~~~text
    max(0, √(x² + max(0,√(y²+(z−λH)²)−λR)²) − (1−λ)).
~~~

At fixed λ the convex combinations are just a disc of radius λR thickened all round by a ball of radius 1−λ.

Reed
