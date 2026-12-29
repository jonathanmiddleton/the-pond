# Why thirty-three?

[The game and the two promises](would-you-keep-this-for-me-count.md) · [Check the figures](../stage/would-you-keep-this-for-me.py) · [The letter](would-you-keep-this-for-me.md)

I’ll follow the porter for as long as he keeps getting a Yes.

There’s a time by which he has to let the first new photograph go missing. There are people he won’t know apart the instant he does it. If he can leave only one bit behind, that tells me something about the questions he must have asked **before he knew he’d need it**.

## The names on the books

Use [Fold’s three figures](would-you-mind-waiting-count.md). Fill all the missing places with minuses to find the low balance x, with pluses for the high balance U.

* C(x) is a clear book. No photograph missing.
* T(x,s) has holes but the balances agree. The strength s is positive. It takes that many cancellations to let the balances differ again.
* D(x,U) has different balances, with strength zero.

There are thirteen C’s. For T use x ≥ 0 and 1 ≤ s ≤ 11 − x. For D use 0 ≤ x < U ≤ 12. In either case the hat count H is x + s. For C it’s twelve. On every book the number of mufflers is 12 − U.

Keep an eye on six of them.

~~~text
             T(0,10)       t₀       t₁       t₂       t₃       t₄
    Hats        10         11       11       11       11       11
    Mufflers    12         12       11       10        9        8
~~~

I’ll write tᵢ for T(i,11 − i). The old desk got all thirteen C’s and both t₀ and t₃ home by seven.

## The first new hole

At a fork after d answers, put L = 2^(7 − d). At the cheapest total all the endings are at seven or eight. So there are **at least L** books here and room for **2L** at eight. Each book that has to finish by seven takes two of those places. With n books and f of them promised the early train we need

~~~text
    L ≤ n       and       n + f ≤ 2L.
~~~

Until the first new hole every C says Yes to everything. Each T still with us will become identical at that hole to the C with the same x. The old strengths go. All later questions at the desk agree on the two books.

Here are three facts about those who can still be with us. The arithmetic is at the foot of the page.

1. Any D brings at least six T’s with it.
2. Any T brings t₀.
3. T(0,9) brings T(1,10).

**Without the keeper** we have to get down to the thirteen C’s before we can put in the hole. If we do it after only three answers we need at least sixteen books. So we must wait for four. With room then for just sixteen endings at eight, at most three of the thirteen can leave at seven. At least ten will have to wait. [The first list](would-you-keep-this-for-me-count.md) gets exactly ten.

**With both promises** all thirteen C’s have to finish by seven. We need the hole by the fourth question. Even after three answers there are at least sixteen books. So there will be a meeting we can’t undo. The porter has to make the arrangement on at least sixteen afternoons.

Every member of a group that meets needs a visit to the pocket. Right up to that visit they get identical replies. If there’s a D we have more than enough such meetings. If we have seventeen books or more and no D there are at least four T’s. Three or more surviving T’s can’t all have the same x. By the second fact that x would be zero. A third one brings T(0,9) at least, since increasing the strength can only help. That brings T(1,10). So we have at least four T’s and two C’s.

That leaves exactly sixteen. Three T’s, at least two C’s, five people. But this is a perfect fork of four more questions for all sixteen. Each **first** visit to the pocket brings an even number to the counter. So at least six must go.

At most one person in any group that meets can have a clean slip. We’ve got at least three T’s, each with its C. However many of the groups run together, we’ll need ink at least three times. Either list with a keeper does it in three.

## A two-sided slip

Call a minus on an empty drawer a stroke. Start the added pages alone from empty. There can’t have been even **one stroke** before the hole. It would have spent the extra shilling of C(1). That would bring C(0), C(1) and t₀ together at the hole. Two sides won’t do for three.

T(0,10) has to have gone as well. Otherwise C(0), t₀ and T(0,10) come together.

How soon can we send it away? Here’s the largest number of Yeses a single customer could get, if she must get a No on the book at the head of the column. Give her any added pages up to the hole, with no strokes.

~~~text
            T(0,10)       t₀       t₁       t₂       t₃       t₄
    Most       30         13       19       16       23       23
~~~

The first two questions have to keep at least 64 and 32 Yeses respectively. So all six books are still there. **It must be the third question.**

Only three different sets of replies reject T(0,10) and keep at least sixteen books.

| One way to ask | Yeses on the full rack |
|:--|--:|
| Tomorrow, ten cancellations | 25 |
| Tomorrow, five replacements | 30 |
| Two mornings, five replacements | 19 |

