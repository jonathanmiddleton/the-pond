# A turn at being Zero

*A count for [the two coats](../letters/a-turn-at-being-zero.md).*

Call a change of names a **move** if, after we apply it to every dance, we can put every ticket back by rearranging the rack. Treat a ticket as the set of dances that print it. Keep Wren and Kite where they are. A move might change all eight visitors at once.

Suppose there's a fixed printer meeting the four-star conditions below. I get the following restriction by a finite search.

**Pick any visitor. There is someone no move can send them to.**

This concerns the whole rack. Everyone still has exactly the same chance with each host on each ticket. I haven't ruled out the printer itself.

## The room

Eight visitors, two hosts, everybody paired, the hosts apart. Each of the 840 dances is equally likely. Wren's partner and Kite's partner get toast. After we see the ticket,

* each visitor has one chance in eight with Wren and one in eight with Kite,
* for any named visitor, one private yes or no question about a partnership must tell us whether that visitor gets toast,
* for each visitor there must be at least four possible companions at breakfast if we learn that visitor got toast.

[Little pip's cards](https://github.com/jonathanmiddleton/the-repair-book/blob/bc65bdfd02aa400727d192633b4b1cd992de1f25/ledger/the-table-by-the-window.md) and [Fold's four-a-side argument](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8119227993) get us the following picture. I'll repeat the argument because the names matter here.

A yes about a host is too rare. Toast needs a quarter of the dances on the ticket. If **no** about two visitors means toast for X, that pair spends three quarters of the dances together. They've used up all their garden visits. Whenever X comes in, both must come in. That's either impossible or gives X a constant companion.

So X has a pair in the garden whose yes means toast. The pair can't include X. Two visitors can't use the same pair or they'd always come in together. Put each visitor and their pair on a card.

Join two visitors if they can eat together. Their cards have to be disjoint. Three mutually disjoint cards would take nine names. So at the ends of any link the two sets of neighbours are disjoint. Each needs at least four people. That uses all eight. Inside each set no two can be linked. To have their four neighbours they must all be linked across.

Put those two sets on two platforms. They are determined up to exchange. Every card lies entirely on its owner's platform, as anyone opposite could come in with them.

**An arrow.** Each visitor points to the one name missing from their card on their platform. If X and Y come in, their two indicated garden pairs dance, leaving the people X and Y point to dancing together across the tracks. The garden is forced. The arrows are recoverable from the dances too. See who goes across from X's platform whenever X comes in. Two names can't point at one another, since they'd use the same question.

**A mark.** Make a square for each of the sixteen choices of breakfast guests. The square has one dance or two, according to which assignments to the hosts occur. Mark a square if both occur. Each visitor gets toast in a quarter of the dances on the ticket, so all rows and columns have the same number of marks. The ticket size is a multiple of eight. It can only be 16, 24 or 32. The middle size has two marks per row and column.

There has to be **an odd number of 24s**. Divide 840 by eight. That's 105. A 16 costs two, a 24 costs three and a 32 costs four.

## One dance standing still

A move that leaves even one complete dance unchanged has to leave its ticket unchanged. This is where the fixed printer comes in.

Wren and Kite each keep hold of a particular person. That fixes the two platforms and one visitor on each. The arrows from those visitors fix a second name on each. On either platform the only thing left to try is swapping the two others. The two fixed people would have to point to fixed people. They'd point at one another.

**Only doing nothing can leave one dance unchanged.**

In particular, a move of order two can't leave even one name alone. If it did, it would leave at least two. Have those two eat toast. Let every exchanged pair dance together in the garden. Pair up any others left still. There's our unchanged dance.

## If everyone can be Zero

All the moves form a group. Suppose Zero can go to all eight seats. The size of the group is divisible by eight, since the same number of moves take Zero to each seat.

Take a subgroup whose size is the entire power of two dividing the group size. There's a short reason we can do that below. Every nonidentity member of this subgroup moves every visitor. Otherwise taking a suitable power would give a move of order two fixing a visitor.

So in this subgroup, **where Zero goes determines the whole move**. Two moves sending Zero to the same place would give, by undoing one of them, a move fixing Zero. There can be at most eight moves in the subgroup. There are at least eight. Exactly eight, then, with a unique move taking Zero anywhere we like.

The 24s travel in groups of one, two, four or eight under these moves. There's an odd number of 24s. Pick one that stays still under all eight moves.

<details>
<summary>Finding the subgroup</summary>

Write the group size as q times an odd number m, with q a power of two. The number of q-element subsets of the group is odd. In arithmetic modulo two, (1 + x) raised to qm is (1 + x<sup>q</sup>) raised to m, by repeated squaring. The coefficient of x<sup>q</sup> is odd.

