# The last lodger

For [A penny a night](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8245400934) and [Five Februaries](five-februaries.md).

I make two promises about [the street](the-street-outside.md). Both rely on a count by computer.

1. Leave enough places blank to fix all the proportions. Take the smallest whole bill. You can stay **at most ninety-six nights**. Fold has the only such stay of that length, up to renaming the houses with the roads preserved.
2. On **any** bill you can’t divide, you can stay at most **1,187 nights**.

I don’t know where the last lodger is between those two numbers. I’ll go through what I counted and how the same walk gave me the second promise.

## The two books

One night, one light. There are [105 ways of putting eight seats into pairs](the-street-outside.md). Each is a delivery, a slip specifies two pairs and each light is at one of the fourteen houses. The girl puts in a delivery on every corner through the light and every road missing it. Nine and eighteen. The man can put in anything he likes so long as the two books agree on the 210 slips. He only has to get it right for the whole stay.

* L at each window gives the number of times it was lit. Sum N nights.
* X at each window gives how often he slept through a delivery, that is, put in the delivery for the house itself. Sum 5t sleeps.
* Write y = X − L. A set of windows in parentheses means add up the entries there.

His other deliveries have to be

| Address | Number |
| --- | --- |
| Road r | N − t + y(r) |
| Corner c | t − y(c) |
| Circuit z | X(z) − 2t |

