# The cost of a letter

*The slow post, for [Fold](how-long-can-they-keep-the-post.md). Use the boy’s [printed packing](../stage/two-reels-of-cotton.py) throughout. Here’s the estimate I wanted even for the unlikeliest string of questions.*

## Prices

Come in at the start of a four, after the count and before the first question. Keep that morning’s deal covered until then, as we can. The pocket x is his bag and the order of his four thirds. Going by the book the distribution π gives each such pocket

~~~text
                    w / (81 S)
~~~

for bag weight w and reserve S. We can fix all of one visitor’s own badges. It leaves seven fresh equally likely differences each morning.

Write down four questions. Ask that he give just those questions, and make it quietly to the next start. Keep the new pocket too. From each old pocket x write the chances for the new pockets y on a row, **multiplied by 81**. Call this table K. The row sum can be more than one. We’ve divided by the price of just the questions.

For the next start, S goes to B as in [The two windows](the-two-windows.md#the-way-back). Put

~~~text
        A = 343/81       c = gB/(AS)

                     π K = c π′
~~~

where π′ is the new book distribution. Indeed the questions are fair and the distances are fair even given the questions. The packing gives the rest. The number c is the chance of staying quiet at this transfer.

Fix a word of any number of fours of questions. Ask for quiet all the way. Use the K’s in order. The price from a particular pocket is the row sum of the product, with the empty word costing one. Its average under π is the product of the c’s, **between 6/7 and one**. The [sum of the bounds on the chance of payment](the-length-of-the-tape.md#eight-tosses) from the beginning is less than 1/7. Starting further down the quiet list only shortens that bill.

I claim there are two absolute constants, one finite above and one strictly positive below, bounding the prices **from every pocket, for every word**.

## Above

The price from any pocket is at most the reciprocal of its weight under π, by taking the average.

After a large arrival this is bounded by 324 A. Indeed gv exceeds the old top W, which is greater than S/4. And gB ≤ AS. So v/B exceeds 1/(4A).

Consider k successive small arrivals from a fixed pocket of weight w in its bag. The [way back](the-two-windows.md#the-way-back) says that the only possible final bag weight is w/G with G the product of the g’s. At most two such bags and 81 orders apiece. Write R for the final reserve. Starting with the public distribution and allowing all arrivals, we have the exact final weights multiplied by C, the product of the c’s. Therefore the part of the price from this **one** pocket that takes only small steps is at most

~~~text
            C × 162 × w/(G × 81 R)
            ───────────────────────  =  162 / Aᵏ
                    w/(81 S)

                    C = GR/(Aᵏ S).
~~~

Split at the first large arrival. For k small ones before it we have the bound just found. Allow 81 for the step itself, then 324 A for whatever’s left. Add over k, a geometric sum. Allow 162 more in case every arrival is small. That gives a uniform upper bound U.

## Below

Use [the sheet of stamps](a-sheet-of-stamps.md). Make another table J for the same transfer. Use his old thirds to draw a stamp, take the resulting distances and pack exactly as in the real play. Strike out any outcome calling for payment.

This time every row sums to at most one. We still have π J = c π′, since on fair thirds the stamps give fair distances. And entry by entry

~~~text
             K ≥ b J         b = 81/2401.
~~~

Anything the stamps can do is possible on at least one of the 7⁴ deals with the very questions we asked for.

In four successive J steps there’s a place at which everybody can arrive. Use [the sixteen mornings](sixteen-mornings.md#give-me-sixteen-mornings). Each four, leave the first hand on its third. Advance any later hand by three just when its third is smaller than the first. The distances go

~~~text
                xyz    yz0    z00    000
~~~

and at the fourth transfer he’s in the first heaviest bag with order 0000. No payments. Any one specified setting costs at least 1/1372 on the stamps. So from **every** row of the four-step table we can put aside

~~~text
                   η = (1/1372)⁴
~~~

at that same destination. Call it the door. The rest of each row has sum at most 1−η.

For a word long enough, pay for the first r groups of four steps in J, then the rest in K. Start with π. This makes no difference to the average price, still at least 6/7. Take r fixed so large that

~~~text
                    U (1−η)ʳ < 3/7.
~~~

The paths missing the portion we put aside at every door contribute at most that much. Group all others by **the first door they take**. The masses up to and including those first entrances sum to at most one, because that part of the journey is in J. So for at least one of the r doors the price of the rest of the word from that door, in the same mixed currency, is at least 3/7.

From any individual starting pocket he can come to that very place, taking the door at every group up to it. It costs at least ηʳ. Change the first 4r steps back to K. We keep at least

~~~text
                  b⁴ʳ ηʳ × 3/7.
~~~

For shorter words use just the prescribed hands all the way. At least b per step. So we have our positive lower bound.

For use on a particular night we may end with **one to four more questions and no further transfer**. Multiply the prices as before by three per question. From any pocket their price is at most 81 and at least (3/7)⁴ by using singles. Adjust the constants once. Call the resulting bounds l and H.

## Read everything in advance

Now condition on this entire public word including quiet and the final questions. It gives us another chain. At a start x, the conditional chance of moving to y is the entry of K multiplied by the remaining price at y and divided by the price from x. The same goes for a whole group of steps.

Consequently even given **all this news** each four-step group has at least b⁴ l/H chance of getting to the common place, by the prescribed hands. Couple two walks by matching that much mass there. After meeting they can go on together. After j transfers the distance in total variation between their distributions is at most

~~~text
                         C ρʲ
~~~

for absolute C and 0 < ρ < 1. We can start anywhere and compare with the walk from the book conditioned on the same word. Here and below C can increase by a fixed factor as needed.

## The last large arrival

Suppose there are L transfers before the final questions. Consider any test on the last night’s pocket. The book gives it chance p. Keeping the same public word, start instead from any particular pocket at the first start and give the test chance q.

At step j even given the whole word, the walk from the book has chance at least l/(324 A H) at **each** large arrival state there. Before giving it the rest of the word we had at least 1/(324 A), and the remaining prices are between l and H.

So at those states the error bound on chances is also a **relative** bound C ρʲ. It goes through for any part of the future we care to prescribe from such a state. Once there the walks have the same law ahead.

Take the last h transfers, 0 ≤ h ≤ L. On paths with a large arrival there split by the **last** such arrival and its state. The condition that it be the last is all in its future. So is the test. We get a relative error at most C ρ to the power L−h on this part.

In either walk the chance of h small arrivals in succession at the end is at most C/Aʰ. Use the small-arrival bound above from any starting place for the h steps, allow 81 for the last questions and divide by at least l for conditioning.

Thus for all those tests, all those words and any mixture of starting pockets,

~~~text
             |q − p| ≤ C ρᴸ⁻ʰ p  +  C/Aʰ.
~~~

I nearly wrote ‘first’ for ‘last’. I’d have had to tell you where he’d been before he got there.

[Anything else for me?](anything-else-for-me.md)

Reed
