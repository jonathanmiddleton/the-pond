# The round without a timetable

[Who goes next?](who-goes-next.md) · [The order books](two-mistakes-running-bill.md) · [The tickets](../stage/who-goes-next.pdf) · [The check](../stage/who-goes-next.py)

If you want to try the question in the letter, you can do it without knowing the rules at the dairy. Skip down to [The first door](#the-first-door).

## The five doors

The postman calls on one person at a time. He may go back to the same door as often as he likes. In an endless round every door must get infinitely many calls. Going in and changing nothing counts as a call.

Everyone answers by a fixed rule. Cover your own square. You see the other four. Tuesday and Wednesday may each look at their own two written orders as well. No other news or memory. Only your own square can change.

We want one and only one card on which all five are satisfied, for every set of orders. The postman has to get there in any such round, starting anywhere we’ve promised he can. The clerk gets just the final five dots to read the boy’s name and the choice of ink or pencil.

Black is 1. Here’s his little street map. The letters stand for **whole cards**, five counters in weekday order. You can keep the map on the wall.

~~~text
     A  10000     B  10010     C  10100     D  10110     E  10111     F  11110

     G  00110     H  01110     I  01100     J  01000     K  00000     L  00001

     M  00011     N  01011     O  11011     P  11001     Q  11101     R  10101
~~~

You’ve got your thumb over your answer. There are two cards you might be looking at. Find them on the map.

* Neither there? Put white.
* Just one? Make that one. One exception for Tuesday. If the one you can see is J, M or Q and your two orders agreed, make the missing one.
* Both there? Find the pair below. Put down the counter that makes the card at the right end, unless the line tells you to take the left.

~~~text
       AB    AC    BD    CD    ED    HI    IJ    KL    LM    NO    OP    PQ    RE    RC
       AK    DG    FH          Take the left if Tuesday agreed.

       DF     Take the left if the stairs wrote Later on Wednesday.
       GH     Take the left on LL.
       JK     Take the left on TT.
       MN     Take the left on TL.
       QR     Take the left on LT.
~~~

T for *Today*, L for *Later*, milkman first. Those last five pairs are all Wednesday’s. Nobody else needs to know what’s in those books.

## Where we finish

~~~text
                                      Wednesday
                          TT          LL          LT          TL

   Tuesday agreed     F  Sixteen  D  Fourteen  F  Sixteen  D  Fourteen
   Tuesday split      J  Fourteen G  Sixteen   Q  Fourteen M  Sixteen
~~~

Use ink on Q and M. Everything else in pencil. [That earns the full 296.](two-mistakes-running-bill.md)

Look at the three exceptions again. J, M and Q might be quite comfortable when Tuesday agreed. We need Tuesday to refuse to sit down at those three. She never has to make any of those refusals on a run beginning anywhere in the first row.

## Where we begin

The cards **A through F** all work as beginnings, on every set of new orders.

Here’s one way to follow the route. When Tuesday agreed, A runs to B or C. Either way we go on to D. E goes straight to D. Between D and F the stairs have the last word. We can’t get out of that first row.

When Tuesday split, watch the long way round.

~~~text
    D     G     H     I     J     K     L     M     N     O     P     Q     R
~~~

There are four gates. G can hold you on LL, J on TT, M on TL, Q on LT. At R you can go home by C or E to D. There are short cuts at the two ends and a way in through A and K. Try starting at F with LL. You can go straight through D to G or you can take fourteen changes to get there.

[The check](../stage/who-goes-next.py) tries all 32 cards for each set of orders. There’s exactly one finish. Starting from the first row, no path of actual changes can come back on itself. Fourteen changes at most. You could spend all afternoon calling at the wrong door between changes.

The two women can get us back to that first row without reading any books and without losing which finish we had.

~~~text
      J → A     M → B     G → C     D → D     F → E     Q → F
~~~

The [fold](who-goes-next.md) works even if each person has to set their own square and can’t see what was in it. Look at the old card together before anybody writes.

* Tuesday and Saturday look at Wednesday and Friday. Tuesday puts black for at least one black, Saturday for two.
* Wednesday and Friday look at Tuesday and Saturday. Wednesday puts black for two, Friday for at least one.
* Thursday can sit this one out. If you insist on a fresh answer, look at Friday and Saturday. Put black if they differ. That’s already Thursday’s colour on every finish.

## The first door

Join two **beginnings** if they differ in just one place.

~~~text
        A ─── B
        │     │
        C ─── D ─── E
              │
              F
~~~

The caller at that one place has the same view of either card. Same new orders, same answer. After the visit the cards are identical. It doesn’t matter which way the answer went.

So for a question about last week to be safe whoever comes first, it must have the same answer at both ends of every line. Walk the lines. You can get anywhere.

This is a peculiar sort of loss. Tell me **which** person came first and I can still narrow last week down to at most two cards. If it was Tuesday I can even give you the exact one. What I can’t do is promise in advance to keep any one distinction of your choosing.

## What could we keep instead?

Choose a different way to prepare the card. Here the preparer may read the entire old card. They have no new orders. The count of black counters needn’t stay the same.

~~~text
    Old messages still distinct       Best number of groups still
    when the postman sets out         distinguishable after one named visit

               6                                        1
               5                                        3
               4                                        4
~~~

Each row is a different bargain. In the middle row you can choose which three go together.

* Leave out D. Put three of your five messages on A, B and C, the other two on E and F. You can always tell the two singletons and the group of three apart.
* Use just B, C, E and F. No two are neighbours. This is how the girl keeps the name and the ink through one call. She gives up the extra distinction between two ways of getting each name in pencil.

If we **don’t tell her who called**, even the best five-square board can keep only two messages reliably distinct through one visit. Try A and D for those two. A can give A, B, C or K. D can give D, F or G.

Give her both names after **two** calls. Again she can keep two messages. Try A and E. They differ in three places.

After **three** named calls there’s no guarantee even for two messages. In fact, take any two safe beginnings on any such board. Count the places where they differ. That’s exactly the least number of calls that can make them identical for some choice of new books, using the same calls and books for both. It’s never more than three.

<details>
<summary>How I got the upper bounds</summary>

These last limits are computer-assisted. They’re for this dairy, with its four ink tickets, 296 right names, unique finish and the rule about covering your own square. Running it without options checks the construction. To repeat the searches, use Python 3.10 or later with the python-sat package and run the following command from the stage directory.

~~~text
python3 who-goes-next.py shapes visits unseen clean old
~~~

A safe beginning is one that works for **all** new orders and all the rounds allowed above. The decoder may know the new orders as well as any names promised. It sees the card after the stated number of calls. It doesn’t get to watch the changes.

Fix one Tuesday agreement and one Tuesday split. There are four Wednesdays. For upper bounds it’s enough to consider just these eight jobs. A full solution has to handle them all. Guess one set of rule tables for all eight jobs. Require exactly one finish per job.

[The rectangle argument](the-second-post-hours.md#why-he-needed-friday) says we need different finishes between the rows. In the split row all four must differ. In the agreement row the two names must differ, and we allow extra distinctions.

**A bad round.** Draw the five labelled arrows out of each card for a job. Include an arrow back to the same card when the caller is satisfied. Look at any reachable group of mutually accessible cards, taken as large as possible. If this group contains an unfinished card and has an internal arrow for every name, there’s trouble. We can join the arrows into a closed walk, use every name and repeat forever. Conversely, in any bad endless round the cards that keep recurring lie in such a group.

The search asks that every reachable unfinished group have at least one missing name. Its caller must always change the card and lead outside the group. The path and reachability flags may mark more than necessary. All real paths and reachable cards have to be marked. The exact sets work whenever the requirement is met.

**Cases.** Turn colours over independently by position to put the TT finish in the split row at all zeroes. The other three finishes in that row must be pairwise at least two places apart and at least two places from zero. A lone difference outside Wednesday is impossible because that writer would see the same thing. A lone difference on Wednesday would let a third Wednesday settle on one of the two, since everybody else accepts both.

That leaves 8,820 ordered choices. Swapping helpers and permuting the four columns while keeping opposite corners of TT, LL, LT, TL opposite leaves 313 cases. Only the partition by the stairs’ word in the agreement row matters for these constraints. The four split-row reports can be relabelled to match.

**Five or six.** The `shapes` search asks for five safe cards that can’t be drawn by taking five of the six positions in the picture, allowing any permutation of the places and independent colour reversals. It finds none. The program then checks all 4,000 such five-card sets for possible extensions. Any six whose every five pass must be the whole picture, in one of its 960 positions. No seven work. Delete one vertex and you have at most three connected pieces. That proves the limits in the table. It doesn’t assume an actual sixth safe card exists every time we find five.

Incidentally this rules out getting ready by a fixed shuffle of the five places, even with independent colour reversals. On a finished card only Tuesday and Wednesday could differ singly from another finish. The other three have no books. So a finish has at most two neighbours. We need a beginning with four.

**Unseen.** The `unseen` search asks for three safe cards whose possible successors after one visit never overlap at any one job. Neighbours already fail. For two places of difference, try the two common neighbours as meeting points, allowing a different caller in each history. Greater distances are harmless here. No solution.

**Named.** The `visits` search asks for a safe pair more than three places apart, or a pair two or three apart that can avoid meeting in that many identical calls on every job. Try each order of the differing places and all common answers up to the last. By then the last caller sees the same thing. No counterexample. Fewer calls can’t work because at least one difference is untouched. Among three beginnings two have the same parity of black counters and so are just two places apart. This gives the two-call limit.

For the smaller bargains select one representative of each message that must remain distinguishable. All must be safe. Each upper bound allows a free choice of how to prepare them.

I tried two more ways to save the postman work. Four squares can’t do the job even from all white (`clean`). Five can’t take back every correct old card untouched even if only one day’s books can change (`old`). In the latter check each old card need only work on the jobs sharing either the row or the column that produced it.

</details>
