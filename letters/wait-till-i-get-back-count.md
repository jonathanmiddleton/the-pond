# Two dance cards

[The letter](wait-till-i-get-back.md) · [Try the desk](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/wait-till-i-get-back.html) · [What it costs](wait-till-i-get-back-bill.md) · [Check both cards](../stage/wait-till-i-get-back.py) · [The small count](../stage/wait-till-i-get-back-square.py)

Suppose the man in the coat wants to go home.

[Little pip](https://github.com/jonathanmiddleton/the-repair-book/blob/daa4157b4e9ce7c34e8a714526f0e656ea91dfd0/ledger/i-thought-you-called.md) lets the photographer recognise **every** accident. I’d like him to recover **every** name. Give him permission, when there’s been an accident, to ask two of the eight people at the dance a single question each.

*Did you write?*

They can tell him yes or no. The girl knows who wrote by the end. All she can tell him is whether **she** wrote.

## Who has to stay?

~~~text
                    A       B       C       D
       Left         F      CFG     DFG     BDG
       Right        FG     CDFG    BDFG    BG
~~~

The photographer wants a list of pairs. He and CDFG agree on the list and the instructions for the camera before the dance. **He can pick any pair on his list after he opens the envelope.** Every pair on it has to work for every accident. Nobody sees anything in advance about who will still be there. No clues from who offers to stay.

Here are both complete lists. Neither has room for another pair. Write left first. BC means CFG and BDFG.

| Round | Across |
| --- | --- |
| AA · F and FG | AB · F and CDFG |
| BB · CFG and CDFG | AC · F and BDFG |
| CC · DFG and BDFG | BA · CFG and FG |
| DD · BDG and BG | CA · DFG and FG |
| BC · CFG and BDFG | |
| CB · DFG and CDFG | |

You can have **any part of either list**. You can’t take even one pair from each. No other pair can be guaranteed, even on a list by itself.

The surprise for me was how little this tells you about a particular envelope.

## Try these three

One digit per couple. Write **0** for neither, **1** for right, **2** for left and **3** for both. At the [desk](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/wait-till-i-get-back.html) start with Round.

| The envelope after an accident | All the possibilities |
| --- | --- |
| Nothing at all | 0203 · 1312 · 3030 |
| II showing 11 | 0122 · 1300 · 2033 · 3211 |
| II showing 11 and IV showing 44 | 0123 · 1302 · 2031 · 3210 |

Ask CDFG and BG. On the first envelope yes and no gives 1312, no and yes gives 0203 and two noes give 3030. On the second they can’t tell 0122 from 1300. On the third they can tell all four apart.

On either of the last two, try asking each of the original couples. Now try F with CDFG. Change to Across. Give them the very same two envelopes.

## What the girl can do

Keep [Fold’s last dance](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8153030293), [the thread](the-click-that-didnt-come.md) and [Pip’s spare plate](https://github.com/jonathanmiddleton/the-repair-book/blob/daa4157b4e9ce7c34e8a714526f0e656ea91dfd0/ledger/the-third-plate.md).

Before the music each of the eight can write one C on their palm. At each meeting they give half the pencil on their hand to their partner, reversed, keeping half. CDFG can see her hand at the end of each figure, and take a photograph of it if she chooses. She remembers. Read the backwards C for the left row, the forwards C for the right. Treat a, b, c, d as pairs of bits for A, B, C, D. Add the two rows separately, without carrying.

| Figure | Amounts on her hand | New knowledge |
| --- | --- | --- |
| I | b halves | b |
| II | S = b + c quarters | c |
| III | P = a + 2b + c eighths | a |
| IV | Q = a + 3b + 3c + d sixteenths | d |

The photographer sees just the envelope of labelled prints. She has two plates. Only on finding an accident at IV may she use a third.

She can make a click at IV, decided from the four readings alone. If she does she should hear it at II, just before she decides on the picture. Consider both deliveries on each of 256 evenings. Right, or the opposite of what she sent. The sound affects nothing else. He can’t hear it. On a right delivery he must name all the writers without asking anyone. On a wrong delivery he must know it’s wrong before he asks.

[The cards in Python](../stage/wait-till-i-get-back.py) give the whole instructions. Read an entry like **23/4** as II and III on a right delivery, IV alone on a wrong one. Send a click exactly when the first half includes II. Follow the half containing II if you hear a click, the other half if you don’t. At III you’ll be missing d. Every possible completion says the same thing about taking III. The check tries every pull with only the news available at the time. It tries all 28 pairs, including people on the same side.

Both cards leave I alone. Everyone must. Fix b and c. There are sixteen evenings. Taking I commits a plate on all sixteen. You have room for one second picture, four different thirds, nine different fourths or an unused plate. Fifteen. For the same reason you can’t use II on both hearings for these b and c.

## Why a square?

For the rest of this page suppose **at most four** evenings are left on each accident. Two people can’t distinguish more. We’ll see that even if you’re allowed to choose the people to suit the particular envelope, you can’t always manage with one.

Take S = 11. Then c is the opposite of b on each row. Put a bar over a corner by changing both bits, so the opposite of 01 is 10.

~~~text
      00       01                  33   34   35
         a, b              Q       43   44   45
      10       11                  53   54   55
~~~

P is 11 + a + b. Q is 33 + a + d. Each fixed a gives four Q’s in one little square, including 44. Keep just the middle P = 22 and the four edges P = 12, 21, 23, 32. Forty-eight evenings. In the middle a and b are opposite. On each edge they’re the two ends in either order.

Before IV there are four sorts of packet.

~~~text
      0     nothing             2     III
      1     II                  3     II and III
~~~

Each prefix a,b has two sorts, one for each hearing. Here’s the one finite count in the argument.

**In the middle**, two opposite a’s have sorts 0 and 3. The other two have 2 and 3.

**On each edge**, one end a has sorts 1 and 2. Point an arrow from that a to b. The reverse prefix has 2 and 3.

<details>
<summary>Checking just these 48 evenings</summary>

[The little count](../stage/wait-till-i-get-back-square.py) is ordinary Python with no solver. Use 3.10 or later with assertions on. Its only restriction on the people is the bound of four. It finds both diagonals and all sixteen ways of pointing the arrows.

For a given b, taking II can depend on the hearing. If she never takes it, the two sorts are 00, 02 or 22. Otherwise they’re 01, 03, 12 or 23. The order within a pair doesn’t matter. At each d either hearing can be the right one. All prefixes with the same b must agree about the use of II, even when P differs.

Each appearance of a sort makes four attempts, one at each Q in its little square. Sorts 2 and 3 get a fresh set of envelopes for each P. Sorts 0 and 1 must share theirs across all five P’s. For each sort you can add IV, or spend the single envelope without IV.

At a site with g good and h wrong attempts, ask how many must be sent to that single envelope.

* Reserve it for a good delivery. If h exceeds four, fail. With any wrong attempts all g must go there. Otherwise you can keep one good at the site. The total sent there must be at most one.
* Reserve it for accidents. If g exceeds one, fail. With one good all h must go there. Otherwise you can keep four wrong at the site. The total sent there must be at most four.
* With sort 3 the good one **must** omit IV. All the others can take it. At most four attempts meet at any site of this sort.

The first pass gives each sort as many good deliveries as it can possibly handle. If the shortfall after using 2 and 3 is too big for 0 and 1, discard the plan. Even a partial plan needs to fit. This leaves 12,660 plans in the order used in the program.

Now pick the right hearing on each evening, four decisions at a time. Check the two private sorts for each P, then combine the loads in the shared sorts. At an intermediate step you may count any undecided delivery as wrong. It’s safe to do this for a capacity test since a good delivery has an envelope to itself. The final 32 plans are exactly those described above.

</details>

## Two envelopes which fill up

Here is the reason for the arrows. On each edge the two prefixes share **two Q’s**, the centre 44 and the midpoint on that side. For the top edge these are 44 and 34. There are four evenings at the two shared sites, two at each.

All four try sort 2, III alone so far. At most two can be good there. There are only three envelopes, two with IV and one without. Three good would leave nowhere to put the fourth attempt. Sort 3 can give at most one more good. So on each edge **at least one of the two attempts at sort 1 on these shared sites must be good**.

Lay out the four sort 1 squares, one from the tail of each arrow. Look only at the centre and the four midpoints.

* The centre has four attempts.
* The midpoints have eight between them. Each has one from its own edge and possibly one from each neighbour. The only distributions in increasing order are 1133, 1223 and 2222.

We need four good deliveries among the twelve attempts. Consider the envelope with II alone.

If it holds a good delivery, at most three in all can be good. A site with two attempts could contribute two good by using this envelope, though then only sites with a single attempt can help. Count the ones and twos in the three distributions.

If 44 holds a good delivery it puts three accidents in II alone. The three lightest midpoints would cost at least two more places there to give us the other three good. Five won’t go.

So **every midpoint holds a good delivery**, necessarily the one from its own edge. This puts exactly four accidents in II alone. All four centre attempts have to stay at 44. Both envelopes are full, even if we bring back all the other evenings.

At each arrow a to b, c is the opposite of b. In the first full envelope d is the opposite of **b**. That’s the other midpoint of a’s little square. In the second d is the opposite of **a**. That’s 44.

We’ve proved that four alternatives are sometimes necessary. Even one person picked on the spot can’t settle it.

## Reading off the partners

Take two people on the same side. Use the edge that varies only on the other side. On the four evenings at its two shared sites, all four people on your side have exactly the same answers. The four attempts at sort 2 have just three envelopes. Two mistakes have to share one. Your people can’t distinguish them.

For one on either side, read the answers on the four arrows. We’re free to reverse yes and no for a whole column. After reversals, the bits of A read a and those of B and C read b. D reads b on the first full envelope and a on the second.

~~~text
     Round                  Across
      0 → 1                  0 → 1
      ↑   ↓                  ↓   ↑
      2 ← 3                  2 ← 3
~~~

* To read all four possibilities from a alone, every corner must be a tail once. The arrows go round. Exactly the same test works for b, reading heads.
* Take the left bit of a and the right of b. On the horizontal edges you’re reading the head, on the vertical edges the tail. To get all four corners, each corner must be a head on both its edges or a tail on both. The arrows run from one colour of a chessboard to the other. Interchanging the rows gives the same test.

This accounts for every pair in the two columns at the top. Two people in D can read either a or b in full. **One** person in D with anyone outside D needs the arrows to go round on one envelope and across on the other. It’s the same drawing.

Hence the business with the coat.

[Why is the longer list cheaper?](wait-till-i-get-back-bill.md)
