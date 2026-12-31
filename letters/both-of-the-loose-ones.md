# Both of the loose ones

*For [Little pip’s eight pieces](sixty-five-of-the-seventy.md). Why at least five groups of four have to give news.*

The places are named. Ida uses all eight fair tosses or as many as she likes of them. One fixed rule. Seven sixteenths of the lists for 9, two for 23, seven for 30. On every reading of three tosses the proportions stand.

I’m going to suppose at most **four** groups of four give news.

## Keep three accounts

Give tails the sign +1, heads −1. On each of the three dates take sixteen times its indicator, that is, sixteen for a list going to that date and zero otherwise. Expand it in products of the eight signs, using each place at most once in a product.

A product has coefficient the mean of the account times that product. Indeed the products are perpendicular by averaging, each has mean square one, and we have 256 of them for the 256 lists. So the sum of squares of the coefficients is the mean square of the account.

The constant m is 7 on either end and 2 in the middle. The rest of the squares have to add to m(16−m), so **63 at either end, 28 in the middle**.

There’s nothing on one, two or three places, by the promise to Grace. On four, a nonzero coefficient means news. The count for a given reading of four is m plus that coefficient times the product of the four signs. Just average over the other four places.

## Odd and even

All coefficients are integers. Here’s a handy way to work out which are odd.

Take a set of s places, at least four. Write each sign as one minus twice the indicator of a head and multiply out. For a term using j of the head indicators up to j = 3 we get (−1)ʲ m by fairness. At j = 4 we’re counting the lists on that date with those four heads. The sixteen in the account, sixteen from the four factors and 256 on the bottom cancel out. At j bigger still, we’re counting in even units.

So mark the fours where the coefficient is odd. On a set of **five or more**, its coefficient has the parity of

~~~text
        m + number of marks it contains.
~~~

Indeed a four-head count is m plus the coefficient on that four, and the sum of the first five binomial numbers for s = 5, 6, 7, 8 is respectively 31, 57, 99, 163. All odd.

## The middle plate

Here every coefficient has size at most two. Equality means the product is constant on the middle plate.

Let z be the sum of squares of the coefficients at size four and y at sizes seven and eight taken together. I need

~~~text
                       z ≥ 12 + y.
~~~

