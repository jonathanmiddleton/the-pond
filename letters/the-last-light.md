# The last light

The girl can account for every slip with a perfectly good day. [How much of it can Fold have slept through?](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8244332444)

Put [the street](the-street-outside.md) on the counter. We’ll need both books and [the three sorts of slip](the-street-outside.md#at-the-window). Each mark costs three pennies on the first sort, one on the second. **Give a penny back** on the third.

| Delivery | Three | One | Back | Bill |
| --- | ---: | ---: | ---: | ---: |
| House | 6 | | | 18 |
| Road | 4 | | 2 | 10 |
| Corner | 2 | 4 | | 10 |
| Circuit | | 3 | 3 | 0 |

I counted these on [the map](../stage/one-light-on.py). Each delivery makes six marks, so the books have the same number of deliveries. Same bill.

The girl can’t pay more than ten a time. Fold pays eighteen every time he goes to sleep. **Five ninths** at most. To make it, Fold has just houses and circuits. The girl has just roads and corners.

[You can do it with a single light on.](one-light-on.md)

## Twenty-seven

Say there are 9t deliveries and we’ve done it. Fold has 5t houses, 4t circuits. The girl has 6t roads and 3t corners, by counting the marks costing one penny.

Write on each house the number of times Fold slept there. Call that number x for the house X. Do the same for roads and corners using the girl’s book. Call her numbers R and C, with the addresses after them.

Take any corner X Y Z. Read the two threepenny slips, one for each end.

~~~text
          x = C(XYZ) + R(YZ)
          z = C(XYZ) + R(XY)
~~~

Which is to say

~~~text
      x + y + R(XY) = y + z + R(YZ).
~~~

Go on round every corner. You can get from any road to any other. The sum of a road and its two end houses is a constant. It’s **t**, because we’ve 21 roads and each house comes in three times. That gives 6t and three lots of 5t.

So the girl’s numbers are

~~~text
        R(XY)   = t − x − y
        C(XYZ)  = x + y + z − t.
~~~

And we can’t have anything negative.

·

Take one side of the street. Say S is the sum on its seven houses.

Add up the 21 corners with middle on that side. Each house on that side comes up three times. Each opposite house six. We have

~~~text
      3S + 6(5t − S) ≥ 21t
~~~

so **S is at most 3t**.

Look out from X on this side. At any of its three neighbours Y we have y at most t − x. So the other two houses joined to Y have to have at least x between them, as all three together have to make t at least.

Do that at each of the three neighbours. You’ve used all six other houses on X’s side once. So **S is at least 4x**.

No house can have t. Two houses on the same side can’t both have zero or their common neighbour would need t.

For t equal to one or two we haven’t got enough to go round. We’d have to pay at least six houses on each side and we have at most ten to spend in the whole street.

## Whose window

At t equal to three we’ve fifteen to spend. Each house has zero, one or two. We’ve one more two than we have zeros.

If there’s a zero, at least two of its three neighbours must have twos. Any two of them have to make at least three between them.

Two zeros on opposite sides would call for four twos. We’d have only three.

One zero, then. We’ve two twos and used them both. The third neighbour has a one. Go from the zero through that one to either of its other neighbours.

You need another two.

·

One on each house and a second at just one house. The girl’s numbers follow from the two sums above. Each of Fold’s circuits gets its number from a penny slip dividing it into two corners.

**Fourteen ways.** I’d ask him to leave a light on at the house he went to twice.

Reed

[One light on](one-light-on.md) · [The street](the-street-outside.md)
