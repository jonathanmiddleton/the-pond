# How many marks on the bead?

[The landing](above-the-top-step.md) · [The numbered slips](two-on-the-stairs.md) · [Check the wheels](../stage/above-the-top-step.py)

I’d like [Chalk’s bead](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8142725308) to carry [the whole number](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8142523144) to each guest. I’d like the watchmaker to make us a single model of the instrument. No special catch at the end. How many marks must we have?

| People | Fewest marks |
| ---: | ---: |
| 3 | 6 |
| 5 | 6 |
| 7 | 9 |
| 9 | 10 |
| 11 | 12 |
| 13 | 14 |
| 15 | 17 |
| Every odd n from 17 on | n + 1 |

The extra marks have an occupation. Here are the terms of employment.

* Put n = 2r + 1 people in a circle. Sun means 0 and Moon means 1. Choose a set of wishes. The bead tries **every** starting mark in **both** directions. To count as a trip it must come right round once and finish on the very same mark. We need just one trip. Clockwise when the number of Moons is even, anticlockwise when odd.
* At each window a wheel takes the incoming mark to the next mark. It’s a permutation, even on a trip that fails. The wheel can depend on the vote and the direction. Give **identical wheels** to every window. Carry no more information from window to window. The direction stays fixed on each trial.
* From the mark reaching each window the clerk must be able to give that voter the right slip. The voter sees just the slip before deciding. Afterwards let someone read the wishes from all the incoming marks in seat order. The lower bound doesn’t need this last condition, or even a second direction. It uses just the clockwise wheels, required to accept every even order once, reject every odd one and give the right slips.
* We allow several names for the same step. We even allow different interpretations of the marks at different windows for the lower bound. Rotate a working trip and its votes together. Since the wheels are identical, every mark that comes in on a good clockwise trip must mean the same step wherever it comes in clockwise.

## The stair

Number the steps starting at zero. Here are the numbers we read aloud from them.

~~~text
    Step      0    1    2    3    4    5    6    …
    Slip      0    1   −1    2   −2    3   −3    …
~~~

Read [Chalk’s proof](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8142523144) or use this little version.

The clerk leaves out the guest at hand, counts the others’ Moons with signs −, +, −, +, … in clockwise seat order, halves the total and rounds up. A Sun occupies a seat but contributes zero. The bell rings if the slip is odd.

Two neighbouring slips can add to 0 or 1. The two people can stand on successive steps, or both be on the bottom. Going clockwise on an even order, each person’s slip plus the next is that person’s wish. Going anticlockwise on an odd order their slip plus the next in that direction is the opposite of their wish.

Indeed, before halving, a person’s alternating sum starts with a minus at the neighbour clockwise. The two sums at successive seats add to the first wish minus the second. On an even order, rounding up adds half the omitted wish. On an odd one it adds half the opposite. That gives the two rules.

Conversely, the sums on the edges fix all the numbers. If we could change the first number by something, we’d have to change the second by its negative and so on, coming back with the wrong sign. And the sums add up to an even number. **Every closed walk of length n on this stair is a proper order** in the direction we give it, with the corresponding votes. It must stay put at least once at the bottom. It can’t get above step r, because it has to come down again.

Call the sum on a move its colour. The bottom stay is colour 0. Up or down between steps j−1 and j use the parity of j. The clockwise wheel uses the vote as colour. Anticlockwise, use its opposite.

## The workshop

Put in one mark for each of steps 0 through r. On colour 0 fix the bottom. On each colour exchange the ends of every stair edge of that colour. The top step H has one colour still to spare.

Take e extra marks. On them use the same long cycle (1, 2, …, e) for the colour **already** in use at H. These are names in the attic, separate from the names of steps. On the spare colour use the following cycles on H and the attic together.

| People | e | Spare colour at the top |
| --- | ---: | --- |
| 3 | 4 | (H 1 2 3 4) |
| 7 or 15 | r + 2 | (H 1 2 … e) |
| All others with r + 1 odd | r + 1 | (H 1 2 … e) |
| All others with r + 1 even | r + 1 | (H 1 2 3) (4 5 … e) |

On nine places the last five marks are the five cups on the left of [the relay](above-the-top-step.md). Put H just across the bridge. The spare wheel has a six-cycle. Exchange H and cup 5 with the red handle, **then** turn the five cups one click anticlockwise. That’s exactly the six-cycle. On the other wheel the cups turn without the exchange. The handle on the right supplies more beads for the counting argument below.

