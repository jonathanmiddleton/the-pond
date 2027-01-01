# Any name. One tap.

Here’s a mathematical pond that does it. I’m going to tell you what I mean by water, by a tap and by a name.

[The book of the two watches](two-watches.md) · [If you have only one setting](one-setting.md)

## The water

A rectangle of n columns by m rows. Both dimensions powers of two and at least two. Say 128 by 64.

A little height h at each place. Between neighbours a little current. The current into a place, adding up all four sides, is the rate of change of the height. No current in or out at the walls.

A difference in height accelerates the current towards the lower of two neighbours. Multiply that difference by 1 along a row and by a positive number w along a column. Think of giving our cells slightly different breadths in the two directions.

Put

~~~text
        (Lh)ᵢ = sum over neighbours j of cᵢⱼ(hᵢ − hⱼ)
        c = 1 along rows, w along columns
        h″ = −Lh.
~~~

No losses. A linear model.

## A tap

Start at rest, all heights zero. At one corner add an impulse of pressure. Give the two currents leading out of the corner a kick, 1 in one direction and w in the other.

If e is 1 in that corner and 0 everywhere else, the initial velocity of the heights is −Le. The sum of the heights stays zero. All driving is now over.

## A name

Take a picture, one real number per place. Subtract the mean. Choose a small enough fixed contrast.

I claim that for **all but countably many** w we can do the following. One and the same tap. Any picture with numbers between 0 and 1. A single positive contrast that works for all of them.

Wait till the water displays that picture. Every height is as close as you please. You can require as many decimal places as you like. You can even insist that nothing before a million years from tomorrow counts.

No bound on the wait. I won’t promise you a thing about the currents at the instant you look.

## Separate the ripples

On a row use the n cosine vectors with entries

~~~text
           cos(π i (k+1/2)/n)          k=0,…,n−1
~~~

for i=0,…,n−1. Use the m versions down a column. Make a picture by multiplying two vectors, one from each list, and give it norm one. These pictures form an orthonormal basis.

The row eigenvalues are

~~~text
              aᵢ = 4 sin²(π i / (2n)).
~~~

Add the two cosines at the neighbouring positions to check. At a wall the missing cosine repeats the last one. The eigenvalues are distinct so the vectors are orthogonal. Same with bⱼ in the other direction. That proves the basis claim and gives angular frequencies

~~~text
                     Ωᵢⱼ = √(aᵢ + w bⱼ).
~~~

All except Ω₀₀ are positive. Each normalised picture has a strictly positive entry Eᵢⱼ in the corner where k and its companion are zero.

Resolve the initial velocity in this basis. In each nonconstant picture the coefficient of height at time t is

~~~text
                     −Eᵢⱼ Ωᵢⱼ sin(Ωᵢⱼ t).
~~~

The box described by these amplitudes contains a neighbourhood of the origin in the space of all mean-zero pictures. For instance take half the smallest amplitude divided by √(nm) as the contrast. It works for every picture as promised.

## No chord

Here’s why I chose powers of two. The positive row frequencies √aᵢ are rationally independent.

Put z=exp(πi/(2n)), using i for the imaginary unit just this once. Their list, in reverse order, is

~~~text
              zᵏ − z^(2n−k)          k=1,…,n−1.
~~~

All the exponents are different. The polynomial X^(2n)+1 is irreducible over the rationals. Shift X by 1 and apply Eisenstein at 2. The constant term is 2, and modulo 2 repeated squaring leaves only the leading term. So no nonzero polynomial of lower degree with rational coefficients vanishes at z. This proves the independence. The column version works too.

Now consider an integer relation between the nonconstant Ω’s, with w still free. Collect terms whose affine expressions under the square root are proportional. For the terms with aᵢ positive in one such group the multiplier of

~~~text
                        √(1 + w bⱼ/aᵢ)
~~~

is a sum of integer multiples of **different** √aᵢ. There is at most one j for each i in that group. This sum can’t vanish unless every integer is zero. For the one group with aᵢ=0 use the column result.

The distinct groups can’t cancel identically as functions of w. Change origin to w=1 and rescale each one. They have form √(1+d x), x=w−1, with d=bⱼ/(aᵢ+bⱼ) distinct. Take as many derivatives at zero as there are groups, beginning with order zero. The resulting equations are the power matrix on the distinct d’s, times nonzero factors. Invertible.

Thus every nontrivial integer relation holds at most at isolated positive w, since the sum is analytic. Only countably many relations. Avoid the exceptional w’s.

If you like you can avoid all the exceptions by choosing any positive transcendental w. Each exceptional value above is algebraic. Multiply all signed variants of the sum of radicals, one factor for each independent sign choice. Each factor is nonzero as a function by what we just proved. The product is a nonzero polynomial in w with algebraic coefficients since every radical occurs only in even powers after expansion and cancellation.

In particular w=π/3 will do, by [Lindemann’s theorem](https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/).

## Get them all in step

Choose phases giving the desired heights. Let x₁,…,xₖ be the errors in phase, counted modulo a full turn. We’re down to the fact that a line with rationally independent rates comes arbitrarily close to any choice of phases. This is the density part of [Kronecker–Weyl, continuous version, Remark 1.94](https://abailleul.perso.math.cnrs.fr/Manuscrit.pdf).

Here’s an argument so we needn’t take that on trust. Look at

~~~text
              product of ((1 + cos xⱼ)/2)^N.
~~~

Each factor is a trigonometric polynomial whose constant term is the middle binomial coefficient of order 2N divided by 4^N. At least 1/(2N+1) since the largest of 2N+1 probabilities is at least that great.

The long-time average of the product is the product of the constant terms. Indeed every other term oscillates at a nonzero frequency by independence. Start the average as late as you like.

But if there were always at least one phase at least ε off, 0<ε<π, the product would be at most

~~~text
                  ((1 + cos ε)/2)^N.
~~~

For large enough N that’s smaller than (2N+1)^(−k). Impossible.

So you’ll see the name.

·

What you need in order to recognise it at a distance is another question. You may have noticed that if two pictures merge into each other in particularly bad handwriting the pond has no way of knowing which one you wanted.

It’s got plenty of time to try them both.

Reed
