# Sixteen mornings

*For [Two reels of cotton](two-reels-of-cotton.md). Here is my order of packing on [the long tape](the-length-of-the-tape.md). I’ve been giving his mother a promise about what happens in one household, over the whole of one boy’s life. I’d like to pay for it.*

## The dials

Two people come to call each morning. They get two different badges fairly at random from the eight ways of wearing three buttons, each white or dark. Fresh independent deals every day. Each sees just their own badge. The boy sees both. He tells them one of the buttons where they differ. The book contains the question he chose, I, N or ?, and how many times he tossed his fair halfpenny to pay for it. Nothing else goes in. No names, then or later.

[The promise](if-it-isnt-tea-till-friday.md#suppose-we-keep-her-outside) is that either visitor, given all their own badges and the book, on **any one morning** has at best three chances in seven of guessing the other’s badge, even looking back as late as they like. We leave all the covers down. If you fix one visitor’s badges from now to doomsday, the sets of differences still come fresh and fair from the seven nonempty sets.

With this order he pays for [four fair independent thirds at once](if-it-isnt-tea-till-friday.md#under-all-the-covers). Call them the numbers 0, 1, 2 for I, N, ?. Given the book at the start of the four, including the first count but before the question, he has one of 81 orders uniformly, and independently a reserve bag chosen by weight. He settles the transfer without using that morning’s deal. He can wait to look at it till he’s finished tossing.

Put a hand on a dial of seven places each morning.

* One difference. Ask it. Put the hand on that morning’s third.
* Two differences. Write the pair as IN, N? or ?I. Ask the first of the two differing buttons as written. Put the hand three further on than the third.
* Three differences. Ask according to the third itself. Put the hand on 6.

So for any given question there are seven equally likely positions, three for a single, three for a double and one for the triple. He keeps the hands till he can take the three distances of the last three hands **from the first**, going round in sevens.

This gives 343 equally likely triples, even given the book. None tells either visitor anything extra about any single name. You can still turn the whole set of hands together. And nothing else private about the four goes on with him besides the reserve bag. That’s why we can pack the bags and distances **in any order** that gives the right weights, and keep the promise. The [argument for earlier mornings](if-it-isnt-tea-till-friday.md#another-four) goes through unchanged.

## Put these aside first

On a transfer he has a bag taken from a reserve of size S, and one triple of distances. The [old rule](the-length-of-the-tape.md#from-one-four-to-the-next) gives him

~~~text
         343S = 81 g B + r      0 ≤ r < 81g
~~~

where g is 1, 2, 4 or 8. The first term pays for 81 orders of fresh thirds and a reserve of size B. The remainder may make him pay again. Each fresh bag of weight w asks for weight gw in each order. He can make it up out of any of those 343 copies of the old bags. He can combine them freely. He mustn’t split an old bag.

For any triple x, y, z **all three less than three**, send every old bag to the very same heaviest fresh bag, with these four thirds, adding in threes.

~~~text
           x     x+y     x+z     x
~~~

Twenty-seven different orders. Each asks us to fit S into a space of size gW, where W is the heaviest fresh weight. It fits. B ≤ 4W − 2, so

~~~text
     343S < 81g(B+1) < 324gW.
~~~

For each of those 27 destinations take the balance gW − S, write it in binary and ask separately for each power of two it needs. That adds at most 27 requests at any weight. Even counting every ordinary request and 80 singletons out of the change, there are at most

~~~text
             27 + 162 + 80 = 269
~~~

at any weight. After the first provision he still has at least 316 copies at each old weight. Supply the requests, pair up what’s left and go on to the next weight. As before the numbers left are even since the totals have to match, and above the last old weight the matches of total weight suffice by themselves. Keep a fixed order throughout.

Everything has the same chances on the new page as before. His mother, looking only in the book, puts down the same fraction for any hole as she would have by [the old count](the-length-of-the-tape.md#a-nights-work). The difference is what happens if we know where he’s been.

## Give me sixteen mornings

Come in at the start of a four, just after the count and before the first question. Let him have **any** bag and **any** four thirds. Call the first third a.

Look out for the following deals opposite our one visitor.

1. The first morning, a single difference.
2. Each of the next three mornings, a single again if that day’s third is at least a, a double if it’s smaller.

Three ways in seven each time, one for each possible question. On these deals the three distances will be the last three thirds less a, taken in **threes**. Putting a hand three places further on for the double has done exactly the job of bringing a negative difference up to 1 or 2.

Write x y z for the distances. No tossing at the transfer. Look for the same kind of deals again, using his fresh thirds, and do this four times in all.

~~~text
    Distances         Next order
       x y z           x  x+y  x+z  x
       y z 0           y  y+z   y   y
       z 0 0           z   z    z   z
       0 0 0           0   0    0   0
~~~

After the fourth transfer he’s at a new start in the heaviest bag with four firsts. Every question could have been anything. The whole passage through to the new start, including each next count of zero, has a chance

~~~text
                  e = (3/7)¹⁶
~~~

from **every** old pocket on the given page. On this event the joint law of the new book and pocket given the old book is the same whichever pocket he started with. This is a thing one could mark privately on the deals. There’s no mark in the book.

## What does a peep buy her?

Let X stand for anything already over, with a second moment. At any later date write

~~~text
   P = estimate of X given the book
   M = estimate of X given the book and his pocket
   V = mean of (M − P)².
~~~

Use conditional means. The pocket is the whole private state of the play at the time. I take a fresh start after he’s made the transfer and just before he gives the question, so the new order is in his pocket and the new count is in the book. For a night use what he’s actually keeping till morning. The book is cumulative. We can include one visitor’s fixed badges throughout.

Given book and pocket the rest of the play needs nothing more from the past. So the later M is the conditional mean of the earlier M on the later evidence. The later P is the best public estimate of that later M in mean square. Hence V cannot go up. Take the squared distance to the old P, average conditionally, then allow the improvement to the new P.

Now go sixteen mornings from one start to another. Give the later pocket reader the mark as well.

* On the mark, the estimate of the old M is exactly the old P. The mark has constant chance and everything new the reader sees there has a law independent of the old pocket, given the old book.
* On its complement, the squared distance of the new estimate from the old P is bounded in mean by the old squared distance there. This part counts for at most (1−e)V in the full average, since the mark is independent of the old evidence.

Take the extra mark away, which can only reduce the mean square distance from the old P. Allow the change of public estimate again. Thus

~~~text
                 new V ≤ (1−e)V.
~~~

## How much can she rely on it?

Take an error X on one night. What he actually put away scored by any rule chosen from the book, less the score she expects from that book. Take another such error Y a number d of nights later. Both have finite second moments.

At the later night the mean of XY is the mean of (M − P)Y for the estimates of X there. Y is known given that book and pocket. The public part gives zero. Between the two we can fit at least

~~~text
       L = max(0, floor((d−4)/16))
~~~

whole passages of sixteen, counting the wait for a start and allowing for that last transfer. So the absolute mean of XY is at most

~~~text
     √(1−e) to the power L
        × the square root of the product
          of the two error variances.
~~~

Replace the square root of the product by half their sum. Add both ways over distances d, including the variances once on the diagonal. The variance of any finite sum of the errors is at most C times the sum of their variances. We can take

~~~text
        C = 7 + 32/(1 − √(1−e)) < 50,000,000.
~~~

I don’t advise his mother to sit up tonight on the strength of that number.

If she scores how far he reaches, the [geometric tail](the-length-of-the-tape.md#a-nights-work) gives a uniform bound on second moments. So up to night n we have variance at most a constant times n. On taking n through the squares the mean errors per night tend to zero almost surely, by Chebyshev’s inequality and summing the probabilities. The actual totals and expected totals are nondecreasing. Between successive squares she adds only a bounded expectation per night. Squeeze between them. His long run upper average is at most 2058/1024, less than 2.01.

For any sequence of yes or no tests picked using the book through the night in question, write p for that night’s predicted chance of a yes. The error variance is at most the mean of p.

* Count only up to **just before** the sum of p goes over k². Whether to count a night is itself decided by the public book. The variance bound on this stopped sum of errors, cut off also at any fixed date, is at most Ck².
* If the sum never passes k², there can be only finitely many yeses almost surely on that event. The total counted has expectation at most k² by taking increasing limits. Use all positive whole k.
* So the stopped error has a limit whether or not the sum passes k². By Fatou’s inequality its second moment is still at most Ck². Divide the error by k². The probabilities of exceeding any fixed positive tolerance in absolute value sum to a finite number over k. Thus the ratios tend to zero almost surely.
* On paths where the predictions add to infinity they reach within one of each k² at those stops. Squeeze the running counts between successive stops. Actual yeses divided by their predicted total tend to one.

For **each** rule fixed in advance this holds with probability one. She can change her mind in any way she’s provided for on reading the book. We aren’t promising her a single set of good lives for every rule at once.

[Her two reels](the-eighth-time.md) · [One extra sound](the-loose-board.md) · [A check of the packing](../stage/two-reels-of-cotton.py)

Reed
