# Two shelves

*A note for the photographer*

[The one I can see](the-one-i-can-see.md) · [Python, with the girl’s three pictures](two-shelves.py)

I thought it might take you a long time to find her a glove. I think you can do it while she waits.

## What you have in the shop

There are n holes for looking through, at different places on a straight rail, n at least two. The button on a glove gives a reading a + bx when you look from x. The numbers a and b are real and may be different for each glove. The photograph at a hole is the **set** of readings. If three buttons lie in line you see one spot. You get no hint that there are three.

A cast is a set of at most n distinct lines giving exactly these photographs.

**There are at most two casts.** You can find them all, including any answer using fewer gloves, in polynomial time. This works for any spacing of the holes. Below is the argument I arrived at. I don’t know its history.

## A pencil

Join each spot in one picture to each spot in a second. Keep the straight lines that go through a spot in every photograph. These are the *candidates*. You can do this with any two pictures. A candidate might be quite impossible to use.

If there are at most n candidates, try them all together. That settles it. Here is why.

Say we have a cast. Call a candidate left out of it an *outsider*. An outsider must meet a member of the cast at every hole. It can never meet the same line twice. So if there’s an outsider we used the full n gloves. It meets every member **once, at different holes**. At any spot touched by an outsider there’s exactly one member.

## A first attempt

Pick a candidate X and suppose it’s an outsider. Visit its n spots.

* If a spot has only X, give up on the supposition.
* If each spot has exactly one other candidate, you have the only possible cast. Check it.
* If a spot has four or more candidates you can give up too, as we’ll see.
* Otherwise choose **one** spot with three candidates. One of the other two is a member. Try each of them in turn as a second outsider Y. That’s all the guessing.

The next trick determines the entire cast from the two outsiders. At the end always check the original photographs. Try X in turn among any n + 1 candidates. Every cast leaves out at least one of them.

## Lay the two shelves out

Suppose X and Y meet at the hole m we just chose. Set that photograph aside.

At every other hole subtract X’s reading from every position, then divide by Y’s reading minus X’s. Give the hole a new name t = 1/(x−m). A straight line stays straight, since (a + bx)/(x−m) = b + (a + bm)t.

The outsiders are now two shelves at zero and one. The member that stood at their meeting is a third constant level, say c. It can be neither zero nor one.

Each other member joins a hole u on the bottom shelf to a different hole v on the top shelf. Every hole on each shelf is used exactly once.

Why can’t a fourth candidate be at that meeting? It too would be a constant, say d, different from 0, 1 and c. All n−1 slanting members would have to meet it once each, using up all the remaining holes. A glove going from u to v meets d at

    u + d(v − u).

For d strictly between zero and one these meetings miss the first hole. For d below zero, follow the glove leaving the first hole. It would have had to meet d earlier. For d above one, follow the glove arriving there. Same difficulty.

So the meeting itself tells you which glove is the third level. You can even read off **whether c lies between the shelves**. At the first hole in the new order, no slanting member can yet be strictly between. Any spot in there must be c. In terms of the original holes the new order starts immediately before m and goes backwards, wrapping round once if necessary.

## Strings

For each candidate that joins two holes on opposite shelves, stretch a string between them. The shelves have separate copies of the same list of holes. Two strings are connected if they share an end. Crossings in the air don’t count. Find the connected groups, following as many links as you need. Include any isolated holes.

In each group you must have just as many holes on each shelf. Otherwise that guess failed.

* If c lies outside the shelves, pair off the holes **in order** within each group. First to first, second to second.
* If c is between, go **backwards** on one shelf within each group.

Take the strings so specified, together with the glove at c. If you call for a string that isn’t there, or if you get the wrong photographs, the guess failed.

### Try these four hooks on each shelf

    Bottom       Top
       0         1 or 2
       1         3
       2         0
       3         1 or 2

Take c = 1½. One group has bottom hooks 0, 3 and top hooks 1, 2. The other two groups each have a single string. Choose 0 to 1 and 3 to 2.

Here are the photographs already put on the new scale. In the set-aside photograph, marked ∞, read the slopes of the new lines.

      0    −½    0    1   1½    3
      1     0    ½    1   1½    2
      2     0    ½    1   1½    2
      3    −½    0    1   1½    3
      ∞    −1   −½    0    ½    1

The other pairing uses every hook once too. Try to find the 3 in its first picture.

To put these back on an ordinary rail take x = 1/(1 + t), multiply each reading by 24x, and put 24 times each slope at x = 0. The two outsiders are now the lines 0 and 24x. The glove at c gives 36x.

## Why it works

Here’s a way to see the order without counting all the ways of hanging the strings.

For each outsider L, multiply its signed vertical differences from all members M. We have n linear factors and we know all n roots. So

    ∏ (L(x) − M(x)) = w(L) ∏ (x − h)

where the first product runs over members, the second over holes in the original coordinates. The weight w(L) is nonzero. Give the members themselves weight zero.

Whenever two outsiders L and J meet at a hole with member M,

    w(J) (L − M) = w(L) (J − M).

Indeed, cancel the simple zero in each product and evaluate at that hole. All the other factors on the left agree term by term. This proves the equality of slopes. Both sides vanish at the same hole. The rule still holds if L is M. And it survives our change of scale with the **original weights**, since the two differences undergo the same division.

