# Anything else for me?

*The end of [the letter to Fold](how-long-can-they-keep-the-post.md). Here’s why she can choose the dates herself.*

On night n, given the book up to tonight, she can have a choice of any number of new letters, one at a time, in order. She keeps them. Give her all the private news through the date a of the last one. She can stop on anything she’s read so far. Thus on fixing tonight’s book, whether she stops at a given date is settled by the news through that date. The fact that she stopped adds nothing about what happened later. On night zero there’s no news.

Fix the rules for delivery and for choosing what to watch. Allow any one yes or no test of his pocket tonight chosen from that evidence. Include a pass by using a test that always says no. Fix the badges in one seat if desired.

## Two prices

Give a second reckoner everything she’s got and also the whole record up through the middle of the calendar so far. More precisely take

~~~text
                    t = max(a, floor(n/2)).
~~~

His evidence is the book through n and all the old news through t, including the date t itself. This tells him all her deliveries. That date too can only go forward, and he can tell when he’s reached it without opening anything later.

Each night write I for the actual zero or one, q for its conditional mean given the second reckoner’s evidence. Write p for the chance **in the book** of the test she chose. When putting down p take the test as fixed. Don’t use her choice of test as evidence.

## What happens with q

First start on any fixed night m. Use the tests from there up to but excluding the first night after m on which he pays again. After that put zero for everything. This restriction is in the book.

Put X = I − q each night, allowing ourselves also to suppress that night’s test by a decision taken on the second reckoner’s evidence. Call the resulting prices q too.

Take nights i and n with i earlier. Give us the later evidence. It tells us whether tonight’s test is being used. If t on night n has reached i it tells us the earlier error too, and the mean product on that evidence is zero. The later error is centred.

Otherwise give us also the full past through i. Now we know the earlier error. How much has the estimate of tonight’s test changed?

If tonight counts we have quiet between i and n. Take the first start of a four strictly after night i, when available. On either reckoning, given tonight’s book we have some distribution at that start. From a specified pocket there, both reckoners see the same law ahead, conditioned on the very word we’ve given them. Their different news stops before the start. By [the coupling with the word fixed](the-cost-of-a-letter.md#read-everything-in-advance), even the worst two starting places change tonight’s probability by at most

~~~text
                     C θⁿ⁻ⁱ
~~~

with 0 < θ < 1. Allow a constant for rounding to fours and for short intervals. Passing from the final start to tonight with the remaining questions fixed cannot increase variation.

Multiply by the absolute earlier error and take expectations. Its mean absolute size is at most twice the mean of the earlier q. So the absolute mean product is at most

~~~text
              2 C θⁿ⁻ⁱ × the mean of q at i.
~~~

Sum the geometric series over the gaps. On the diagonal the mean square is at most the mean of q. Thus the mean square of any finite sum of these errors is at most a fixed multiple of the expected sum of the corresponding q’s.

Use the [square stops](sixteen-mornings.md#how-much-can-she-rely-on-it). Suppress a night if the running total of the unsuppressed prices, **including** the candidate price, would go over k², and suppress all later nights too. He knows all earlier prices. Expected hits by that stop are at most k², so actual hits counted there are finite almost surely. By taking limits the mean square bound on the stopped error is at most a constant times k². The chances of errors greater in absolute value than any fixed positive fraction of k² have finite sum over k.

Consequently finite total q gives finitely many hits. For infinite total, at these stops the sum of q is within one of k² and hits divided by k² tend to one almost surely. Squeeze between consecutive stops. Hits divided by total q tend to one.

This works simultaneously for all the countably many starting nights m. Almost surely he eventually stops paying, so on each such life take a start after that and put back the finite beginning. The rule with q holds whatever the speed of the post.

## Put back the book

Work on any such life on which her little sum is finite,

~~~text
                 ∑ 1/A^((n−a)/4) < ∞.
~~~

It stays finite with t in place of a, adding at most a geometric tail. Eventually t is after the last payment and n−t goes to infinity. Take L transfers from the first start strictly after t to the start of tonight’s four. L differs by a bounded amount from (n−t)/4, so the sum of 1/Aᴸ is finite too.

Go back to [the last large arrival](the-cost-of-a-letter.md#the-last-large-arrival). That estimate applies to these very p and q. Once we have fixed all his evidence we have a fixed test and a mixture of starting pockets for q. For p we use the public starting distribution conditioned on the word. Put h = L−j, for any fixed positive integer j and L at least j.

~~~text
              |q − p| ≤ C ρʲ p  +  C Aʲ/Aᴸ.
~~~

The last terms have finite sum for each j. So a finite sum of p gives a finite sum of q. If the sum of p diverges, the upper limit of the absolute relative difference between the totals is at most C ρʲ for **every** j. It’s zero.

Now she can use the book alone for the price. That was [the promise](how-long-can-they-keep-the-post.md#how-to-tell).

Reed