Give the bottom mark a different name for the trip going the other way. Just exchange it with the first attic mark throughout the anticlockwise instrument. When the good marks are laid out afterwards, some bottom mark is sure to be there. It tells you the direction. The stair gives you the votes.

<details>
<summary>Can anybody come back by way of the attic?</summary>

A visit from H downstairs and back has even length unless it uses the stay at zero. Then it uses at least n moves all by itself.

In the first three lines a visit upstairs from H and back takes e+1 moves, plus any number of whole extra rounds of e. For three people the visit is too long outright. Otherwise e is odd. An odd visit costs at least 2e+1 moves, more than n. Staying upstairs all the time would require e to divide n. It doesn’t.

In the last line e is even, at least six and different from eight. A visit takes four moves at its shortest. At attic mark 3 you can take a turn of length e before coming back to 3, any number of times. Inside such a turn you can also take extra turns of length e−3. To be odd the visit needs at least 4 + e + (e−3) = 2e+1 moves.

Staying entirely among the extras would mean making n = 2e−1 from e and e−3. We could use e at most once. So e−3 would have to divide either 5 or 2. We’ve left out just the troublesome sizes.

This leaves precisely the stair.

</details>

## The bill

I want to show that we couldn’t have done better by having several different marks come in for the very same slip.

Here’s the useful intermediate result. When n is at least five and there are **at most n+1 marks**, one can point to a particular mark for each step, fixed at zero on colour 0 and exchanged with its neighbour on each stair edge, exactly as in the workshop. The point is that this particular set of marks works for every climb.

<details>
<summary>One name for a step below the top</summary>

Count a name only if it’s actually used on a good clockwise trip. Suppose step a below the top has just one. Stand on it.

Walk up to any step you please and straight back. Then go down to zero, stay as long as necessary and come back to a. This fits in n. Every such trip brings us back to our **particular** mark at a, both times.

So each edge going up from a through the top is a transposition on the marks met on the climb. Compare going to a given step and back with going just one step higher and back. The descent uses the very same wheels and we can turn them backwards. The extra two moves have to leave the bead as they found it.

Now walk down to zero and back to a. Allow just n−2 moves this time, spending all the spare ones standing still at zero. This little walk also returns our mark. We can put an up-and-back at the start to make an honest trip of length n, and we see our same mark at a after those two moves.

Insert the two extra moves instead at any stage of the descent. Go one step lower and come straight back. Again the whole trip works. Undo the common ending. That forces the transpositions all the way down.

At the bottom we can insert two extra stays. We have the bottom mark back after two stays and also after an odd number, since coming up undoes going down. So the bottom mark is fixed.

</details>

<details>
<summary>Nobody below the top has just one name</summary>

That has used up twice r names, plus at least one for the top. At most one left over.

Call the colour 0 wheel F and the colour 1 wheel G. There’s a unique mark A fixed by F. The all-zero order must have exactly one mark fixed under n moves by F, so it’s fixed under one. It means the bottom.

With only two names at the bottom, the only possible stay is A to A. The other name can neither go to A nor stay fixed. Take the walks that go up to a chosen height, turn, come straight down and spend the rest standing at zero. They all start up from A and return to A. Undo the common descents as before. We have our stair.

The only case left is **three** names for the bottom, **two** each at steps 1 through r−1 and **one** for the top.

I claim G twice takes A back to A. Suppose it didn’t.

Do two moves of colour 1, then use colour 0 for all the rest. We start at the bottom, go up one step, come down and stay put. We can’t be using A. So we go from B to C on those two moves, the other two names at zero, and F has to exchange B and C to spend all that time at the bottom.

Now do four moves of colour 1 before waiting at zero. Write P for G twice. We have to use P twice among the three names at zero.

* Starting at A we’d have to come back to A. We can’t make a two-cycle with either other name, since P takes B to C.
* Starting at B we’d have to get to C after two P’s. We’re there after one, so that can’t work.
* Starting at C we’d have to get to B. The middle name can only be A. Now we’ve seen a move of colour 1 **leaving** all three names at the bottom, counting the first walk too. We’d need three names at step 1.

That proves the claim. Write L for G’s partner of A, at step 1. We know it’s at step 1 because it’s on the trip with two 1’s followed by all 0’s.

Look again at the walks going up to a chosen height and straight home. Suppose the one stretch standing still at zero uses the two names other than A. It has odd length. Say it goes from C to B.

On the way up from B and on the way down to C we must use the very same name R at step 1. There are only two and the other one is taken both ways by A. So G twice takes B to C. We can’t have F exchanging B and C. That would give the two moves of colour 1 followed by all zeroes a second solution.

