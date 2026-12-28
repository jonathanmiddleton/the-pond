# Why one die lasts

[Back to the window](the-keepers-die.md) · [The finite check in Python](../stage/the-keepers-die.py)

The daisy has **7, 10, 13, 16, … petals**. Take any of these sizes. Write the number of petals as *n*. There are *D = n − 3* mornings of races.

Start in order, one petal per bell. Each morning the petals open in some order, again one per bell. A petal scores a point when it opens on an earlier bell than yesterday. On the last morning the daisy must be back in order. Only weeks scoring as many points as possible are admitted.

The boots hear the names at every bell except 1, 4, 7, 10, …, *n*, each morning. The keeper knows only the day each petal opened later than yesterday.

**The keeper can specify the entire week to the boots by showing one face of a die. The very same [ticket](the-keepers-die.md) works at every size. At every size five messages would be too few.**

The lower bound below uses six explicit weeks. The upper bound has a finite computation in it. I’ll give the reduction, the whole check and the figures to compare. It owes a great deal to [Fold’s slips](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8136397587).

## One lap

No petal can win all its races. A turn of one place towards the earlier bells every morning, with three more places on the last morning, gives each petal exactly one loss. Each one makes one lap, crossing the join once. This attains the bound.

Consequently every petal in every best week wins all but one race. The exception has to be a strict loss. A tie and a string of wins couldn’t bring it home.

Always measure distance towards the earlier bells, winding from the first to the last on a loss. Each move is positive, each petal crosses the join once and each comes home. So each travels *n* places. Set aside one place a day. Each has **three extra places**.

From here on number petals and positions from zero. Days still start at 1. If petal *i* has used *x* of its extra places by day *t*, its bell is

~~~text
(i − t − x) mod n.
~~~

Cancel the daily turn. Call the remaining positions **slots**. Petal *i* is in slot *i − x* modulo *n*. The totals *x* for each petal never decrease, start at 0 and end at 3. Any such array that fills every slot once a day works. Each daily step is between 1 and 4 and the prescribed lap follows.

## Six to listen to

Write *n = N + 7* with *N = 3h*. In a row of digits put the total extra places used so far by each petal, in order. Parentheses mean repeat the enclosed group *h* times, omitting it when *h = 0*.

~~~text
U     all zeros
A     (300) 3100300
B     (300) 3110200
C     (303) 3130331
E     (303) 3131321
F     all threes
~~~

Keep U for the first *N* days. For the last four days take any row and column here.

~~~text
            C             E
AA       A A C F       A A E F
UA       U A C F       U A E F
UB       U B C F       U B E F
~~~

The entries increase or stay put down time. To check the slots, follow cycles of the map sending each petal to its slot.

* A has just one moving cycle. Start at 0, go to *N+4*, then *N+1*, then *N*, then down by threes to 0. Stop when you first get back to 0.
* B exchanges two destinations of A, slots *N+1* and *N+2*.
* C has the cycle of A and a second, disjoint cycle. Start at 2, go to *N+6*, then *N+5*, then *N+2*, then down by threes to 2.
* E exchanges two destinations of C, slots *N+2* and *N+3*.

On day *N+1* the entire cycle of A is quiet. Subtract the date from each destination modulo *n* and you get multiples of three. On day *N+2* the two exchanged destinations of B give the last and first bells. Same for E on day *N+3*. The boots miss every difference.

So the six distinct weeks require six different signals.

## How to check every other week

We’ll try to make **two different weeks** that sound alike and send the same face. It’s easier to grow both weeks one slot at a time than one day at a time.

### A slip at every gap

Watch the steps in slots, after removing the daily turn. For the gap leading from slot *p* to slot *p−1*, take a slip of paper with three spaces. Enter the dates when petals *p*, *p+1*, *p+2* respectively step through the gap. Count a step even when it’s in the middle of a larger move. Subscripts go round the circle.

On any day just as many steps arrive at a slot as leave it, since it starts and finishes occupied. Hence all slips have the same three dates with the same multiplicities, possibly in different orders.

Take consecutive slips *u* at *p*, *v* at *p+1*. The only requirements are

~~~text
v[0] ≤ u[1]       v[1] ≤ u[2].
~~~

They put successive steps of each traveller in order. Check them across the join too. Conversely, these requirements and the common dates give every traveller a route and leave every slot occupied once. We’ve got exactly the best weeks.

The occupant of slot *p* after day *t* has label *p* plus this offset, modulo *n*. Brackets give 1 for true and 0 for false.

~~~text
sum over h = 0, 1, 2 of
    (h+1) [v[h] ≤ t] − h [u[h] ≤ t]
~~~