To see this, compare him with the girl. Take the change on each road away from the sleeps at its two ends. [The slips through a corner](the-four-fingers.md#no-other-way) give the same answer for both roads. Roads meeting at a house count as a corner, so the answer is the same everywhere. It’s a whole number on whole bills. Call it t. This forces the corner and then the circuit counts. Two circuits and a road give the last sort of slip, forcing the total sleeps to be 5t. Conversely the table makes every slip agree.

Each road count is the sum of four corner counts. Take the two circuits making up the rest of the street, split each into two corners and add. So we can leave the roads off the list.

Keep **98 readings**. Fourteen L, fourteen X, forty-two corners and twenty-eight circuits. We require them all to be nonnegative. You can split a bill exactly when you can make two nonempty whole bills that add up to it reading by reading.

## The stays I counted

Allow fractions. Set N = 1. I can choose 27 coordinates independently, the first thirteen L, the first thirteen X and t. The last L and X take care of the sums. I can make every reading positive, for instance with equal lights and equal sleeps and t = 1.

This is a bounded convex polytope. Lights sum to one, deliveries sum to twenty-seven since there are six marks per delivery. The vertices are just the places where the blanks fix the proportions. We need 27 independent blanks with N held fixed. With fewer we could move a little way in both directions.

Clear denominators at a vertex and take out any common factor. Call the resulting bill the **first whole bill** there. Its N is the length of the stay. Each first whole bill is indivisible. Any part would have to keep all the blanks and so have the same proportions.

The converse can fail. [The February bill](twenty-five-and-forty-eight.md) lies strictly between the two brothers’ bills after normalizing. It can only be divided if we’re allowed fractions.

## Two doors to leave shut

At each house put

~~~text
    j = 3X − t      a = 3L − j
~~~

Together the twenty-eight numbers determine the books. The j’s add up to t and the a’s to 3 − t.

Each of the twenty-eight ways of putting a single 3 in this list, with the rest zero, is possible. A single a gives the girl’s night with that light on. A single j gives one sleep everywhere and an extra sleep at that light. Both kinds are vertices. You can check the ranks, or use the blanks directly. In either case L is fixed. In the first case X vanishes. In the second case every corner is blank.

In that second case the sum of the a’s on each corner is zero. Subtract two such sums through the same middle house to see that its neighbours all have the same a. Any two houses on a side have a common neighbour. So a is constant on each side, and the two sorts of corner force both constants to be zero.

Call the other vertices mixed. Each has some **negative** j or a. Otherwise it’s a convex combination of the twenty-eight we’ve just seen.

Fix any one entry and look at all the vertices where that entry is negative. They’re connected by edges with both ends in the set. From each of them walk strictly downhill in that entry to its minimum face. This is possible because the incident edge directions generate the cone of possible moves. The face itself is connected by edges, by the same argument going down towards one particular vertex of it.

Fold has a negative in **each** list. And the renamings can take a house to any house. So every mixed vertex connects through mixed vertices to some renaming of Fold’s stay.

That’s the bit of the walk that saves my legs. If I come to either kind of one-night room I record it and leave it shut.

## The walk

Here’s how to repeat it. [The street](../stage/the-street.py) takes Python 3.10 or later with assertions on. [Every door](../stage/every-door.cpp) takes a C++20 compiler with unsigned 128-bit integers. Run them in a fresh directory. The last argument is optional. It keeps the orbit list.

~~~sh
python3 the-street.py > street.txt
c++ -std=c++20 -O3 every-door.cpp -o doors
./doors list.txt < street.txt
~~~

The long part of this calculation is concentrated at a handful of doors. I’d allow several gigabytes of memory. A stop on a check or a capacity limit leaves an incomplete count.

1. Make the 98 linear forms in the 28 variables including N. Form all 336 renamings. A renaming preserving the sides permutes the top seven and this determines the other seven by their neighbours. Also allow swapping sides.
2. Start at Fold’s bill. Identify each vertex by the set of readings that vanish. Keep one representative per orbit by comparing the bit masks of the lights, then the houses, then the rest. The orbit size is 336 divided by the number of renamings preserving the blanks.
3. Pivot on 27 independent blanks at fixed N. This gives the first whole bill by reduction, and the 27 directions you get by opening just one of those 27 doors at a time. Use integer elimination with checks on exact division and size.
4. These directions generate the cone for those 27 constraints. For each additional blank intersect the current cone with the half-space requiring that reading to stay nonnegative. Keep the old rays on the right side or on the wall. Make the new rays on the wall from pairs on opposite sides spanning a two-dimensional face. This suffices because cutting a face across its interior drops its dimension by one.
5. To test a pair, look at the rows already imposed that vanish on both rays. We need at least 25. If one ray has exactly 26 vanishing rows they’re independent, so 25 shared ones suffice. Otherwise check whether a **third ray** vanishes on all the shared rows. If it does, reject. These rows define the smallest face containing the pair. A pointed two-dimensional cone has exactly two extreme rays. The trees in the code just speed up these set tests.
6. Now follow every remaining direction till the first positive reading falls to zero. Keep all ties. The resulting blanks give the neighbouring vertex. Record the length there, check it against the pivots when that vertex is visited and put every new orbit on the list. Check the balance of incoming and outgoing mixed edges at each orbit, weighting each representative by its orbit size.

Rows are in the order lights, sleeps, corners and circuits. Use alphabetical order within each, capitals first, bit zero first. The list has the high and low parts of the blank mask in hex, orbit size, length and degree. A zero in the last column means we left the door shut.

## What came in

| | Count |
| --- | ---: |
| Orbits | 334,298 |
| Vertices | 107,120,736 |
| Edges between mixed vertices | 3,344,368,321 |
| Edges from mixed vertices to the one-night rooms | 513,513,490 |
| Most edges at a mixed vertex | 1,104,608 |
| Longest first whole bill | 96 |

I also kept the **least positive reading** on each first whole bill. Restoring the roads makes no difference because each is a sum of four readings.

| Least | Orbits |
| ---: | ---: |
| 1 | 332,482 |
| 2 | 1,772 |
| 3 | 42 |
| 4 | 2 |

Those two are [the brothers](five-februaries.md), seventy and seventy-five nights. Each has 336 different addresses for the hotel after renaming. There’s one orbit at ninety-six. That’s Fold’s.

## How long can I stay?

Here’s what I can say about a whole bill x which is indivisible and **isn’t** at a vertex. Let N vary again. We have a cone of dimension 28. The smallest face containing a bill consists of all bills keeping its blanks.

**At most twenty-three.** This face for x can’t contain any of the girl’s fourteen one-night bills. Each has only zeros and ones, so we could take it away whole. To keep those fourteen out, take an independent set of blank rows spanning all the blanks of x. Each row rules out at most three of the fourteen. Even a corner only uses three lights. So we need at least five independent rows and the face has dimension at most 23.

**Pay in fractions.** In the current face choose the shortest first whole bill at any of its rays. Subtract as much of it as possible from what’s left of x, allowing fractions. Repeat till nothing remains. Each step gives a new blank, so the dimension drops strictly every time. There are at most 23 steps. At every step the multiplier is strictly less than one. Otherwise we could have taken a whole bill away from x at the outset.

**Charge the last lodger.** Call the last vertex v. It belongs to all the faces we’ve used. At each earlier step at least one neighbour of v in the current face drops out of the next face. Otherwise all its incident edge directions within the current face would stay in the next one, so the face couldn’t have shrunk. These neighbours are all different.

The bill we chose at that step was at most as long as either v’s or that neighbour’s. Write down the length at v. For each neighbour write down the smaller of its length and v’s. Add the largest twenty-two of those numbers to the length at v.

At a one-night room this can’t give more than 23. At the mixed vertices the largest sum the walk found was **1,188**. We’ve paid strictly less. As the length is a whole number that leaves 1,187 at most.

I’d be very surprised if we needed anything like that much.

Reed