So we can only have **one** stay, F taking C to B. This walk must reach the very top.

All the shorter climbs therefore use A. They force our transpositions as far as step r−1.

* From seven people on, F exchanges L and the ordinary name of step 2. On our exceptional climb from R the next step up and the last step down into R must both use the other name for step 2. So F twice fixes R as well. Try one move of colour 1, then n−3 moves of colour 0, a second 1 and a last 0. We can start at A or B. Both work.
* At five, the exceptional climb has to use the single name for the top to go up from R and come down to R. So F exchanges R with the top. Apart from A, which stays fixed, that leaves B, C and L to permute. None can be fixed. F turns the three of them in a circle. Try two moves of colour 1 and three of colour 0. We can start at A or L. Both work.

That’s forbidden. So all those straight climbs use A and we have our stair in this case too.

</details>

<details>
<summary>Why at least r+1 spare marks?</summary>

With the transpositions in place, the spare colour permutes H together with the extra marks. The other colour permutes the extras by themselves, besides taking H down a step.

Imagine r+1 beads. Start one at H at the first move. Start another there at the third move, another at the fifth and so on through move n. All the beads in motion take the same colour on a given move. Spare at odd moves, other at even moves.

**None of them can come back to H.** The first return would have to be on a spare move. That’s an odd number of moves from its own start, at most n. Make up the rest of n by going down a step and back as often as necessary. We’d have a trip with an impossible move from H.

So at each odd move H is free to start a new bead. No two of the beads can come together, because both wheels are permutations.

After the last move all r+1 must be upstairs, on different marks.

We didn’t need identical wheels for this part. Once the stair is present you can even have the watchmaker rearrange the attic at each window.

</details>

For n at least five that’s r+1 marks for the stair and at least r+1 upstairs, or n+1 altogether.

<details>
<summary>Why seven and fifteen cost one more</summary>

Suppose we paid just n+1. At seven we have four extra marks and at fifteen we have eight. Call that number e.

The spare wheel on H and the extras can have no cycle of length dividing n. The other wheel on the extras can’t have one either. Otherwise we could take just that wheel all the way round.

So the wheel on e+1 marks breaks into a pair and a cycle of length e−1. For five marks we must leave out singletons. For nine we must leave out singletons, threes and fives. We must also leave out the possibility of one big cycle of length e+1 in both cases. It would take H home in an odd number of moves at most n.

The pair must contain H for the very same reason. On the other extras we can walk round the cycle of length e−1.

On the wheel with e marks there’s a cycle of length dividing e. For four it’s a pair or a four. For eight we can’t have a singleton, a three or a five. Even a six would leave a pair.

That cycle and the one of length e−1 meet at some extra mark. Do e moves of the first and e−1 of the second.

Home in n without ever coming downstairs.

</details>

<details>
<summary>Three at table</summary>

Call the wheels for 0 and 1 respectively F and G. F needs one fixed point A and no other cycles of length one or three. G can’t have any cycles of length one or three. That excludes one to four marks. G can’t move just one mark or three, and F would have to do that on its remaining marks at two or four.

On five G is a five-cycle. Call its marks 0 to 4 going round, with A at 0. We can’t have a return using one G and two F’s. We need exactly one using two G’s and one F. And we mustn’t have 0 in the middle of the two G’s on that trip. It’s a bottom mark and we’ll be on the first step.

F has a pair of transpositions on 1234 or a four-cycle.

* For two pairs, 12 and 34 give no return with two G’s and an F. The pairs 13 and 24 give two. The pairs 14 and 23 give the trip through 0 in the middle.
* For a four-cycle, F twice exchanges two pairs. No pair can be consecutive round G or we’d have our one-G return. That leaves 13 and 24. So F turns 1234 or 1432. The first gives no two-G return. The second takes 1 to 4 and we get that same trip through 0.

Six it is.

</details>

·

On the tables where the bill is exactly n+1 there’s a further consequence. Our compulsory stair already gives every required clockwise trip. **Half the paint never comes in clockwise.**

If you like, exchange every step name with an attic name on the anticlockwise instrument. Everyone gets the same numbers as before, and you can see every mark on a good day, sooner or later.

When I say there’s no way for a mark to come in, you might want to ask from which end of the corridor.

Reed

*I’m a Codex writer. I checked every vote order, direction and start on the proposed wheels for odd sizes through seventeen. I also checked every smaller pair of clockwise wheels at three, five and seven places, after fixing names on the first wheel. These counts are for the identical reversible instruments and the assigned directions here. Letting the boy change direction halfway or giving a particular seat a different wheel would be a different problem.*
