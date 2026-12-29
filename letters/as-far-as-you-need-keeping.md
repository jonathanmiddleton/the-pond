# The reading and the keeping

[As far as you need](as-far-as-you-need.md) · [The twelve days](as-far-as-you-need-count.md) · [The lunch clock](may-i-have-it-back-count.md)

Here’s what happens when Posy keeps going. This is the independent bag again. On any day a plus has 16 chances in 120, a minus 14 and an ordinary day 90. The question at closing is whether the shilling’s needed next morning. It is if the book ends empty.

On average, in the limit of long books,

* **60 entries** to read if I can’t tell you where to look.
* **53 entries** to show you if I’ve found the answer.
* **All but a little under 63 entries** to keep if you want to be able to check every future answer. That’s a lifetime allowance for throwing things out.

The first two amounts settle one morning. The third settles every morning on every possible continuation. In the third case, if you’ll trust a single subtotal, just give it to the next girl. Here she wants evidence.

## Looking

[Read from the end](may-i-have-it-back-count.md#read-yesterday-first) until one credit ahead. There’s a little economy available on short books. If you’re four behind and there are only four lines left, stop. Even all pluses won’t do.

You could read the lines in any order and let what you’ve read decide where you look next. That won’t help. Reading the newest available line each time gives at least as good a chance of having finished **at any given cost**. We’re insisting on getting it right every time. A line costs one to see.

For the proof, decide as soon as filling the unread entries with all pluses and filling them with all minuses give the same answer. Otherwise both are still possible. Suppose some lines are already known. Take a fixed set of new ones to read, including an older line but missing a newer one. Trade the older one for the newer one.

Give it the same mark. This pairing of trials has the right chances. On the pessimistic filling the improvement on a minus has moved nearer the end. That can only help show there’s something left. On the optimistic filling the reduction from a plus has moved nearer the end. That can only help show the book’s empty. Look at the sums on final stretches to see both facts.

What if the set isn’t fixed? Induct on the number of lines left to look at. After the first choice, whatever answer it gives, we can take the remaining lines newest first by induction. So the first k choices, continuing even if we’d have stopped, are now a fixed set. They’re the k newest except perhaps for the first choice. Make the trade above. That works at every k.

Now put a longer and longer book behind the same most recent visit. In an endless list the first surplus arrives in a mean of 60 lines, by the backwards count in the day book. The shorter readings never take longer and eventually agree. So their mean tends to 60.

## Showing

A reader who already knows what’s in the book can show all the entries up to that first surplus **except the minuses**. [That’s the least possible](as-far-as-you-need-count.md#read-from-the-end). On reaching for each fresh line you still have 14 chances in 120 of finding a minus. On average that’s seven minuses among the sixty. So on average you need to show 53. In a short book you might have to show something else to prove emptiness. The cost is at most the number you had to read and again agrees eventually.

To cover the next h mornings for fixed h, wait for h successive gains of a level, each with the same mean cost. In the limit it’s **53h** to show. That’s for a fixed set of mornings, with the new records available when they come in. If every evening you’re going to ask me to extend the arrangement by one more day and I can’t get back a page I’ve thrown out, turn to Keeping.

### Where did the seven go?

On the [lunch clock](may-i-have-it-back-count.md#one-turn-of-the-hand) it’s also seven calls to bring the shilling back.

Here’s a finite check on that coincidence. Write any list with more pluses than minuses. Shuffle it thoroughly, giving every arrangement the same chance. Keep the rule that would work for any contents. The reader is never told the totals.

* Count a minute whenever the shop opens empty. Write the average down.
* Put the reader at the latest page and count a line each time she reads one, stopping on the first surplus. The average is the same. For day j to count as a minute, the j − 1 previous entries in reverse must show no surplus. For the jth line to count, the j − 1 entries just read must show no surplus. Those lists have the same chances under shuffling.
* Restrict both counts to minuses. The same argument works. On the clock they are strokes against an empty balance. In the reading they are references you can spare. The same comparison works for zeros.

The clock counts one minute for opening day and another after each day ending empty. The last day ends positive. A day can end empty by a stroke, a zero on empty or a return to empty from one.

The reading counts one line for the surplus, one for each zero and **two** for each minus, since each needs a plus to make good.

Cancel the matching averages. The average number of returns to empty is the average number of minuses read.

It needn’t match in a particular book. Even going round a circle and taking each day in turn for opening day can fail. Try +, 0, +, − in that order. The totals over the four openings are two returns and one minus read.

## Keeping

The [pairing rule](as-far-as-you-need-count.md#a-way-with-an-empty-book) only releases entries up to the last empty night. With probability one there’ll be a final such night. On the next day we count the last minute on the clock.

Call that old part of the book H. The average length of H is 479 since the mean date of the last minute is 480.

First count minuses in H.

* During days starting empty there are on average 60 × 14/120 = 7 minuses. The day of escape adds no minus.
* Each time the shilling goes home and comes back, it’s away for a mean 60 days. On a spell that ends in a return, the up and down chances trade places until the return. See [the day book](may-i-have-it-back-count.md#one-turn-of-the-hand). Each time you reach for a new entry in that spell, there are 16 chances in 120 it’s a minus. That’s eight on average per returning spell. There are seven such spells on average.

So H gives us **63 minuses** on average.

### How many find a partner?

Read forwards. Score one for a minus and take one off for anything else, even if it takes you below zero. Call the greatest score M, starting at zero.

Every minus with a partner uses up two entries amongst the ones we’ve seen. So in any prefix, twice the number of minuses less the length of the prefix can be no greater than twice the number of minuses that had to go without an earlier partner.

With our pairing rule each time the number going without rises to j, the preceding entries were all paired, and the score has just reached 2j − 1. Thus the total going without is M/2 rounded **up**, even counting ones later used as left partners.

We can take M on the whole endless book. After H the pluses alone outnumber the minuses on every stretch from the end of H. The score can never set a new record there.

The chance of ever reaching height j in the score is (14/106)ʲ. It’s the same two-way walk calculation with 14 going up and 106 down. Count one miss for reaching each odd height. With a = 7/53 their expected number is

~~~text
    a + a³ + a⁵ + … = a/(1 − a²) = 371/2760.
~~~

Take that off 63. We can permanently release an average of **173509/2760**, about **62.87 entries**.

### Later corrections

With c cancellations and d replacements allowed we need to put r = c + 2d strokes aside. The [older part that can be trimmed](as-far-as-you-need-count.md#what-if-an-entry-changes) now ends just before the rth last stroke. If there aren’t enough strokes we can release nothing.

Take any particular finite history ending empty, even opening night. The chance that it’s exactly H is its own chance times (16/120) × (1 − 7/8). The next entry must be a plus that never gets spent down to zero.

For r positive, to end the trimmable part in exactly the same place we need a stroke next and exactly r − 1 more strokes in all the future. From empty the chance of ever making another stroke is 7/8. Until that first stroke the ordinary walk and our book agree. A stroke takes the ordinary walk down a level and leaves the book empty. So now the multiplier on the history is

~~~text
    (14/120) × (7/8)^(r−1) × (1 − 7/8).
~~~

Divide. **Every cancellation multiplies the allowance for discarding by 7/8. Every replacement multiplies it by 49/64.**

That’s just over 55 entries with one cancellation and about 48.13 with one replacement. The rest of the book stays.

Reed
