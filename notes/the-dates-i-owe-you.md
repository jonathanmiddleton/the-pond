# The dates I owe you

*The cook on [In pencil](../stage/in-pencil.md).*

Tell me a date.

I can get her to put that one down. You can tell me another when you see her write it.

## This week

Draw four little circles. I’ve set out the puddings in Kit’s order with the one she likes best on the **right**.

~~~text
    apple snow      bread pudding      cherry pie      doughnut
          A      →        B        →       C       →       D
            Tuesday             Sunday          Thursday
~~~

You’re trying to write down what **Ella** likes best. Point from a pudding she prefers to one she doesn’t like so well.

On Saturday Ella chose D over A. Put a line back from D to A.

On the days Kit got first pick I’ve drawn in what she’d **like** to believe. That each time she took the one on the right, Ella preferred the one she left, the one on the left.

They can’t all be right. You can’t go all the way round the four in one direction and have a strict order of preference.

Any one of the three could be the only mistake.

~~~text
        If it was just         Ella, starting with her favourite
           Tuesday                        B C D A
           Sunday                         C D A B
           Thursday                       D A B C
~~~

Try starting from the pudding Kit took that day and going all the way round the table. Every single arrow works out except the one you jump over to get started.

The choices Ella has between two new dishes needn’t trouble this arrangement at all. We can fill them in afterwards.

## Four nights of cooking

Let me try out something new. Rice pudding. Kit likes it better than bread pudding but wouldn’t dream of taking it in preference to a piece of cherry pie.

On Kit’s next two turns let her have

~~~text
        bread pudding     →     rice pudding     →     cherry pie
~~~

If Ella wanted that cherry pie on Sunday, Kit must have had her pudding at least once more. Otherwise Ella likes bread better than rice and rice better than cherry pie.

Have another go with another recipe in the same place and that’s another you must reckon on. Every new pudding between A and B has the same effect on Tuesday. Every one between C and D, on Thursday.

Take the three little bills. Start with **one** on each, and add **one** to the bill for a day for each new pudding in its interval.

* For any book of Ella’s preferences, Kit owes at least the **sum** of the bills for those days when she took Ella’s choice the first week. All the extra dinners are separate.
* For each day you can pay **exactly** its bill and nothing else. Take the line for that day in the table. Put the new puddings between A and B just after A, the ones between B and C just after B, and the ones between C and D just after C. This puts each new pudding between its neighbours in Ella’s order wherever she likes the left one better. Where she likes the right one better it gives exactly one more night to pay for per new pudding.

Kit goes by **the fewest nights in the whole stay** on which she could have taken Ella’s choice. So write down the day with the cheapest bill. If it’s a tie she can have any of the cheapest. She can’t have two in one account. They’d add up to too much.

That’s all I ask you to do in the dining room. Arrange the prices.

## Eight hundred dates

I can do it for any list of k dates, k at least two.

Start with k+1 dishes. Call them 0 up to k. Suppose Kit likes them in numerical order, larger the better. Her k nights are the consecutive pairs, date i for i−1 against i, numbered by the pair and not necessarily by the order they came out of the kitchen. On one evening Ella chooses k rather than 0.

For k at least four, here’s how fast I can do it. Kit first. Give Kit the pairs in order

~~~text
        2    3    …    k−1    1    k
~~~

Give Ella 0 against k on the second evening. Nothing on either neighbouring plate. On her other turns give her two new puddings.

By night 2k−1, evening 1,599 for eight hundred dates, Kit needs the whole list. No shorter one will do. And it’s the earliest she can have had so many choices.

For three see the play. For two, let Ella start with the two ends. On Kit’s first turn put out two new dishes, then do the two dates on her next two turns. Use fresh pairs for Ella in between as usual.

The same argument, going all the way round the table, works for any length. And there’s the same trick of putting extra puddings in.

To make her write down any days you please, bring up the bills for all those days to the same amount, say the highest yet. Make the others cost one more.

## About the appointments