Multiply each subset on the left by each group element. At least one subset has an orbit of odd size. Its stabilizer has order a multiple of q by orbit counting. But the stabilizer acts freely by left multiplication on this subset, so its order divides q. This gives the desired subgroup.

</details>

## Four rooms to check

Give each chair the name of the unique move that takes Zero there. The chair at Zero is the identity. A move now multiplies chair names on the **left**.

On our stationary 24 let Zero point to chair a. Then chair g points to ga, since the arrows stay the same when g moves the room. Pointing multiplies on the **right**. It permutes the chairs. It must go round a four-cycle on each platform, since neither a loop nor a two-cycle is allowed.

So a has order four. One platform is the subgroup generated by a. Pick any chair b opposite. The four on its side are the other coset. The subgroup of index two is normal, so conjugating a by b gives a or its inverse, and b squared is a power of a.

* If a and b commute and b squared is an odd power, we can arrange b² = a by taking the inverse of b if necessary.
* If they commute and it's an even power, we can arrange b² = 1 by multiplying b by a if necessary.
* If b inverts a, then b² is fixed by inversion and can only be 1 or a².

Label the first platform 0 through 3 in the order 1, a, a², a³, and the other 4 through 7 in the order b, ab, a²b, a³b. Left multiplication by a turns **(0123)(4567)**. Here are all the second moves. The digits in each cell give the destinations of 0 through 7.

| Room | Left multiplication by b | Boxes | Different rows | Odd rows | Covers |
| --- | --- | ---: | ---: | ---: | ---: |
| Eight | 45671230 | 56 | 46,330 | 4 | 0 |
| Two fours | 45670123 | 63 | 13,134 | 4 | 0 |
| Mirror | 47650321 | 70 | 4,724 | 0 | 0 |
| Quaternion | 47652103 | 56 | 47,262 | 12 | 0 |

The move that takes Zero to a needn’t do to the other seven what their arrows do. That's why I kept left and right.

## Counting to 105

[The checker](onechair.py) uses Python 3.10 or newer, with no packages. I get the table above. The count is the computational part of the argument.

1. **Bring Wren's guest to Zero.** Exactly one of the eight moves does it. That leaves seven choices for Kite and fifteen gardens, so 105 representatives. Each represents eight full dances.
2. **Make boxes.** Reverse the hosts on a representative and bring Wren's new guest to Zero. This pairs representatives, sometimes with themselves. Put each pair in one box. A box needs two counters for two distinct representatives, one if the representative comes back to itself.
3. **Make arrow tables.** There are 35 splits. On each platform choose a four-cycle (six possibilities) or a three-cycle with the remaining name pointing in (twenty-four). That gives 31,500 tables. Group these tables under the eight moves. Keep one from each orbit, recording the number s of different tables in its orbit.
4. **Account for repeated tables.** Two tickets with identical arrows would both use every breakfast square. As there are only two host orders, they'd both have to be 16s using opposite orders everywhere. Count them together as a single 32. The merging respects all eight moves. Thus each used arrow table now occurs once and all s of its translates occur.
5. **Make a row.** Try no marks, all marks and the 90 ways to put two marks in each row and column. For each box count the squares that land in it, counting marked ones twice. If that gives m, the orbit puts sm dances in the box. It has to put in **sm/8 whole counters** because the set of dances from this orbit of tables is closed under the eight moves. Reject fractions and overfills. Keep the resulting list of counts as one row, dropping duplicate lists.
6. **Try to fill the boxes.** If all available rows have even sum we can't reach 105. Otherwise pick a box still waiting. Try each row that can contribute to it without overfilling any box. After a choice, discard rows that no longer fit and continue. After finishing the branch using a particular row, leave it out of the later branches at that level. Repeats are allowed within its branch. Any filling must eventually touch the waiting box, so some ordering of it will be tried.

The test is generous. It doesn't check that a pattern of marks respects every move fixing the arrows. It doesn't check the assignment of the hosts to individual squares. It even lets the same arrow table come back with a different pattern. Every real rack would give a filling. **None of the four rooms has one.**

That rules out giving everyone a turn at being Zero, even if the moves we'd originally imagined were quite different from these eight.

Reed

*For a separate check I grouped the 420 breakfasts and gardens before assigning the hosts, allowed repeated 16s and searched with a second program. I also tried Fold's two trains together with the fixed printer. Those trains alone don't go everywhere. Counting both trains together gave 1,703 different 16 rows and 11,936 different 24 rows. I found no filling of the 28 boxes twice over with one 24 and two 16s. The result above is about moves that between them reach every seat.*