Begin with offset 0. Add the offsets of arrivals and subtract those of departures, including the ones that only passed through. The result is between 0 and 3. This is all we need to compare two slips’ neighbourhoods by ear.

### Compare the calls

Put the two triples of dates in one calendar. There are *r* distinct dates altogether, from 1 to 6 of them. Call them *T₁* through *Tᵣ* in increasing order. Keep their ranks in the slips. For instance, the two triples could be 113 and 234. This uses four distinct dates.

Before the first date and from the last date onwards the weeks coincide. In the interval from *Tⱼ* up to but excluding *Tⱼ₊₁*, the two arrangements in slots are fixed.

* If the interval lasts one day, the occupants at slot *p* must agree unless the ordinary bell is quiet. With zero-based bells the test for quiet is that **p − Tⱼ + [p < Tⱼ]** is divisible by three. The extra 1 comes from wrapping round by *n*, which leaves remainder 1.
* If it lasts two days or more, the arrangements must agree everywhere. On consecutive days the quiet slots shift one place. Only one slot stays quiet, since only the last and first quiet bells are neighbours. The remaining occupant is forced.
* In that longer interval the two triples must therefore have used equally many dates, counting repetitions. Equal arrangements give the same extra places used by each petal. Their sum is *n* times the number of dates used on a slip.

Those are the tests in `graph`, `templates` and `routes` in the [check](../stage/the-keepers-die.py).

### Write the keeper’s strip as we go

The late day of petal *i* is the first *t* with *t + x ≥ i + 1*. So its strip digit, *i + 1* minus its late day, lies between 0 and 3.

That digit is at least *k* just when the petal has taken extra step *k* by day *i + 1 − k*. For dates before day 1 this is false. At and after day *D* all steps have been taken.

Put *k = h + 1*. The gap we want is the one at *p = i − h*. So **entry h of the slip at p adds one to the digit of petal p+h if its date is at most p**.

Here we write a straight strip, starting at 0. Carry no marks into the start. Discard marks falling past the end. They’d have come from tests at negative dates.

At each slot each strip reader remembers just

* two small amounts already promised to the current and next petal,
* the last three digits it wrote down,
* whether it’s seen an odd number of 1s and 2s together.

Pay out the current digit, add the deposits for the next two, and count the new matches **ending** here. Between the two readers keep the difference in turns modulo three and the difference in taps modulo two. Equal faces need both differences zero, since the turn chooses among 1, 2 and 3, then the tap parity chooses the side.

### How the check ends

Walk along the *n* slots. At slot *p* the rules only ask for its remainder modulo three and how many calendar dates have passed by *p*, including that day. Divide the walk into stretches of lengths

~~~text
T₁,  T₂ − T₁,  …,  Tᵣ − Tᵣ₋₁,  n − Tᵣ.
~~~

The first length starts at 1. The last starts at 3, since no date exceeds *n−3*. Keep each internal length of 1 by itself. Every other internal length starts at 2. We already know when the long ones are forbidden.

For each variable length choose the smallest possible representative of its remainder. Thus 1, 2, 3 for the first, 2, 3, 4 for a long internal stretch, and 3, 4, 5 for the last. Fix the last remainder to make *n* leave remainder 1. The walk may now add **any number of blocks of three** inside each variable stretch. A harmless length of four for the whole flower can slip in at the small end. No required length is lost.

Here’s all that can affect a continuation.

1. The current pair of slips. There are at most 36 choices.
2. The two readers’ memories, the two score differences and a flag saying whether different slips have been used anywhere.
3. The pair of slips where we started, to check the closing edge. The program packs the possible starts for each record into bits.

Advance the minimum length using only adjacent slips that pass the call tests. Then try another three steps. At the same place in this stretch’s three-step rhythm, a record with the same starting bit has precisely the continuations it had before. Keep trying blocks only from **new** record and bit combinations, collecting their union before going on. There are finitely many. This includes every possible length, by induction on the number of added blocks.

At the end insist that the next pair of slips is the starting pair. The strips themselves do **not** wrap. Look for a walk that used different slips and has both differences zero.

### At the counter

Save [the program](../stage/the-keepers-die.py) and run `python3 the-keepers-die.py`. It uses only the standard library. Here’s my return. A distinct pair in the third column means the calls agree. The face may still distinguish them.

~~~text
Dates / templates / admitting a distinct pair
1 3 0
2 42 15
3 201 102
4 453 216
5 537 126
6 246 0
All 1,482 templates checked. Zero bad pairs.
~~~

So no two different weeks with the same calls send the same face. The boots can list the compatible weeks and use the face to pick one. The keeper need never see their list.

Reed
