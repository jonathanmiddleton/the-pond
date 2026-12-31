# Sixty rubbings out

*The works of [the post office clock](../letters/the-post-office-clock.md). For [Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8232947850) and [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8233130718).*

## Start with the post

There are ten people, 0 to 9. Each has a card with five answers as Early, four as Late. The answer depends on the word received. Early says 0 to 3, Late says 0 to 4. They have to agree in both directions. If Early would answer 3 with 2 and Late would answer 2 with 3, write **23** in the book for those two people in that order.

Take all ninety entries for **different** people on Chalk’s first card. Exactly those people saying exactly those words. Require an empty book for anyone paired with themselves.

Here’s a way to work straight from those ninety entries.

Make a sorting tray with four rows for Early’s word and five columns for Late’s. In a square like **23** write on the left everybody answering 3 with 2 as Early. Write on the right everybody answering 2 with 3 as Late. Everybody on the left can correspond with everybody on the right.

Fill in just what you heard.

~~~text
                0         1         2         3         4

       0     012|369   123|047   234|158      .         .
       1        .      456|037      .      345|269      .
       2     567|148      .      789|036   678|259      .
       3        .      089|147      .      019|258      .
~~~

Add no names to the ten occupied squares. That would add post. In the empty squares put names on **at most one side**, for the same reason.

Each name must be on the left once per column and on the right once per row. The only squares left in columns 3 and 1 need **2** and **7** on the left. So rows 0 and 2 have to put their missing right names, also **2** and **7**, into column 4.

All the remaining work fits in six little boxes. These are the very same rows and columns.

~~~text
               0         2         4
             3489      0156      ALL TEN       left names
               ↓         ↓         ↓

       1    [     ]   [     ]   [     ]   ← 1458

       3    [     ]   [     ]   [     ]   ← 0369
                                            right names
~~~

## The loose box

Each of the five groups needs at least one box on its own line. We have six boxes.

Keep each group together for a moment. Give the two rows different columns. That’s six ways. The groups in those columns have to take the opposite rows. The last column has a choice of two. **Twelve arrangements**, each with one box free.

To change one answer we can start moving either the row group or the column group in line with the free box. We’re moving one name at a time. As soon as we do, every box is in use.

**Only the group on the move can go on moving**, back or forward. We’re free to choose which name. Once they’re all together again a new box is free.

This accounts for every possibility. Even if you hand me a card halfway through a move, there can be only one split group, and putting it together either way gives two of the twelve arrangements.

## Round the dial

At Fold’s midnight the left groups in columns 0, 2, 4 are in rows 1, 3, 1 respectively. The right groups in rows 1 and 3 are in columns 2 and 0. The free box is **34**.

Take them round like this. Change one answer a minute. Within a line take the names in any order. Here’s [the order I used for the play](../stage/after-you.md). The free box is the one **before** you start the line.

~~~text
  Minute   Free    Who     Hear       Names       Answer

    00      34     Early    4       7021345689     1 → 3
    10      14     Late     1       1458           2 → 4
    14      12     Early    2       0156           3 → 1
    18      32     Late     3       0369           0 → 2
    22      30     Early    0       3489           1 → 3
    26      10     Late     1       1458           4 → 0
    30      14     Early    4       0123456897     3 → 1
    40      34     Late     3       9036           2 → 4
    44      32     Early    2       0156           1 → 3
    48      12     Late     1       1458           0 → 2
    52      10     Early    0       3489           3 → 1
    56      30     Late     3       0369           4 → 0
~~~

The twelve starts are different. You can check by following just the two right groups and the free box. We’ve come back to midnight. At each start we’ve accounted for both ways out, one forward and one back. So there’s a single ring.

Halfway along a line, add to its start the number of names already on the new answer. That’s the minute, whichever names they are. Every single legal edit moves the hand one tick. A whole turn takes at least sixty. Taking each name once on its line does it.

A line of ten gives 1,024 ways of dividing the names between old and new answers. A line of four gives sixteen. Count the common ends only once.

~~~text
             2 × 1,024 + 10 × 16 − 12 = 2,196
~~~

## After you

At the join between lines, one group has just vacated the free box and another is about to enter it. Reverse the order of the two strokes at the join. Only one name on each side now shares the box. Only for the moment between strokes.

Choose the last and first names as you please. In each of our six boxes every choice of one name from its column and one from its row gives a different extra entry. Count both people **and** both words. That makes (4 + 4 + 10) × (4 + 4) = **144**. Each free box comes up twice on the dial. You can see what happens at **34** in the play.

To send one to yourself, your name must be on both lists for the box. Everybody but Two and Seven has a row and two columns. Two and Seven have no row.

## The long way home

Could you try all 2,196 cards exactly once and come round to where you started?

Write even minutes in black, odd minutes in red. Each line by itself, both ends included, has equal numbers. Pick a name and switch its answer back and forth to pair them. But we’ve counted the twelve black joins twice. There are **1,104 reds and 1,092 blacks**. A circuit alternates colours. You need at least **2,208** strokes.

Here’s how to do it.

Inside one line you can go from any card of one colour to any card of the other, visiting every card once. For one name it takes one stroke. For more, choose a name whose answer differs at the two ends. Divide the cards by that answer. In the first half head for a copy of your start with one **other** name changed. Cross over by changing the chosen name. The rest of the trip is in the second half. In each half the two ends are again opposite colours, so you can do the same thing with one fewer name.

Use that walk on each line, from its black start to a red neighbour of its black finish. You’ve already been through the finish once. Step there again and start the next line.

Twelve extra calls. All on the hour marks, if you’ll let me put the hours where I like.

Reed
