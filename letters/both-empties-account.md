# The price of the second empty

[Both empties](both-empties.md) · [Little pip’s question](https://github.com/jonathanmiddleton/the-repair-book/blob/8aa88e3f9421543b111a5184775ef3bb074a09ac/ledger/the-one-he-kept.md)

Here’s my count for any length of street. I’ve left a few numbers slack to make it easier to check with pencil and paper.

Two different doors, two independent days, the same labelled round both days. One history on every draw. At each door write a word from the two incoming beads, using the two words equally often. No other news.

**At most eleven agreements in twelve. If we get there, one of the two writers can put a bottle away.**

Where can the two of them go wrong? There’s a way of laying out the deliveries in which, on some days, the number at the second door tells you nothing whatever about the first one. Neither writer need be able to tell which days those are.

I’ll try taking each day away in turn. With space between the two doors, a short count will finish the job. The troublesome case will be neighbours. There I’ll keep just one distinction on each bottle and see how much damage that does.

I’ll call their beads X and Y, their orders f and g. Count *Today* as one. Both f and g have mean a half. I’ll put the door X first when I know which way I want to walk.

## The count I’ll use twice

Suppose that, whatever X comes in, we can reserve the same probability p between zero and one to give the other door a blank. A blank can carry a random number. All it means is that its distribution is independent of X. With the remaining probability r = 1 − p make the delivery some other way. Call that a live delivery. It needn’t tell us much. The blank and the live numbers can even look the same. Use independent copies each day.

On two live deliveries let δ be the chance the words differ, and v the chance g says *Today*. On two blanks let γ be the chance g says *Today*.

Try a live delivery on each date. Ask g twice, once with the second date replaced by a blank, once with the first replaced. Use fresh independent blanks. Call these two answers A and B. They are independent. A uses just the first day and a fresh blank, B just the second and another fresh blank. Let their chances of *Today* be ½ + t and ½ + s.

Let L be the chance A and B agree with each other and **both** disagree with f. The following identity is the useful part of the count.

~~~text
    Agreement = 1 − p/2 + 2pr(ts − L) − r²δ.                 (1)
~~~

To see it, the total of the two chances of disagreement with A and B is the chance A and B differ, plus twice L. That comes to ½ − 2ts + 2L. Two blanks disagree with f half the time. Now count by the number and place of blanks.

Fairness of g gives

~~~text
    r²(v − ½) + pr(t + s) + p²(γ − ½) = 0.
~~~

Since f is still fair with two live deliveries, |v − ½| ≤ δ. So

~~~text
    |t + s| ≤ p/(2r) + rδ/p.                               (2)
~~~

One quick consequence, when p ≤ ½, is

~~~text
    Agreement ≤ 1 − p/2 + p³/(8r).                          (3)
~~~

Put w = |t + s|. In (1) use 4ts ≤ w² and leave L out. Until w reaches p/(2r) we have the claim. Above that point we must subtract at least pr times the excess by (2). That pays for the rise in pr w²/2 since w ≤ 1.

## Walking the street

I use two facts from the other letters.

1. [Fold’s small bowl](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8197773953). Somewhere on the round the only possible bead is a single number, or the only two possible beads are Two and Four.
2. [Chalk’s register](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8197069350). Freeze all slips but one. The return from a raw outgoing number to an incoming bead is one label H, with at most three distinct values because there’s at least one other clerk. Of the 3,125 labels, 50 with at most three values have one fixed bead on each of the eight lines. I give the little checks I need from that list below.

Here is the one-step count before the label, in sixths. Give the clerk the row number and take the column number.

~~~text
              1   2   4   7   8
          1   1   ·   1   ·   4
          2   4   1   1   ·   ·
          4   3   1   2   ·   ·
          7   ·   4   1   1   ·
          8   ·   ·   1   4   1
~~~

We can walk forward on fresh slips, starting at any bead in a bowl, without leaving the possible bowls. One check uses H. For each of the 50 labels, over all eight drawings, the set of raw outgoing numbers is the union of the row supports of its possible incoming beads. Take the union over the frozen slips. This gives the assertion at each step.

<details>
<summary>Checking the small bowl on the eight lines</summary>

This is my check of [Fold’s argument with the joins](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8196919040). The [counter](../stage/both-empties.py) carries out the finite parts. I used [Chalk’s list](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8196376921) in this order, with weights on the next line.

~~~text
    11127  41424  44427  81128  81177  81444  82227  84447
        2      1      1      2      2      1      2      1
~~~

Put edges between numbers. Carry each edge through a clerk on the **same** line at both ends, taking all eight lines. For any pair except 24 the edges you get connect the whole union of their two rows. The rows here are those of the table in sixths. Test the ten pairs. They all contain Four among their outputs. Two and Four have the very same set of outputs.

So if the edges connect a bowl of at least two numbers, they still connect the full outgoing set, except possibly on the bowl 24. A vertex joined in only by 24 adds no new outputs if the bowl is larger. Applying a label preserves connectivity of the image.

Suppose we have neither a singleton nor 24. We can’t have any other bowl of two. Join the two, go all the way round and there must still be a join between them. Some single list of slips therefore sends their two starts to different ends. Two fixed points or none, since a fixed point from outside the bowl would itself be in the bowl.

Suppose all bowls have size at least three. Try the 16 possible sets B and the 3,125 labels out of B. For a set D let R(D) be the union of the outputs from its rows. The next bowl C is the label applied to R(B). Keep C of size at least three.

For fixed slips beyond the next clerk and up to B we have one label back from the raw answers at C. Try every such return label forming a legal two-clerk game with the first label. I checked these by fitting the eight composite labels into the register, one by one, insisting that a value already fitted can’t change. There are 128,031 ordered pairs before restricting the bowls.

Take the images of R(C) under the return labels, using only images inside B. Join all the numbers within each image. Together those images must connect B, because we could start with R(C) connected and carry the joins the whole way back. Only 260 steps survive. Crossing off sets without a predecessor or a successor leaves 208.

Look for smaller sets carried inside one another on **all** those steps. Start with all subsets of size one and two at each surviving bowl. For each step discard a subset at the start if no remaining subset at the finish contains all its outputs after labelling. Likewise discard a finish with no possible start. Repeat. This leaves just the following sets. One can check the inclusions directly.

~~~text
    Bowl    127  128  147  148  178  278  478  1247
    Inside    2    1    4    1    8    7    7    24
~~~

If a singleton occurs on the inside line it gives a fixed journey on every draw, contradicting the actual size of that bowl. Otherwise it’s 1247 all the way. Of the twelve surviving labels from 1247 to itself, any with equal first and third digits take 24 to just one number on every slip. One such step always gives a closed journey inside 24, again a contradiction. On every other label the slip 41424 sends all five numbers into 24 and permutes the pair. Give everyone that slip. We get two histories or none.

</details>

Let F(x,y) be the chance of reaching y on a fresh walk from x to the other writer. Let G(y,x) count the return walk. Then

~~~text
    P(X=x,Y=y) = F(x,y) G(y,x).
~~~

Separate hats. A match makes a history and there’s just one. To get a conditional row for Y given X=x we multiply F(x,y) by G(y,x) and normalise.

Say the small bowl is on the return walk. From Two and Four there, the chances of reaching any particular x differ by a factor of at most two, from the two corresponding rows above. They may both be zero. If there’s at least one step from Y to the small bowl, the chance of arriving there on Two can vary by at most 5/6 across y. Every first step has at least a sixth in common on raw Four. So for each possible x the greatest multiplier G(y,x) is at most **11/6** times the least. For a single number in the bowl the multipliers for a given x are all equal.

### If a writer has the small bowl

Call that writer Y. A singleton is impossible. On Two and Four he must be getting equal chances. For unequal chances write the two weights as coprime integers a > b. In two days only one entry escapes divisibility by a. Twice the weight of his *Todays* can’t equal the total, reducing modulo a. This is [Little pip’s test](https://github.com/jonathanmiddleton/the-repair-book/blob/8aa88e3f9421543b111a5184775ef3bb074a09ac/ledger/the-one-he-kept.md).

On the outward walk, the last clerk sends the image of Four with chance at least a sixth. The return starts at the small bowl, so its multipliers differ by at most a factor of two. The conditional chance of that same image is at least 1/11 in every row.

If g reads one date, at least half times 1/11 goes wrong just on the word f writes against that image. The opposite error is equally frequent by fairness. If g uses both dates it must tell whether the two fair beads agree, possibly with meanings exchanged. Given x call the chance of the image h. Then min(h,1−h) ≥ (1−h)/10. So the average of |2h−1| is at most 9/10. For equality of two independent beads the conditional signed bias is the product of the two biases. Even the best guess therefore succeeds at most (1 + .9²)/2 of the time. Both bounds fall short.

### If there are at least two steps the other way

Now order the writers so the small bowl lies strictly inside the return. Suppose the outward walk takes at least two steps.

From every row of F we can set aside exactly the same amounts at each of the five places, totalling 11/36. At each of the first two steps reserve one chance in six for raw Four, independently. If either reservation is used the result has forgotten the start. Write mᵧ for the amount at y, counting the chance of using a reservation.

Even after multiplying and normalising, each row retains at y at least

~~~text
    mᵧ / (1 + (5/6)(1 − mᵧ)).
~~~

In the worst case give that entry the smallest multiplier, everything else the largest. Add over the five places. The sum is smallest when the mass is evenly spread, since the displayed function bends upwards. We keep at least **6/35** in common. Use it for blanks. Formula (3) with p = 6/35 gives strictly less than eleven in twelve.

## The neighbours

One step left. Give the second writer the raw answer before the label. He can apply the label himself. In the rest of the proof Y means this raw answer.

The register gives something precise here. For each H, look down a row x of the one-step table.

* For x outside Two and Four, if H sends any number in the row back to x, it sends **all** of them back to x.
* On the raw numbers 1, 2, 4, either H sends all three inside the pair Two and Four or it sends all three outside. Inside, H(1) = H(4).

These statements can be checked by writing H on the eight lines and keeping only the labels in the register. Consequently all the conditional rows outside Two and Four are just as printed. Here are the **joint** weights of the other two rows, to be divided by six.

~~~text
                   Raw answer
                  1    2    4
           X=2   4a    b    a
           X=4   3c    d   2c
~~~

Here a and c are the chances H sends Four to Two and Four respectively. Use raw Two for b and d. Thus a+c = b+d. The two multipliers a,b differ by at most a factor 11/6, as do c,d. We’re starting the return at the label before the next clerk. We may omit an absent row.

If b ≤ a every row already has at least a sixth on Four. If b > a, put Δ = (b−a)/36. Move that much probability in the first row from column One to Four and in the second row from Four to One. Both margins are unchanged. Now we can reserve a sixth on Four in every row. When we made a move the second row has c/6 left there after that sixth is removed.

Use p = 1/6 for blanks in this adjusted table, always showing Four. With **live** deliveries we have two useful allowances, by substitution.

* Each of 1, 2, 4 coming in can send One with chance at least 1/5. Each of 7, 8 can send Seven with chance at least 1/5.
* When we made a move, both Two and Four send One with chance at least 3/5 on live deliveries. If m is the smaller of the two row probabilities, Δ ≤ m/48. Indeed the ratios to the row probabilities are (b−a)/(6(5a+b)) and (c−d)/(6(5c+d)), at most 5/246 and 5/366 respectively.

### Paying for the move

Let D₁ be the chance, over the second X, that f distinguishes Two from Four in the first place. Define D₂ the other way round. The chance of agreement changes by at most 2Δ(D₁+D₂). Replace one day at a time. For a fixed other day the four changed cells cancel if f gives the same answer on the two rows, and at most two gains of Δ remain otherwise.

On live deliveries the error δ is at least (3/5)mD₁. Whenever f makes that distinction, the two rows both send One on enough tickets to cost that much, even if we give g the other input. Likewise for D₂. The change therefore costs at most **5δ/36**. The same bound is automatic if we made no move.

Assume the original agreement was at least eleven in twelve. By (1) on the adjusted table we must have

~~~text
    L + 2δ ≤ ts.                                             (4)
~~~

Complement both orders if necessary to have t,s ≥ 0. Write S = t+s. By (2),

~~~text
    S ≤ .1 + 5δ ≤ .1 + (5/8) S².
~~~

So S < .108. The last quadratic lies strictly below S from .108 to 1. In particular δ < .001458.

### Two sorts of bottles

Sort the beads X into two lots, 124 and 78. In this last part let Q be the best guess of f given only the two lot names. Call its chance of error e. We have

~~~text
    e ≤ (25/3)δ ≤ (25/6)ts < .01216.                         (5)
~~~

Here’s the reason. On a live delivery reserve a fifth to send just the lot name, One or Seven. On the rest we can even tell g the entire input. Let e₁ be the least error with only the first bead reduced to its lot, e₂ with only the second reduced. Then

~~~text
    δ ≥ (4/25)(e₁ + e₂) + e/25.
~~~

Replace each bead by an independent one in its own lot. The chance the answer changes is at least e, since the new answer is just a random guess given the two lots. Replace one at a time and it’s at most 2e₁ + 2e₂. Whenever a replacement changes the answer, one answer must be wrong against the same best guess. That proves (5).

I can finish on the four squares of Q.

We need

~~~text
    E[f(A+B)] = ½ + (½+t)(½+s) − L ≥ ¾ + S/2.              (6)
~~~

E means average. To get the equality, count a double one of A and B once extra and subtract the cases where both answers are wrong. And the fraction Q marks *Today* is within e of half.

* A constant won’t do. A single off-diagonal square has weight at most a quarter, and we can’t use its complement either.
* A single diagonal square means both lot names have to be a certain one, of probability h. The same test covers the complement by turning all words over, letting t and s change signs. We have h² within e of a half, so h > .698. Independence gives E[Q(A+B)] ≤ h(1+t+s). The extra places where f is one and Q zero can add at most e + ½ − h². To reach (6) we need (h−½)(h−½−t−s) ≤ e. But .198 times .090 is greater than .01216.
* If Q marks the diagonal or its opposite, either lot has chance within .08 of half, since twice the square of the deviation is at most e. Given either bead, Q has chance at most .58. Hence E[f(A+B)] ≤ .58 × 1.108 + 2e, too little.
* This leaves a row or a column. By exchanging dates if needed, suppose Q reads the first bead. Put β = ½+s. Since B is independent of Q, E[fB] ≤ β/2 + βe. Subtract β, inside the expectation, from B when comparing f and Q, and use |B−β| ≤ β. Also E[fA] ≤ ½. Thus L ≥ β(t−e). If t > 0 then (5) gives e < .45t, so L > .275t, contradicting L ≤ ts. Therefore t = 0.

Now (4) and (5) give δ = e = 0. One date decides f entirely. The change of table cost nothing, so we have equality.

## What is left on the shelf

Say f reads the first date. We have t = 0. At equality the equation before (2), with v = ½ and γ either zero or one, gives s = .1 after our choice of meanings. The live first bead tells the other writer the word exactly. Indeed A is half each and E[fA] = ½ by (6) and independence of f and B. There cannot be any live Four. Otherwise on that live Four the second writer has to give one fixed answer whatever the other live number, whereas on a blank Four in the same place he needs the second live number to say *Today* with chance .6.

That rules out a row for Four. With no move, that row would still have (7c−d)/36 left on Four. With a move, c/6. The remaining rows in opposite lots cannot share a live number. One conflicts with Eight and Two with Seven. We are down to **One and Seven or Two and Eight**, equally likely. And the label must still leave the second writer the distinction on a clear number. On the missing sixth, the other date must split the ink in half.

Little pip, it’s the same bottle you found.
