# The empty envelope

[The letter](wait-till-i-get-back.md) · [The two cards and the square](wait-till-i-get-back-count.md) · [Check the instructions](../stage/wait-till-i-get-back.py)

The photographer has the choice of six pairs of people to consult, or four. More choice costs less.

| If he wants the whole of | Clicks | Uses of the spare |
| --- | ---: | ---: |
| Round | 15 | 119 |
| Across | 16 | 132 |

These are separate minima, attained together. Count one right and one wrong delivery on every list of writers. Count each list just once for sending. Count the spare when the wrong delivery needs three pictures. She uses it at most once on an evening.

I’m asking for all the names back, with a free choice of any pair on that card. [Pip’s different question](https://github.com/jonathanmiddleton/the-repair-book/blob/daa4157b4e9ce7c34e8a714526f0e656ea91dfd0/ledger/the-girls-card.md) costs as few as nine spares. He needs to know there’s been an accident. We can make him pay a great deal for the next line in his book.

## Divide the bill nine ways

Start from [the square](wait-till-i-get-back-count.md). This page uses the result of the count on 48 evenings there. The arithmetic below needs no further search.

Group the evenings by the two numbers S in the second photograph, taken or untaken. No charge for sharing the other groups’ resources at first.

~~~text
           00    01    02
           10    11    12
           20    21    22

        four corners     16 each
        four sides       32 each
        one middle       64
~~~

We’ll keep calling the packets before IV **0** for nothing, **1** for II, **2** for III and **3** for II with III. A prefix fixes a,b,c and has four continuations d. Call each appearance of a packet on a prefix a square. The four possible Q’s are 3S + a + d. Subtract 3S and they’re a little square of four sites in the same three by three grid, with a at its top left. Every square covers the centre. Neighbours overlap twice, opposites once.

Two facts about either full card are worth keeping.

1. A square of sort 3 costs at least three spares. All four attempts have II and III. Omitting IV twice would put two evenings with the same a,b,c under the same heading. Both cards have a pair who can’t tell them apart.
2. Within the same b,c you can’t put two neighbouring a’s in sort 0. At the two overlaps, four attempts have only three envelopes, two IV’s and one blank. Some two share, though there’s a pair on the card who give identical answers on all four. On Round ask BB. On Across ask the person in A whose bit is constant and the person in B on the other side. The same argument holds for sort 1, adding II to everything.

In particular, **exactly one hearing takes II** for each b,c. We ruled out both on the previous page. With neither, on each prefix the two packets must be 0 and 2. Two identical sorts would need eight separate envelopes on that prefix with only five available. Four squares of sort 0 for this b,c would include neighbours.

## The four corners

Here b,c are fixed by S. Among the four squares taking II, at most two have sort 1, by the neighbour rule. The others cost at least six spares together. No clicks are needed.

## The middle

On the previous page we set aside four prefixes a=b. Put them back. Trying sort 1 would need either II alone or II with the central IV for one of the four continuations. Both envelopes are full. So each of these prefixes has sort 3, costing at least twelve spares in all.

On each arrow of the previous page there’s a sort 1 square at the tail and a sort 3 at the other end. On the four evenings at the two shared sites we had exactly one good delivery with sort 1. Two at most with sort 2. So sort 3 gets one good, just one, and costs three spares. Four edges cost twelve more.

Both prefixes of every edge have at least one right delivery taking II and at least one leaving it. Whichever way round the girl has arranged the click, she must send it at least once per prefix. **Eight clicks.**

Now take P = 22. Four sort 3 squares, all with the same II and III. Of sixteen attempts, at most four can omit IV, since there’s only one envelope for them. Twelve more spares.

And here is the catch. Two opposite prefixes also have sort 0. At their overlap each has just IV or the empty envelope. At least one must be good, since sort 3 can take at most one good delivery. **The middle must use the empty envelope.**

* If the empty envelope is good, nobody else can have it. We have a lower bound of **8 clicks and 36 spares**.
* If it carries an accident, at least one of those two central attempts has to be wrong. Its sort 3 is good. That uses up II with III, so the sixteen attempts now cost fifteen spares. On that prefix just one of the four continuations takes II on a right delivery. Charge at least one more click. **9 clicks and 39 spares.**

In this second case at least one accident in the empty envelope comes from **P = 22**, with a and b opposite and c equal to a. We need only this one witness, whatever else might share the envelope.

## The four sides

Call the row with sum one the moving row. On the other row b and c are fixed. The moving b has two possibilities. There are eight prefixes. Two values of P have two prefixes each, interchanging the moving a and b. For each of those two P’s the little squares overlap twice.

### Clicks

With at most one click to spend on this side, silence must mean leave II. Taking II on silence for any b,c would commit at least fifteen right deliveries to II, with only fourteen envelopes available.

For each double P at least one prefix must then have sort 0. Otherwise both have sort 2 on silence. The two shared sites give four attempts with just three envelopes. Even three good would crowd out the fourth attempt.

So two sort 0 squares meet at the centre. The middle has claimed the empty envelope. With no access to it, one click won’t do. With access to it for accidents only, a single click has to go on one of these two prefixes and the resulting accident has to spend the empty envelope. A third sort 0 square would require a second click.

Thus a side costs **at least two clicks**, except that it may get down to **one** by putting an accident with a and b different on the moving row in the empty envelope.

### Spares on Across

There can be at most two squares of sort 1. If two have the same moving a, the pair consisting of that person in A and the fixed person in B give the same answers. Those two squares overlap at least twice, with just three envelopes at two overlaps. So each value of the moving a can occur only once in sort 1. That leaves at least six squares of sort 3. **Eighteen spares.**

### Spares on Round

Three or fewer squares of sort 1 leave five or more of sort 3. **Fifteen spares.**

The only economy left is four squares of sort 1. Two for each b, diagonally opposite by the neighbour rule. The two diagonals have to be different. Two copies of the same square would collide beyond repair for AA.

At the centre of these four squares there’s room for two attempts in II alone and two in II with IV, one of each b in each, by BB. So all four are accidents.

For one double P **both** prefixes take sort 1 when they take II. For the other both take sort 3. To see this, pick a bit for the fixed row of a. The two diagonals give opposite moving a’s on it, one for each moving b. On one choice of fixed bit these a’s agree with their b’s and on the other they differ. In the latter case the two prefixes give the same P. On the remaining fixed bit, the two prefixes that give a double P are precisely the ones left out of sort 1.

Each double P needs at least one square of sort 0.

* With two sort 3’s this is the familiar count at the two overlaps. Sort 2 can carry at most two good deliveries there, sort 3 at most one.
* With two sort 1’s suppose both other squares are sort 2. Both central sort 2 attempts must be good. They use III alone and III with the central IV. At the second overlap both sort 2 attempts must now use the same envelope, hence both are wrong. But their two sort 1’s can’t both be good there. II alone is occupied.

The sort 0 paired with a sort 1 must be good at the centre. So the other double P has to put an accident in the empty envelope. Its sort 3 is good, using up the only omission of IV between **two** sort 3 squares. Seven spares for those and six for the other two. The side can get down to **thirteen** only with the help of the empty envelope.

## Who can share?

Take an accident from the middle in the empty envelope, on P = 22 as above.

On Round, sides with different moving rows can’t both use it. On each row one of B or C on the moving side matches the fixed bit of the other. Asking those two people fails. At most two sides can share with the middle.

On Across, a side sharing with the middle must differ from the middle in **both** bits of a. On either row choose B or C on the other row to give a match. This is possible because the middle offers both values there and the side offers at least one common value. If that bit of a also matched, an agreed pair would fail.

So all sharing sides have the same a. Two with different moving rows would again have a matching B or C on some row. And if two opposite sides each paid just one click, both their moving b’s would be opposite the same moving a. They too would match. At most one side can get the click discount on Across.

## Add it up

| Card | Empty envelope | Clicks at least | Spares at least |
| --- | --- | ---: | ---: |
| Round | Good | 8 + 4×2 = 16 | 24 + 36 + 4×15 = 120 |
| Round | Accident | 9 + 2×1 + 2×2 = 15 | 24 + 39 + 2×13 + 2×15 = 119 |
| Across | Good | 8 + 4×2 = 16 | 24 + 36 + 4×18 = 132 |
| Across | Accident | 9 + 1 + 3×2 = 16 | 24 + 39 + 4×18 = 135 |

The [two cards](../stage/wait-till-i-get-back.py) attain the lower figures. On Round the empty envelope belongs to 3030 in the middle, 0203 and 1312 on opposite sides. The photographer can let the man in the coat go.

There’s an extra arrangement in the check. Pay 16 and 132 even on Round. Now the two cards have exactly the same sixteen occasions to send. She can take II on the same news. If you’ve arranged for a public choice of card, independent of the writers, you can defer that choice until just before III.
