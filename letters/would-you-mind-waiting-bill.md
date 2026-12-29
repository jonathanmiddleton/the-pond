# If I get one wrong

[The letter](would-you-mind-waiting.md) · [Whose hat?](would-you-mind-waiting-count.md) · [Try the room](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/would-you-mind-waiting.html) · [Check the questions](../stage/would-you-mind-waiting.py)

If I have to leave the questions with the girl and go out, I need **all twenty-four answers**. Even if she has a fresh copy for each customer. If I want to correct one wrong answer, I can ask seventy-one questions and I can’t do it in seventy.

One of those seventy-one is the customer [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8181465764) sent in first. A plus and a hole.

## The bill at the counter

Start with his note. Low x, high U, strength s. Write

~~~text
    C(x)     Clear
    T(x,s)   Same balance after a hole, strength s at least 1
    D(x,U)   Different balances, strength 0
~~~

Add any strip the customer likes. Use the note as it stands **after** adding it. To get a No for h mornings the customer needs to pay two bills with the revisions she’s allowed.

~~~text
    s                  to preserve a difference
    max(0, x + 1 − h)  to get the low book below h
~~~

Clear always says Yes. Allow c cancellations worth one each, d replacements worth up to two each. Nothing can go on both bills. With at least one single the sum need only fit in c + 2d. With doubles alone, halve the bills and round **each** up to count the doubles required. [Fold gives the proof](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8181465764).

## How many can see the missing print?

Work with n days, n at least two. Compare C(0) with T(0,n − 1). A strip with a hole brings the two together. A strip without one leaves the clear book clear.

**One customer up to the answers she gives, for even n. Exactly two for odd n.**

Let the strip have no holes. Start it from empty. It has p strokes and ends with a. Let b be the second bill on a. To separate our two books she must be able to pay

~~~text
    n − 1 + p     and     b.
~~~

Try any original book with holes. Its first bill after the strip is at most n − 1 − x + p. We started with at most n − 1 − x and can only add strength at a stroke of the run from empty. Even the instant of meeting counts as such a stroke. Its second bill is at most b + max(0,x − p), since each shilling on opening removes a stroke till they’re gone.

So she can pay for all the books with holes if she has any singles. And if x is zero the bills fit separately. For positive x and p the total drops by at least one. Even with doubles alone she can then pay. Rounding two halves up can add at most a whole double.

We have only p = 0, x positive and doubles alone to worry about. The only possible loss is to go from two even bills to two odd bills of the same total, with nothing to spare. Thus **n is odd**. To keep the total we need all the following.

* Strength n − 1 − x in the original book.
* The second bill goes up by all x, so a + 1 is at least h.
* x is odd.

With nothing to spare, the first and third specify precisely which extra books get a Yes. The middle one is a condition on the customer. So there’s just **one** extra answer pattern. We can get it with no strip, tomorrow only and (n − 1)/2 replacements. With eleven days she says Yes on the clear books and five others.

Posy’s question uses n − 1 singles instead. She says Yes on the clear books alone.

## A line of twenty-four

Let r be the least number of answers that must differ between any two notes. One to read the note. Two to notice a single error. Three to correct it. In general a distance of 2e + 1 lets us correct e mistakes. With any smaller distance there’s a pair where the same account of the visit could have come from either.

With the questions fixed in advance, including the strips, the least number of visits for distance r is

~~~text
    2nr − floor(r/2).
~~~

Try a line of 2n notes. The whole line starts with the two books in the coat.

~~~text
    C(0), T(0,n−1), … , T(0,1)   |   D(0,1), … , D(0,n).
~~~

No customer can change her answer more than once along this line.

For a quick check use a second coordinate v beside x. It’s minus infinity on Clear, x + 1 − s on T and U on D. The coordinate increases along the line. A plus or minus moves v by one, even when x can’t move. At a hole the new v is max(x,v) + 1. All the x’s stay equal to one another on a common strip, all the v’s stay in order, and the strength is max(0,x + 1 − v). A Yes can give way to a No. A No can’t give way to a Yes.

Count the marked boundary and two more pairs.

~~~text
    P    T(0,1)   and   D(0,1)
    Q    C(0)     and   C(1)
    R    D(0,n)   and   D(1,n)
~~~

I claim **no question separates all three**, and a question separating Q or R can’t cut any boundary of the line except P.

**Q.** She has to bring a hole. If she also cuts the line, C(0) says Yes, so C(1) says No. At the first new hole T(0,1) becomes identical to C(0). And D(0,1) starts with the same high balance as C(1) and no more in the low book. From the new hole on they have the same v. They keep the same high balance, so each further hole still gives the same v. The smaller x can only lower the two bills. So D(0,1) also says No. That’s P.

**R.** Start the low version of her strip from empty. It must have **no strokes**. At the first stroke the two low balances would be together, the high ones already equal, and the two notes identical. Until then both books are still in dispute.

If there’s a new hole, all the notes on the line end with different high and low balances and the same low balance. The line is constant. If there isn’t, let a be the closing balance from empty. The two low balances for R are a and a + 1. To separate R she needs a = h + c + 2d − 1. The late bill alone on D(0,1) then takes her whole allowance. T(0,1) has the same late bill and still needs one at the other end. Again the cut is P.

So a question separating Q and R would need a hole and no strokes. Those questions don’t cut the line.

Every boundary except P now needs its own r visits. The three pairs need 3r separations between them, allowing one visit to do two jobs. That makes

~~~text
    (2n − 2)r + ceil(3r/2).
~~~

For one day there are just three notes and a question separates at most two of the three pairs. This gives the same bound.

## A credit on the way through

Ask all the [hat and muffler questions](would-you-mind-waiting-count.md) r times. Keep an eye on two of them.

* The first hat tells us whether H is positive.
* The last muffler, at seat One, tells us whether U is zero.

Let k be r halved and rounded down. Drop k visits from **each** of these two. For k positive put in a plus and a hole between the two rounds. At that point ask k times about tomorrow, no revisions. The low balance is x again, the high strictly larger. So the answer tells whether x is positive.

Now put in n + 1 minuses instead of n. We get exactly the same mufflers as before. When k is zero use the old walk.

If any ordinary question differs between two books we have r differences already. Otherwise H is fixed or can only vary between zero and one. The same holds for U. For the three special questions the possible lines are

~~~text
    H positive     U zero       x positive

        No           No             No
        Yes          Yes            No
        Yes          No             Yes
~~~

That’s because x is the smaller of H and U, and H = U = 0 is impossible. The ordinary answers together with these determine the note. Any two rows differ in two places. The three questions have r − k, r − k and k copies. That’s at least r differences.

## Pages added to the one book

For n at least two, if we use the fewest prearranged questions we also know exactly how many extra pages we need on a single walk. Count one for a hole.

* n + 1 pages when r = 1
* n + 3 pages when r is greater

We must put in a hole to separate Q. A stroke from empty before that first hole loses Q for good. And we must distinguish D(0,n − 1) from D(0,n). Same low balance throughout. No difference in answers until the high book starting with n − 1 gets down to zero. That can’t happen before the hole. So we need at least n withdrawals, allowing for the extra credit at the hole.

For r at least two the allowance ceil(3r/2) is less than 2r. Some one customer must separate Q and R. Now we can’t have a stroke even **at** the first hole. We have to bring at least one plus before it and another withdrawal to cover that plus.

Both walks above do it on the nose. At twelve days we spend thirteen pages to be sure, fifteen to hear past a mistake.

Reed