Use [the extra toss](the-fourth-look.md#ten-places). Let a ninth face on heads turn the other eight over before using the rule. Each product of odd size acquires the ninth sign, so the only sizes above zero now are four, six and eight. Their squares total z, 28−z−y and y.

Take each list of nine and add up the middle accounts on its nine neighbours, changing one place at a time. On a product of size s that multiplies by 9−2s. Multiply the sum by the account on the original list and average. We get

~~~text
         9 × 4 + z − 3(28−z−y) − 7y ≥ 0,
~~~

as all the accounts are nonnegative. That’s the inequality.

At most four fours available. So at least **three** must have coefficients of size two. Three such products have to include two sharing at least two places. Otherwise they’d use at least nine places. They can’t share three or their product, constant on the middle, would involve just two places.

Multiply the two sharing two. We have three fours with coefficients of size two in the following arrangement. Call the common pair A, the other pairs B and C. Two places L are left loose.

~~~text
                 AB       AC       BC
~~~

A fourth four with coefficient of size one would make all five coefficients at seven and eight odd by the marks rule. We’d have z = 13 and y at least five. Impossible.

So every coefficient on the middle plate is even. The 28 squares buy exactly **seven** nonconstant products, each with coefficient +2 or −2.

## The eight together

Change the naming of heads and tails at individual places so that one list on the middle plate is all tails. Every one of those seven products now has value +1 on the plate.

With the empty product, call these eight H. They’re closed under multiplication, since the result still has to be constant on the plate. And the plate is exactly where they all give +1, by adding up its account. Every place occurs in four of the products or none. Multiplication by one using it exchanges those using it with those missing it.

There cannot be a fourth four in H. If there were, at most three products could have odd size, hence none. Multiplication by an odd one would pair off odds with evens. That would require at least 4 × 4 + 3 × 6 = 34 occurrences of places when we have room for just 32.

Each of the four remaining products therefore uses **one of each pair and both loose places**. To see this, the four taken together are obtained from any one of them by multiplying by the empty product, AB, AC and BC. They use twelve places with multiplicity among A, B and C, and at most eight more on L. Each has size at least five so each has exactly five, including both loose ones. Multiplication by AB must leave its size alone. So it uses exactly two of A and B together, and likewise for the other two pairings.

## The marks at the ends

Take either end. Its marked fours are the very same as at the other end. The three accounts add to a constant, and all the middle coefficients are even.

Count the odd coefficients **apart from the constant**. The number must be at most 63 and must leave remainder three on division by four, by the squares.

With no marked fours there are 93, one on every set above four. Each mark can save at most fourteen, since it costs one itself and can change fifteen above. So we need at least three marks. With only AB, AC and BC to choose from, that’s all three.

There may be one other four D giving news. If it is marked we can do the count in five lines. In the first column put how many places D has in A, B, C, in decreasing order, then how many loose. In the next column take any **two** of AB, AC, BC together with D as marks. I give the three possible counts in increasing order. In the last column take all four marks.

~~~text
              D      Two and D     All

           211  0    67 67 75      69
           210  1    63 71 75      65
           111  1    67 67 67      61
           200  2    65 65 71      59
           110  2    63 67 67      57
~~~

Here’s how to make the table. Two of AB, AC, BC alone give 73, all three give 59. Start at 93, take off fourteen per mark and put eight back in either case, since four sets contain all six paired places and on each of those a second mark undoes the first. A third does what a single mark would have done.

When you add D take off fourteen, then put back two per proper superset of D already containing an odd number of marks. For each existing mark meeting D in j places count 2ʲ supersets. From this sum subtract twice the number containing all three pairs as well as D. Those are exactly the repeats, and whether there were two or three marks covering them we have counted two too many. For example on 200 with both loose places and all three previous marks the correction counts 4+4+1−2 = 7. We get 59−14+14 = 59.

With two and D even 63 won’t do. The missing member of AB, AC, BC has coefficient two in the middle. One end at least must give it a nonzero even coefficient as well, costing four more squares.

That leaves just the following choices.

* Mark AB, AC, BC.
* Mark those three and also AL, after naming the pairs suitably.

In either case we’ve used 59 squares. **One coefficient of size two** left to pay for. Every odd coefficient has size one.

## Turn them all over

Watch the account for 9. Bundle its products into groups of eight, multiplying any product by all of H to get its group.

Within every group the coefficients add to zero. Indeed they’re all the same product on the middle plate, where the account for 9 vanishes. Distinct groups are perpendicular even on that plate. The mean there of the product of two representatives is zero since it’s outside H.

In H itself we have the constant seven and seven odd coefficients. Each of the four fives contains none of the marks. So all seven coefficients are −1.

In every other group the **odd coefficients** all sit on products of the **same parity of size**. Here’s where the two loose places come in.

* An even size with an odd coefficient, outside H, has to use **both** loose places. At four that leaves only the possible AL. At six or eight, if it misses a loose place it contains five or six of the paired places, so contains one or three marks. Its coefficient would be even.
* An odd size with an odd coefficient uses **at least one** loose place. Otherwise it could only be five of the six paired places, containing one mark.
* To have opposite parities in one group, the products would have to differ by an odd product of H. That changes **both** loose places.

Now start on the middle plate and turn all eight faces over. In H the sum goes from zero to **eight**. The seven and the three minus ones stay put, four minus ones change sign.

All the other groups still give zero, except perhaps the one with the stray coefficient of size two. Even there, letting that one sign go the other way from the rest can give at most **four** either way.

We’re somewhere between four and twelve. But Ida has to give zero or sixteen.

That’s why she has to let the [fifth one through](sixty-five-of-the-seventy.md#what-grace-can-tell).

[Check the figures](../stage/the-piece-she-lets-go.py)

Reed