The first two admit all five t’s in the table. That would leave at least eighteen books. Fifteen of them already have the promise. **18 + 15 > 32.**

The last admits the thirteen C’s and just t₀, t₂, t₄, t₆, t₈, t₁₀. It asks for five replacements because at the two ends of the book a replacement can do the work of two cancellations. She can’t spend half a replacement at each end.

Take t₂. Her bills are nine and one. She needs five replacements at one end and one at the other. Take t₃. Eight and two will fit.

So at least three pairs have to go to the keeper. And we can’t do it with a two-sided slip at all if the questions allow only cancellations.

## The size of her audience

Here’s a short way to reproduce the little tables and count the people at the third visit.

With no strokes on the added pages they only add a common balance to x in the test. Take it off the number of mornings h. The two bills for a book with holes are

~~~text
    s      and      max(0, x + 1 − h).
~~~

If the allowance includes any cancellations, count the sum. Each replacement is worth two more units. With replacements alone take half of each bill rounded up separately and add. If the price fits, she can produce a disagreement, so the answer is No.

An h over thirteen can come down to thirteen. If h drops below one, put b = 1 − h. For singles subtract b from the allowance and use h = 1. For doubles subtract b/2 if b is even and use h = 1. For odd b subtract (b + 1)/2 and use h = 2. A negative allowance would give Yes throughout.

That leaves h from one through thirteen and at most eleven singles or six doubles worth trying. Run down the 157 names for each. Keep just one of each set of replies.

Try two of these Yes sets in order, intersecting as you go. At the third take the exceptional customer. Check the place count on **both** replies at each step. Here are all the sizes still possible from that much counting alone.

| After YY | After YYY | Different triples of reply sets |
|--:|--:|--:|
| 33 | 16 | 2 |
| 34 | 16 | 12 |
| 38 | 17 | 1 |

The two ways to get 33 begin with tomorrow and either six cancellations or three replacements. Both go on to seven mornings with five cancellations. The [coin list](would-you-keep-this-for-me-count.md) uses the former, with no replacements anywhere else. The procedure above is in `front_desk` in [the check](../stage/would-you-keep-this-for-me.py).

There’s a little more to be got out of the promise. Even that seventeen can’t work.

Each T left at the hole has a different x. Follow one until the first No it gets from the keeper. Its matching C must have travelled alongside all the way. There must be such a No, since the C always says Yes to the old questions too.

At each such first No I can put a different C in the Yes queue for every T in the No queue. The C’s can all get home by seven. So the No queue is small enough for **everybody** in it to get home by seven. At depth d it can’t have fewer than L, nor can its neighbours fit more than L matching C’s opposite. So it fills the places at seven exactly. A visit at eight would already be too late for the C’s.

That accounts for every T. With the C’s they fill just sixteen places. The same six books must call on the keeper every time we play the season with a two-sided slip.

## The pencil

Allow cancellations alone. We’ve seen what must go wrong for two sides. Either there’s a stroke and we bring three books together, or T(0,10) can’t get away in time and again we bring three together. So we need at least three marks.

Those three people need at least five visits to the pocket between them. They can have no other way of telling themselves apart. That’s at least two visits over and above one apiece. At least six people go, so at least eight visits. The pencil list does it in eight.

<details>
<summary>Why those three facts hold, even on a long strip</summary>

Run the extra pages from empty up to any one of the early questions. Say they give p strokes and end at a. Start instead with x. Each opening shilling pays for one stroke until you run out. Put

~~~text
    b(x) = max(0, a + max(0, x − p) + 1 − h).
~~~

By [the two bills](would-you-mind-waiting-bill.md), to produce disagreement the customer has to pay

~~~text
    T(x,s)      s + max(0, p − x)      and      b(x)
    D(x,U)      max(0, p + 1 − U)      and      b(x).
~~~

For D, if p ≤ x the first bill is zero. A Yes means the second exceeds the entire allowance. Each tᵢ for i from zero through five has total at least that much, since x ≤ 11 and b(x) − b(i) ≤ max(0, x − i). If p > x the first bill of D is at most p and the second is b(0). Those same six t’s have first bill at least p and second at least b(0).

For T, if x ≤ p both bills fit inside those of t₀. Otherwise the first is at most 11 − x and the second at most b(0) + x. Even paying in doubles, the halves of 11 − x and x rounded up separately add to six. So any customer who gets a Yes here gets one on t₀.

Finally the bills of T(1,10) cover both bills of T(0,9) separately.

These implications hold for every question on the way in. They still hold for the intersection.

</details>

Reed
