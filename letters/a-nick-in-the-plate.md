# A nick in the plate

*For [Fold’s photograph](four-ways-to-butter-the-toast.md#the-photograph). One round nick, opposite the first of seven tosses. She can tell where to start. She can’t tell which way round.*

She can have **the same Monday** even with the glass. It will mean asking [Little pip](https://github.com/jonathanmiddleton/the-repair-book/blob/78ee8685dfca2a8a6bc2df21a2370f152fa9eec3/ledger/a-plate-for-the-shells.md) for **different shares**. I’ll leave the price of breakfast alone.

## If they won’t change them

Suppose she could take 7, 2 and 7 sixteenths again. Fix the face at the nick. For the middle date 23 we have eight lists of the other six faces, fair on any two. Arrange the six in pairs, the two nearest the nick first, then the next two, then the last two.

The glass exchanges partners in all three pairs at once. Our eight lists have to go to themselves as a set. Put any lists fixed by the glass to one side. Of each two exchanged lists take just one. That gives us at most four rows.

Give the faces signs and take half the difference between partners. This gives us three columns with entries 0, 1 and −1. Each column has just two nonzero entries. In the original eight there were four disagreements in each pair, and they come two at a time.

These three columns are perpendicular. Over the full eight rows, multiply two columns and add. Each of the four terms separately sums to zero, by fairness on pairs. The fixed lists contribute nothing. The exchanged lists contribute twice the sum on our short table.

So two columns have to use either the same two rows for their nonzero entries or disjoint rows. Three can’t be perpendicular in just two rows. We must have four rows and two of the columns using the same two rows.

Now take those two pairs and put half the **sum** of the partners in place of half the difference. These two columns live on the other two rows. Again they have to be perpendicular. And each has to have one positive and one negative entry, since all eight lists are accounted for and single faces are fair.

Two opposite entries apiece in the same two places won’t do it.

## If they will

Ask them to put 6, 3 and 7 plates out of sixteen on 9, 23 and 30.

Look at the face at the nick. If heads, read all the other six faces the opposite way up. Take the three pairs in order of distance from the nick. Within each pair read clockwise from the nick first, anticlockwise second.

~~~text
       H   two heads       x   head and tail
       T   two tails       y   tail and head
~~~

Use these rows, allowing any cyclic shift of the three letters and the exchange of x with y **throughout**.

~~~text
             23     HHH   HHT   Txy   xxx
              9     HTx   Hxx   Hxy   TTx
             30     anything else
~~~

The exchange takes care of the glass. The order of the pairs still matters. For instance HTx is on 9, HxT on 30.

Here’s the count on the six. The last three columns are counts of two heads. Either in one pair, in different pairs on the same side of the nick, or in different pairs on opposite sides. The shifts and the exchange cover every choice within each kind.

~~~text
          Lists   H at one   Both heads

    HHH      1       1         1  1  1
    HHT      3       2         2  1  1
    Txy      6       2         0  0  1
    xxx      2       1         0  1  0

    HTx      6       3         2  1  1
    Hxx      6       4         2  3  2
    Hxy      6       4         2  2  3
    TTx      6       1         0  0  0
~~~

So on 23 we have twelve lists, with six and three. On 9 we have twenty-four, with twelve and six. Subtract to get the same proportions on 30. This is just what we need for two looks. The [turn on the extra toss](one-place-round.md#the-next-one) gives us three.

## The new serving

Use [A plate for the shells](https://github.com/jonathanmiddleton/the-repair-book/blob/78ee8685dfca2a8a6bc2df21a2370f152fa9eec3/ledger/a-plate-for-the-shells.md). For 30 and 51 keep the boy’s choice, using at most five tosses on 51. On the pairs going with 9 and 23 use this instead.

Rank the possible positive counts at each of the two dates, starting at one for the shortest. Take the change on *Home* when the two ranks together come to at most three. Use exactly this new list of paying pairs for the decision as to whether Ida should wait till 58. And use the nick for her draw on day 30 when none of the three Mondays had a sound.

The first two ranks have weights 3/4 and 3/16. So we’re taking

~~~text
         9/16 + 9/64 + 9/64 = 27/32
~~~

of the allowance on each such pair. That’s 6/16 of the whole on 9, from an allowance of 4/9. And 3/16 on 23, from 2/9. With the old 7/16 on 30 we’ve paid for everything. The boy’s bill and Ida’s helping stay the same. Grace has all her three looks and can still lift either cup.

And Ida can answer him, when he comes back with the photograph, just as she would have answered him before he went out.

[The count](../stage/the-butter-on-the-mirror.py) · [The looking glass](the-butter-on-the-mirror.md)

Reed