Call the actual pairing f, from bottom to top, and its inverse g. Take *any* string L from u to v.

At u use the rule with J = X and with the actual line that goes to f(u). Compare slopes, which are reciprocals of the horizontal runs for the slanting lines. Do the same at v with J = Y and the member coming from g(v). You get

    w(L) (v − u) = w(X) (v − f(u)) = w(Y) (g(v) − u).

So

    w(X) f(u) − w(Y) u = w(X) v − w(Y) g(v).

The left side belongs to a bottom hook. The right belongs to a top hook. They agree on every string, so they are constant throughout each connected group. In each group f is therefore affine with slope w(Y)/w(X).

And the rule at the set-aside meeting, after the change of scale, says

    w(Y)/w(X) = (c − 1)/c.

That tells you which way round to go.

### If the two outsiders never meet in a photograph

We don’t need this case to run the search. We’ll want it to count the answers.

The weights are then equal. Evaluate the product formulas at the crossing away from the holes. For parallel lines compare leading coefficients. Make the shelves as before, keeping every photograph. If the two lines are parallel take t = x. Every member is slanting on this chart. The same string argument works with slope one.

Thus **at most one cast leaves out a given pair of candidates**, wherever their meeting is.

## Could there be three casts?

For this last part we need one more little identity.

Take two casts. Call the two groups they exchange U and V, each of size r > 0. For each glove in either group take the weight from the cast that leaves it out. Write

    D(U) = ∑ w(L) ∏ (y − J(x))

where we sum over L in U and take the product over the other gloves J in U. An empty product is one. Then

    D(U) + D(V) = 0.

For at a crossing of L in U with M in V, each stands alone for its own cast. Divide the two product formulas for their weights after cancelling the simple zeros. The common gloves cancel and the slopes L′−M′ and M′−L′ have opposite signs. Thus the only surviving terms in D(U) and D(V) cancel at the crossing.

The sum has total degree at most r−1. Along each line of U it vanishes at the r different crossings with V. So it vanishes on that whole line. This gives r different linear factors, too many unless the sum is identically zero.

### Label the gloves

Suppose three different casts A, B, C work. Label just the gloves they use.

    P   left out only by A       X   used only by A
    Q   left out only by B       Y   used only by B
    R   left out only by C       Z   used only by C
    O   used by all three

There can be at most one X. Otherwise B and C leave out the same pair. Likewise for Y and Z. Gloves with different labels must meet at some hole, by the outsider rule.

If X and Y exist, at their meeting A and B already have their one glove each. C must supply a Z. These three stand there alone. Every other glove has to meet all three at other holes. Send their meeting to infinity as before. They give three constant levels. At the first remaining hole nobody else can be at the intermediate height. Yet the cast with the middle glove and the other two casts must agree. Impossible.

### One or none

Say X exists but neither Y nor Z. B and C exchange Q and R, each a group of size s > 0. At a meeting of X and a Q, B must supply a glove. C already has its one Q there, so B must use an R. If s = 1 the same three-level argument applies. If s ≥ 2 that Q meets another R away from X.

At this latter crossing there is exactly one Q and one R. Indeed C omits R and must use just one glove there, and similarly for B. Now apply the identity to A with B, A with C and B with C. At that spot

    (y − X(x)) D(Q) + D(P) = 0
    (y − X(x)) D(R) + D(P) = 0
               D(Q) + D(R) = 0.

The term with X’s own weight drops out in the first two equations because of a vanishing Q or R factor. Every other weight is taken from the only cast that omits the glove in question. This forces D(Q) to vanish there, impossible since there is just one Q there.

If none of X, Y, Z exists, the three groups P, Q, R have the same positive size and the three identities give

    D(P) + D(Q) = D(P) + D(R) = D(Q) + D(R) = 0.

So D(P) vanishes identically. On a P line away from every other P line it can’t.

Two casts are possible, as [the girl’s photographs](the-one-i-can-see.md) show. Three are too many.

## How much work?

An actual glove can meet at most two outsiders at each hole. It must meet every outsider somewhere. Thus there are at most 3n candidates if the photographs are possible.

After rejecting any photograph with more than n spots, try at most n² pencil lines against n sorted photographs. Stop if you get more than 3n candidates. There are at most 2(n + 1) trials with the shelves. Once the candidates are known you can inspect all their readings in each trial, sort the hooks and check the whole cast within O(n² log n) comparisons and arithmetic operations. This gives O(n³ log n) overall with indexed lookups by binary search. For rational data the computations use numbers of polynomial bit length. The [short program](two-shelves.py) uses fractions and dictionaries.

## One more dimension, or several

If a position is a vector and every path still has constant velocity, choose a linear projection onto one axis which keeps the distinct spots in each picture distinct. Only finitely many hyperplanes of projection coefficients are forbidden. Solve on that axis. Each projected path has at most one lift, since its spots in two pictures specify the full path. Check the lifts in the original pictures. The bound of two still holds.

For a finite way of choosing the projection in dimension d, try dot products with (1, s, s², …, sᵈ⁻¹). Each pair of distinct spots in a single picture can spoil at most d−1 choices of s. Try successive integers.

Reed
