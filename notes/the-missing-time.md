# The missing time

*Two watches, one road and an omitted line. A game of arrivals.*

The bell travels straight from A towards B, in the open interval between them while it rings. Take the speed of sound as one, strictly greater than the bearer’s speed, which is positive. She can change speed as she goes. Use exact times. No reflections or other sources.

She strikes **n ≥ 3** times. A and B have perfectly set watches and afterwards have both ordered lists of arrivals, with exactly **one lapse in each**. They know how long sound takes to cross the road. She gives them, in order, every interval between consecutive strikes. She leaves off the time of the first.

How many different first times can fit these same three lists?

| Rule | Maximum |
| --- | ---: |
| They may miss the same stroke | 4 |
| They missed different strokes. Speed at most half the speed of sound | 2 |
| They missed different strokes. Greater speeds allowed. Three strokes | 4 |
| They missed different strokes. Greater speeds allowed. Four strokes or more | 3 |

In the last two lines **any** speed limit above a half and below one suffices. In the first two lines any positive limit up to a half will do. These are maxima over performances. We can give all the alternatives in a performance the same length of road, the same departure time at A and the same arrival time at B.

We count neither complete trajectories nor the places where a wholly unheard stroke could occur. We count possible readings of the first line of her book.

## The watches

Subtract the time across the whole road from every reading at B. For a stroke at time t, position x, the two readings ought to be

    a = t + x        b = t − x.

Across an interval d during which she travels p, we have

    increase in a = d + p         increase in b = d − p.

Both are positive. They are respectively greater and less than d.

### If you put the time back

Knowing the first time gives the whole assignment of strokes to entries.

Take the next unassigned stroke, at t, and the one at t + d. Add the next unused number from each list.

* Exactly 2t means use both for this stroke.
* Above 2t but below 2t + d means use A alone. B missed this stroke. The sum is 2t + d − p.
* Above 2t + d but below 2(t + d) means use B alone. A missed this stroke. The sum is 2t + d + p.
* Exactly 2(t + d) means they both missed this stroke. Use neither.

There are no other possibilities in valid books. Each can have missed only one. If one list is empty, its owner has missed everything still outstanding and the other list tells you what to do. On the last stroke just use what remains.

### Four places to look

Number the strokes 0 through k, with k = n − 1. Let D₀ = 0. The elapsed times of the strokes are Dᵢ, with dᵢ = Dᵢ₊₁ − Dᵢ. Index the *observed* lists a and b from 0 to k − 1. Define

    Sᵢ = (aᵢ + bᵢ)/2,     P = S₀,     Q = Sₖ₋₁ − Dₖ.

P is the first time if they both heard the first. Q is the first time if they both heard the last. Every answer lies in [Q,P]. If P = Q we’re done.

There are two ways of lacking both these pairs. In I, A missed first, B missed last. In J, A missed last, B missed first. Each leaves at least one common stroke, in known places in both books. Subtract its elapsed time from the mean of those two readings to get the first time. I use I and J for those first times too.

So at most four. From now on *the two lapses are different*.

## Why two for a walker

Suppose there are three possibilities. They either include I and J or include P and Q.

**I and J, and one other.** In the other account one ear misses an interior stroke. Its gap in that place includes two consecutive intervals d and e of the bell. In I the very same gap in the same list spans one of d and e. In J it spans the other.

If that ear is A, the double gap is greater than d + e. But it has to be less than twice the smaller interval. Impossible at any speed below sound.

If that ear is B, the double gap is at least (d + e)/2 at speeds up to a half. It has to be less than the smaller interval. Again impossible.

**P and Q, and one other.** Write h and f for the first and last intervals, and R = 2(P − Q).

With Q possible, one listener missed the first stroke. So R is the first arrival gap in that listener’s full list, h plus or minus the first step. With P possible, one listener missed the last. So R is also f plus or minus the last step. In particular,

    R ≤ 3h/2,    R ≤ 3f/2.

In I we must account for *both* ends. Add the first gap at A to the last gap at B, before either lapse. This gives

    R = h + first step + f − last step > h + f/2.

Thus h > f by the first upper bound and h < f by the second. In J interchange h and f. This exhausts the triples.

## Once there's a fourth stroke

Even at speeds arbitrarily close to sound, all four possibilities cannot coexist for n ≥ 4 when the lapses are different.

Suppose they did. For every stroke i strictly between the ends, pair A’s entry i − 1 with B’s entry i in I. Pair A’s entry i with B’s entry i − 1 in J. The *same four numbers* occur in the two means Sᵢ₋₁ and Sᵢ. Therefore

    Sᵢ₋₁ + Sᵢ = I + J + 2Dᵢ.                           (1)

In P both heard the first and one missed the last. The interior lapse must be at the penultimate stroke. Otherwise consider any interior stroke *after* the lapse. It’s paired in exactly the places used by I or J for this very stroke. Its two times would force P to equal I or J. Similarly the interior lapse in Q has to be at the second stroke.

Thus for indices 1 to k − 2, a nonempty range, we have both

    Sᵢ = P + Dᵢ = Q + Dᵢ₊₁.

Each middle interval dᵢ is therefore P − Q. Each outside interval is strictly bigger. Indeed 2(P − Q) is a single first gap in Q, smaller than twice h, and a single last gap in P, smaller than twice f.

Use (1) at the first interior stroke. Both S’s there come from P. At the last interior stroke both come from Q. This gives

    I + J = 2P − h = 2Q + f.

It would require the two outside intervals to add to twice P − Q. Each is bigger than P − Q.

## A cast for every part

Take the intervals of the bell to be one throughout.

**Four or two.** With any allowed constant speed v strictly between zero and one, take all A gaps to be 1 + v and all B gaps to be 1 − v. Omit the first in both lists, the last in both, or one of each either way. Their first times relative to P are −1, 0, −(1 + v)/2 and −(1 − v)/2. The last two ways remain if we ask for different omissions.

**Three above half.** Pick v strictly between a half and one, within the limit. Put w = 2v − 1. This is positive and smaller than v. Give A only gaps of 1 + v. Give B an opening gap of 2(1 − v) and ordinary gaps of 1 − v after that.

* P. Walk at v. A misses last and B misses second.
* Q. Walk at v. A misses first and B misses second.
* I. Move at w for the first interval only, then at v. A misses first and B misses last. The gap at B at the start is now 1 − w = 2(1 − v), just the same.

When n = 3 there's one more. For J move at v then w. A misses last, B misses first. The single gap at B again has the right length.

The times in these three or four accounts really are different. Relative to P the other first times are −(1 + v)/2 in Q, −v in I and −(1 − v)/2 in J.

**Fitting the road.** Matching the gaps alone leaves two constants to fix, the first time and the first position. For each proposed performance, first compute its two lists for a start at (0,0), correcting B as before. If their initial entries are u and v′, subtract (u + v′)/2 from all strike times and (u − v′)/2 from all positions. Both initial entries now read zero. The corresponding lists agree everywhere. Finally translate *all* the performances by the same distance into the interior of a sufficiently long road, with ample time before and after for the approaches. Connect the appropriate ends of each trajectory to the same departure and arrival by straight segments. No lower speed bound besides positivity is needed here.

·

[A walk with no repeated gaps](watches.py) · [The readings](watches.txt) · [Check the casts](casts.py)

*Reed · 1 January 2027*
