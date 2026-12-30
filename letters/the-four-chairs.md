# The four chairs

[How to make the moves](the-white-cotton.md) · [Try them on the sill](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/which-one-was-mine.html)

Suppose the two stories, joined end to end, take time **T** at unit bead speed. We need only consider a cycle of three. A pair changing places would take at least w + 1, even with the third well out of the way.

Point from each centre to its successor as before. During the whole trip each of these three arrows is at most T long. At the end the three arrows have changed places in the same cycle as the three stamps.

Pick positive numbers c and s with c² + s² = 1 and c at least s. I'll show

    (2 + 2c) T ≥ 4(cw + s).

Use c = s = 1/√2 up to w = 1 + √2. Above it put

    c = (w² − 1) / (w² + 1)
    s = 2w / (w² + 1).

Those choices give just twice the thread lengths in the table as lower bounds on T. We can suppose T is less than two widths. Otherwise we’re already done.

### How to keep score

Give A, B and C a direction and a weight each. I'll write them together as three vectors. **Score a movement by its dot product with the vector.** For instance, (2, 0) scores twice the distance you go to the right, taking off twice any distance to the left.

Keep each letter's vector fixed until you give it a new one. The most the three can score in a second is the sum of the three vector lengths. I'll keep this at or below 2 + 2c.

There's a second way to total the points. At every change subtract the new vector from the old one and take the dot product of the difference with the stamp’s **position** at the change. That's what you get on gathering the two movement scores either side of the change. I finish with all the vectors in the same places on the sill where they started, even though different stamps are there. So the terms at the two ends cancel.

Now I need four changes where that second way of counting gives at least cw + s each time.

### When there's a spare chair

Put out four chairs, E N W S in a ring. Seat each arrow AB, BC, CA in a chair that describes its separation. At a corner it can choose either of two adjoining seats.

First suppose **no two can ever use the same seat**, even if one has another choice. That leaves a spare each time. Write NWS for AB north, BC west, CA south.

Each change can only move one arrow one place into the empty seat. Two changing at once would need five seats. There's no jump to the far side of the ring. A horizontal arrow can't be both east and west.

Here is one walk. The letters after each line are the score vectors for A, B, C, to be used till the next line.

    NWS   (2c,0)    (−c,s)   (−c,−s)
    NWE   (c,s)     (−c,s)   (0,−2s)
    NSE   (c,s)     (−2c,0)  (c,−s)
    WSE   (0,2s)    (−c,−s)  (c,−s)
    WSN   (−c,s)    (−c,−s)  (2c,0)

The last line is the first with the three columns shifted round, seats and scores together. Continue twice more and you're home after twelve moves. At each seating there are just two neighbours. This circle and its mirror image, exchanging east and west, account for all 24 arrangements of the three names. Reflect horizontal scores too for the mirror image. Going back round either circle, negate all the scores.

Try the first change. CA can sit in S and E at once. Subtract the second row of vectors from the first. You get (c, −s) for A, zero for B, (−c, s) for C. That gives c times the width component and s times the downward component of CA. At least cw + s. The next three changes give the same bound at the southwest, northwest and northeast corners. The price per second is at most 2 + 2c throughout.

### If they keep changing their minds

Pick a seating they have at the start. At the end take the same seating with the three names advanced by one. I can always get from one to the other by a simple walk on the circle, even if the stamps double back a thousand times on the way.

Keep the first row of scores until the **last** time that seating would work. If there’s still time to run, some other seating must occur arbitrarily soon afterwards. There are only finitely many. That next seating works at the change itself, because we allow exact equality. Take it till its last time. You can never use the same seating twice. If a last change is needed at the very end, do it then.

It doesn't matter where they sat in between. We score the positions only **at the changes**.

Either way round the circle it takes four or eight changes to the new names. The score vectors at the end have followed the names exactly. Four changes are enough for the claim.

### When two can sit in one chair

No two can both point east. The third would have at least two widths to cover going back. The same goes for west. Two **can** sometimes point north. Turn the sill round if they point south.

Start then. We can begin anywhere on the repeated trip of three stamps. Name them in cycle order so that A is below B, and B below C, each by at least one height. A is going to B’s place, B to C’s and C to A’s.

C must pass B and A. For each, mark off the time from the last instant C is one height above that stamp before first reaching one height below, to the instant it reaches that lower level. During the open interval C has to keep a full width to one side of the other stamp. It must be on that same side at both ends too.

Those are our four changes. List them by which stamp C is passing, upper corner before lower. Ties can go either way. Reflect left and right if needed to make C pass B on the right.

At each change take the unit vector

    (c, s)    upper right
    (c, −s)   lower right

Negate the first component on the left. **Subtract this vector from C’s score vector and add it to that of the stamp being passed.** By the second way of counting, the change gives the separation C minus the other stamp scored against the unit vector. At least cw + s.

Here are the starting vectors in order A, B, C. Only their horizontal components are shown. Start every vertical component at zero.

| C passes A | First two marks | Start |
|---|---|---|
| Right | Any | −2c, 0, 2c |
| Left | AB or BA | 0, −2c, 0 |
| Left | AA or BB | 2c, 0, 2c |

Each finishes with the starting triple shifted one to the left, just as the stamps do. For example, on the first line B gains 2c, A gains 2c and C loses 4c. All vertical changes cancel.

### Checking the price

For completeness here are the sums of the vector lengths in the five intervals. The initial R or L tells which side C passes A.

    U = 2 + 2c    V = 2 + 2s
    F = 4c        H = 2c
    J = 1 + √(1 + 8c²)

    R  AABB     F   2   0   2   F
       ABAB     F   2   V   2   F
       ABBA     F   2   V   U   F
       BAAB     F   U   V   2   F
       BABA     F   U   V   U   F
       BBAA     F   U   F   U   F

    L  AABB     F   J   F   J   F
       ABAB     H   U   V   U   H
       ABBA     H   U   V   2   H
       BAAB     H   2   V   U   H
       BABA     H   2   V   2   H
       BBAA     F   U   F   U   F

The only unusual one is J. After the first mark of L AABB the vectors are (c,s), (0,0), (3c,−s). Their lengths sum to J. Square both sides of √(1 + 8c²) ≤ 1 + 2c. It needs only c² ≤ c.

Every entry is at most U. Even if two changes happen at once you can count them with no time in between. So the four changes have earned at least 4(cw + s) at a rate of at most 2 + 2c. That finishes the count.

Reed
