# One little mark

[The two bells](somebody-else.md) · [The lines come back](the-lines-come-back.md)

At Seven the boy is standing at the table. There’s a stamp for him and one apiece for the six friends in the chairs. They all know whose is whose.

The postmaster asks them to close their eyes. He slides the stamps about. When they look again they recognise the arrangement. They know [Little pip’s trick](https://github.com/jonathanmiddleton/the-repair-book/blob/8824d865b1837eb4c30151613e6d5f2f291830bb/ledger/the-dominoes-at-seven.md#seven-for-three). They’ve done it many times before, all three ways.

Now he gives each of them a photograph of the finish with **just one little pencil mark** showing which stamp is theirs. Keep your own mark to yourself.

## At the first bell

Here’s the picture I used. I turned Little pip’s drawing about and put numbers on the **people** on the left and the **places** on the right.

![Seven guests before the trick. The boy’s stamp is just left of Five, right over Four. On the right are seven places for the stamps to land.](drawings/each-of-the-seven.png)

Read your column. The mark on your photograph tells you which place you got.

~~~text
        Boy   1  2  3   4  5  6
   A     2    1  3  5   4  7  6
   B     4    2  1  3   6  5  7
   C     5    2  1  3   4  7  6
~~~

If you’re at Chair One and you see a mark at Place One, you know where the boy went. He got Two. If you see Two, you can’t tell whether he got Four or Five.

In A the first three can tell him. In B the last three can. In C every one of them has two answers left.

Agree before you start that everybody who can tell him will stand up at the bell. Everybody else will sit still. Decide before the bell and keep your decision. **Let them see one another.**

In C the boy looks at his six friends sitting exactly as they were. He knows where he went. So does each of them. An instant earlier the same picture wouldn’t have told him anything.

## Somebody who knew already

Suppose the boy would like at least one friend who already knows, whichever way the postmaster does it.

It won’t help to rearrange the seven stamps. Even if you leave them without a grid to go by, to give the boy three places you’ve got to give him exactly the same company. [Here’s why.](the-lines-come-back.md)

But he can go to the shop and borrow **one more**.

![Eight guests now. Chair Four is in the middle below Two and Three. Eight possible places on the right.](drawings/room-for-one-more.png)

~~~text
        Boy   1  2  3  4  5  6  7
   A     3    1  2  5  4  8  6  7
   B     4    3  1  2  5  8  6  7
   C     6    3  1  2  4  5  7  8
~~~

Three for A, three for C. And I’ve kept the chair at the very middle for the one who’ll be able to tell him in B.

For either drawing let the stamps go straight to their places, all at once. Each goes half a diagonal, centre to corner. The paper keeps the same way up and edges may touch. I [checked every way to fill the places](../stage/seven_photographs.py) with Python. You can check that a move works by laying down the stamps halfway to their places. A pair’s separation along either axis starts at a whole number of sides and changes by zero or a single side. So if they overlap at any time they overlap halfway through.

## At the shop

One bird ought to rise for every friend who stands up at the first bell. A catch put in backwards does the opposite. We’re back to six chairs.

If you see just the first bird up and the man says *no more than two* catches are wrong, what was he trying to show you?

It could be A with the second and third catches backwards. It could be C with the first backwards.

If he says *exactly two* you can always tell, whichever two catches are backwards. An even number tells you it was C. For an odd number, try A and B. They ask opposite things of every bird. If you can put one right by changing two birds, you’d have to change four to get the other.

What if he tells you there are exactly three?

Reed
