# How far back?

[As far as you need](as-far-as-you-need.md) · [The reading and the keeping](as-far-as-you-need-keeping.md) · [Check the twelve days in Python](../stage/as-far-as-you-need.py)

In [the public book](may-i-have-it-back-count.md), start empty. Write **+** for a saving, **−** for a possible use and **0** for an ordinary visit. Add one, take one off if there is one, or leave it alone. Ask for the shilling tomorrow exactly when the book ends empty.

Those three marks are all we’re allowed as evidence here. We know how many entries there were and where the missing ones go. Someone may cover up entries on purpose. Make no inference from the choice of which entries to show. For any claim to stand it has to be true **however the holes are filled in**.

If you take my word for the running balance, of course I can keep just one number. The question here is what I can show somebody who’d like to see the receipts.

## How long are you going to want the answer?

Take the following little book, opening day on the left.

~~~text
Day          1  2  3  4  5  6  7  8  9 10 11 12
Mark         +  0  −  0  −  0  −  +  +  −  0  +
Balance      1  1  0  0  0  0  0  1  2  1  1  2
~~~

**Tomorrow.** Keep the last entry. That credit alone sends the coin home.

**Tomorrow and the day after.** We have to answer the second question whatever new entry we’re given in between. Keep 8, 9, 11 and 12. Even if 10 took one off, we have at least two.

**As long as you like.** Now we have to prove the exact balance. If two endings are possible, say 2 and 3, make the next two customers withdrawals. One book is empty, the other still has one in it. In our example you can drop 1, 4 and 6. Nine entries stay.

**As long as you like, with a cancellation.** Let the next clerk strike out any one old entry, putting a zero in its place. We must be able to give the revised answer, whether it changes or stays the same. Drop 1 and 4. Ten stay.

**As long as you like, with a correction.** Let that clerk replace any one old entry by any mark at all. Drop 1 alone. Eleven stay.

### The print I need back

In the nine-print album you can set aside day 1 and any two of 2, 4 and 6. Try setting aside 1 and **5** instead. Ten still here. You can’t spare another one. You have to put 5 back before you can let 4 and 6 go. There’s another such ten. Can you find it?

Try the nine with 1, 4 and 6 away. Cancel 7. Was 6 a zero or a plus? The book could close at two or three.

Now keep 6 too. Change 5 to a plus. Was 4 a zero or a plus? Again the book could close at two or three.

Here’s why the prices above are the best bargains, and how to do it for any book.

## Read from the end

The closing balance is the largest sum on any final stretch, allowing the empty stretch. Add a day. Every existing stretch gets that mark added to it and you have a new choice of zero. Just the rule of the book.

Read backwards, adding as you go. This time let the score go below zero. Say you want to settle the next h mornings, including the first. If you can get to h, you’ve enough to do without the shilling for all h. Otherwise you need the exact balance. To see the need, if two possible balances differ and the smaller is b < h, put in b withdrawals.

To **prove at least h**, stop when the backwards sum first reaches h. Cite all the pluses and zeros you’ve read. The minuses can look after themselves. Even at their worst they can only be minuses.

For a check on the price, take whatever citations anyone else gives you. Fill all the holes with minuses. There must still be a stretch at the end worth at least h. Suppose it’s j long. Start it at a cost of j minuses. A citation buys back at most one unit, with a second unit for a plus. You need at least

~~~text
    j + h − (number of pluses in the final j)
~~~

citations. That price can only go up as you extend the stretch. You can’t stop any earlier than our first h. We pay exactly the price there.

## Keep the whole balance

Find the last evening the balance was empty. Count the night before opening if necessary.

**Keep every entry since.** On that last run the balance stays strictly positive. Change any one of its marks. There’s a change you can make that affects the final balance. For a minus or zero, put in a plus. For a plus, put in a zero. Taking off that one unit can bring you exactly to zero, so the floor never has a chance to wipe out the difference.

The older part has to be proved empty. Anything left over would add to the final balance.

### A way with an empty book

Give each missing entry the most it could be, one plus. Each such entry must have a later minus to itself to pay it off. A genuine plus left in the book needs a partner too.

Read forwards making pairs. When you reach a minus, pair it with an earlier unused entry if you can. Give first choice to any unpaid plus. The other entry could even be an earlier spare minus. If there’s nothing free leave this minus available.

That gives as many pairs as possible. At a new minus the count can rise by at most one, and if all the earlier entries are paired we’re already at the most that will fit. Any other mark can only be a left partner later. The priority for pluses ensures each has a partner by the time the balance returns to zero.

You can drop the left partner of **every** pair. There are enough minuses retained to pay even if all the missing partners are pluses. Nobody can drop more, since any successful erasure would itself make a set of pairs when we fill all its holes with pluses.

For permanent storage make the pairs as you go and release those left partners only up through the latest empty night. The earlier deletions never need undoing.

## What if an entry changes?

Call a minus that found the book already empty a **stroke**. There are two in the example, on 5 and 7. A minus that spends the last credit is quite different.

Allow a total of c cancellations and d replacements, at any positions decided later. Put r = c + 2d. When r is positive,

1. Count r strokes back from the end of the **original** book. If you run short keep everything.
2. Keep that stroke and the whole book after it.
3. Before that stroke you have a book ending empty. Use the pairing rule there.

For one cancellation use the stroke at 7. For one replacement go back to 5. That’s why some ordinary days, 6 and then 4, have come back into the reckoning.

### Why it suffices

Call the old part A. Just after A comes a stretch containing r strokes. If you add the marks on that stretch straight through, without a floor, at some point you reach −r. You’ve used up the r strokes. Choose that point.

Before any edits, the sum from **any** starting place in A to that point is at most −r, even filling all the holes in A with pluses. A is proved empty. The edits can raise any one sum by at most r. So even afterwards every such stretch can be disregarded at that point. To find the balance then you only need stretches beginning after A. All those entries are there.

### Why it’s necessary

Try any proposed omissions. Put a plus in every hole. Look at the **last** hole. From there on we’ll try to keep its extra credit alive.

If there are fewer than r strokes in the original, or this last hole is in the part the rule says to keep intact, there are too few spare withdrawals left. Here are details.

Take the ordinary balance just before that last hole in the filled book. Start from it, count the plus in the hole and go on adding **without a floor**. If the hole is among the protected entries this free count stays strictly above −r. Indeed, from the original balance immediately before it, the original marks could only get down to the negative of the number of strokes remaining. There are fewer than r of those, except possibly right on the first protected stroke. There we’ve also changed that minus to a plus.

The same strict inequality holds if the last hole is in A but the proposed evidence doesn’t prove A empty. In that case the book filled with pluses ends A positive. If it had emptied at or after the last hole within A, the filled book would already have met the original one at zero, and the rest of A is identical. So our free count stays positive from the last hole to the end of A. After A it can lose at most r from that starting balance.

Now each time the free count would first come down to zero, change that minus. A cancellation gives one back and a replacement by a plus gives two. These changes suffice to keep the count positive throughout, since it stayed strictly above −r unaided. We didn’t need to touch any hole.

Make the very same changes in a second copy, differing only in that last hole. Put a zero there. That copy finishes one lower. The two histories have identical surviving evidence and different answers after the same edits.

Thus we have to retain the protected part and prove the older part empty. When r grows you put off releasing the left partners until r strokes have gone by. That’s also possible without ever asking for a deleted page back.

Reed