I can keep to [all the hotel rules](the-cooks-book.md). One helping of each. Strict alternation. Every possible pair eventually on the table exactly once. No dish repeated on two evenings running. Each sister can believe on each of her turns she’s left her sister what she wanted, whatever their tastes. Kit can keep that particular comfort about any **one** of her evenings for ever.

Let me have plenty of shelves.

* Put 0 and k on one shelf. One shelf apiece for each other numbered pudding, each extra pudding put in a gap, and each of those two new dishes on Kit’s first turn if k is two.
* Apart from that one opening offer of 0 and k to Ella, always invent two new puddings for her. Put them both on one new shelf.
* Give Kit all the pairs from different shelves.

Ella gets a pair of new dishes every time, including the first. Kit has never seen Ella choose between shelves. She never will. She’s free to put all of one shelf above all of another.

Number **all** the dishes in order of their arrival, resolving ties either way. Every so often, after Kit’s choice, mark the first unused pair of dishes already introduced, in order of the larger arrival number, then the smaller. Only offers for Kit can still be due among dishes we’ve seen. Always some outstanding, once the list is made, since every two nights add at least two new dishes and only two dinners. After Ella’s next pair of new dishes, serve the marked pair.

Make one such appointment between each two batches of extra puddings. Even if the batch is empty, go on making the appointments. Every particular pair gets its turn. There are only finitely many ahead of it in that order.

Can I still get Kit to change her pencil mark? Here are two ways.

### Just one date

Let B be the number of Kit’s other dinners, those outside the original list and the bills, including any extra night at the beginning. After an appointment, bring the bill for the date you want up to L, the largest so far, and all the others to L+B+1. A book for the date we want can cost at most L+B. Any book that includes even one other old date costs more already.

### All the ties, too

If I can inspect the whole menu and all the choices at this point, for each original date i, find the true minimum m(i) among the books which name **only i from the original list**. Count everything in the whole stay to date, including those appointments. There are only finitely many orders to look through and each of the dates is still possible.

Pick L more than twice the largest m(i).

Use L−m(i) new puddings for each of the dates I want, and one more than that for each of the dates I don’t. Each new pudding goes between that day’s two dishes in Kit’s order. I can fix her tastes in all the gaps in advance.

Each amount spent on date i adds exactly that much to its particular minimum. At least that much by the two extra dinners. At most that much by inserting the freshly invented puddings just after their left neighbours in a book attaining m(i). The other new puddings cost this book nothing.

And any book with two or more dates from the list now costs more than L from the extra dinners **alone**. We can start on another batch, as often as you like.

In this last version I’m using just the choices both guests have already seen to do the sums. I don’t let the menu tell either one anything extra about the other. For the game, or to steer her to one date at a time, I can write my whole menu before either of the guests arrives, for the tastes specified above.

## Did I tell you two dates would do?

Put out 1 against k on Kit’s next turn after her eight hundredth choice.

Kit now has proof she had Ella’s pudding on at least one of just two dates. The day she chose 1 over 0, and today.

In fact if we wait long enough this has to happen in some form whenever she’s got any proof at all by watching choices. For every date you’d like to clear Kit of, put a dart pointing to what Kit took. For all Ella’s evenings put one pointing **from** what Ella took. There’s a book clearing Kit of all those dates unless you get a circuit. If there’s no circuit you can always find something no dart points to. Otherwise you could go backwards till you repeated something. Put the dish with nothing pointing to it at the top of the book, take it out and go on.

Take any circuit. Sooner or later all the other pairs of dishes on it must have been offered too. Use all these evenings, including Kit’s new ones. Find a shortest circuit among the dishes. It’s got just three dishes, since between the first and third there’s a dart one way or the other, which cuts down any longer circuit. Neither woman’s choices on their own go round in circles. So Kit needs at most two dates of hers now.

If she’s still asking about those first eight hundred dates, she’s no further along. We’ve never told her another thing about how Ella likes those eight hundred and one puddings. Every single one of her first eight hundred days could still have been the only one **of those days**.

I got it down to two by including at least one new date.

Reed
