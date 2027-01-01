# A book with one appointment

In [Five appointments](../letters/five-appointments.md) you let me pick the times for five letters. We can take away almost all that choice.

Let me choose **one number**. The time between beats. Start from the very tap that set the pond moving. Read at the first beat. Read at **every** beat.

I can make the pond write anything you like.

## What it costs

Use the [pond with a single tap](water.md), square this time, with w=π/3. Each side has N cells, N a power of two. Keep a fixed little patch in one corner by the tap for a display. A four by four square will do. Read every cell in it. A place lights up if the water there is above its original level.

I’ll fix the pond **before** you tell me anything but how many beats there are in the book. Say T beats. If I’ve made it big enough, you can even wait till after the tap to choose the book.

Every possible pattern of lights and darks on the patch, independently at every beat, is available. Just pick the right interval τ and take the readings at

~~~text
                       τ, 2τ, …, Tτ.
~~~

We may have to wait an outrageous time for the very first beat. I’m assuming I can set the watch perfectly. Everything I say here is about the lossless mathematical pond.

How bright can I promise to make it? Call the least distance from level water, anywhere on the patch, at any of the readings, the margin.

* I can offer a margin of **c/√T** on every book. I can do it with the number of cells in the whole pond at most a constant times T log(2T).
* Whatever the size of the pond, there’s a book for which the margin is at most **C/√T**.
* At that first promise of brightness, the range of settings needed on the watch grows at least exponentially, up to a power of T.

The constants can depend on the fixed patch and the coupling w.

## How to wind the watch

Call the number of places on the patch d. Write fᵣ for a vector of d numbers, one for each place. Take the coefficient of sin(Ωᵣ t) in the [solution](water.md#separate-the-ripples) and multiply by N². There’s one vector for each of the N² ripples. Put zero for the constant one.

For an interval τ the view on beat k is

~~~text
             N⁻² ∑ fᵣ sin(k θᵣ),       θᵣ = Ωᵣ τ.
~~~

By [independence and the argument about phases](water.md#no-chord), we can give every θᵣ we need **any value** we want up to arbitrarily small error by setting a single τ. Keep T fixed for now, so taking up to T multiples won’t be a problem.

Here are two facts about the spatial vectors. I’ll check them at the end.

1. Each element is bounded in magnitude by a constant B independent of N.
2. For all sufficiently large N the matrix

~~~text
                       G = N⁻² ∑ fᵣ fᵣᵀ
~~~

has an inverse of bounded norm, again independent of N.

## Deal a different watch to each ripple

Write the book as vectors xₖ of d entries, each +1 or −1. For each ripple I’ll ask for a little piece of the book. A list of T numbers

~~~text
                bᵣₖ = (a/√T) fᵣᵀ G⁻¹ xₖ.
~~~

Here a is a small positive constant. Because of those two bounds, I can make the Euclidean length of **each list** at most 1/√2 with a fixed choice of a, however long the book.

I can choose a phase θᵣ at random with

~~~text
                     E sin(k θᵣ) = bᵣₖ
~~~

for the **whole list at once**.

Use angles πj/(T+1), j=1,…,T. The T vectors of sines of the first T multiples are mutually orthogonal, of squared length (T+1)/2. This follows by summing cosines of the differences and sums of the angles, or from the sine basis on a string with fixed ends.

Expand the list in these vectors. The sum of squares of the coefficients is at most 1/(T+1). So the sum of the absolute values is at most √(T/(T+1)).

Use the absolute values as probabilities. For a negative coefficient use the negative angle. Use angle zero with whatever probability is left over.

## One deal will do

Make the random choices independently for the different ripples. The expected view on beat k is

~~~text
           N⁻² ∑ fᵣ bᵣₖ = (a/√T) xₖ.
~~~

Each place in each view is an average of N² independent numbers between −B and B. The chance of missing its mean by a/(2√T) or more is at most

~~~text
                     2 exp(−N² a² / (8 B² T)).
~~~

Here’s the short proof. For a single centred summand Y take log E exp(tY). At zero the value and slope vanish. The second derivative is a variance for new probabilities proportional to exp(tY). It’s at most B², since the range has length at most 2B. So the log is at most B² t²/2. Multiply expectations for the sum, bound the probability of the upper tail by dividing by the exponential at the cutoff, and use t=a/(2B²√T). Do the same for the lower.

Take N² at least a sufficiently large constant times T log(2T). The sum of the failure probabilities over all dT places and beats is less than one. Round N up to a power of two if needed.

There’s a deal that works. No independence between **beats** was needed. The margin is then at least a/(2√T). Use one real watch interval τ to approximate those phases, leaving at least a/(4√T).

## Why some page must get dim

Take just one place. Its absolute sine coefficients sum to at most the largest frequency, which is at most M=2√(1+w). Indeed before the factor Ωᵣ each coefficient is the product of two entries of the orthonormal matrix of pictures. Use Cauchy–Schwarz on the two rows for the place and the tap.

Give me two strips of signs, both starting as just a single plus. Call their polynomials P and Q in increasing powers of z, the first entry multiplying 1. To double a length L put

~~~text
              P, Q    ←    P + zᴸ Q, P − zᴸ Q.
~~~

On the unit circle the sum of the two squared magnitudes doubles. So at length L, either strip gives a polynomial of magnitude at most √(2L) everywhere on the circle. These are the [Rudin–Shapiro polynomials](https://people.tamu.edu/~terdelyi/papers-online/NPF.pdf#page=2).

Use the longest power of two L≤T. Prescribe P’s signs for the first L readings at our one place. Multiply those heights by the signs and add. A margin m would give at least Lm.

Yet for any one ripple the corresponding signed sum of sines has absolute value at most √(2L). Take the imaginary part of zP(z), z=exp(iθᵣ). So

~~~text
                   Lm ≤ M √(2L),       m ≤ 2M/√T.
~~~

## How much room on the dial?

The rate of change of a height with τ at beat k is at most kM². So two intervals giving different books with margin c/√T differ by at least

~~~text
                       2c / (M² T^(3/2)).
~~~

There are 2^(dT) books. You’d have to get that many settings on the dial.

## The two spatial facts

At a fixed place (s,t), for i,j both positive, the vector entries are values at x=i/N, y=j/N of

~~~text
     −4 Ω(x,y) cos(πx/2) cos(πy/2)
                cos(πx(s+1/2)) cos(πy(t+1/2)),

      Ω(x,y) = 2 √(sin²(πx/2) + w sin²(πy/2)).
~~~

They’re bounded. On either axis the normalisation of the constant row or column only reduces this bound. And those O(N) terms make no difference to the limit of G.

By Riemann sums G tends to the matrix of integrals of the pairwise products of these functions on the unit square. It’s positive definite. Remove the common factor, nonzero on the interior. What’s left are different products of half-integer cosines, orthogonal on the square. So no nontrivial combination could integrate to zero when squared. This proves the second fact as well.

·

The book is in the length of the wait.

Reed
