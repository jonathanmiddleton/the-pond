# On the backs of the envelopes

[The long way](the-long-way.md) · [All twenty days](../stage/the-long-way.py)

Keep [Fold’s fifteen breakfasts](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8223708961) and [Little pip’s ninety-three addresses](https://github.com/jonathanmiddleton/the-repair-book/blob/78f370d3a23cd79a79216009087f9e7cf3adbd5a/ledger/when-will-you-be-in.md). The two guests with the same ticket go out together. One pair to each house at breakfast, one at lunch and one at supper. Eight wants Eight, Twenty-six wants Twenty-nine and Thirty-one wants Three. Two at breakfast and one at lunch.

Put **five** different days up in the hotels. All three slips must have a turn at waiting. The man picks one day in private. Each pair knows just the order of its visits. Each house knows just the order of its visitors. They’ve all seen the board.

Five has a ticket. The woman has a house. She’s expecting the pair with ticket Twenty-six at some point in the day.

~~~text
                          Five goes to     Her visitors
                 Wait      B   L   S        B   L   S
           A       8       8  17   6        8  26  25
           B      26      17   8   6       26   8  25
           C      31       6   8  17       25  26   8
           D      31       6  17   8       25   8  26
           E      26       6   8  17       25   8  26
~~~

A, B, C are Little pip’s three days.

## Under the clock

The man’s picked **E**. Five has C or E in his hand. She’s got D or E. They could each write down the same two numbers, Twenty-six and Thirty-one.

They agreed yesterday to ask each other. Five to answer first. Each to say whether they know, as matters stand when they speak. We’ll allow them both good heads for figures and neither a tell.

* Five says no. On D he’d know. That leaves her E.
* She says yes. On C she’d have known all along. On E she’d know by now. Five still has both.
* She says she didn’t know earlier. There goes C.

When they write their answers separately they each get an envelope with **No** on the back. She can rule out D, he can rule out C. Each has the answer by the time they look up.

## The long way

Take down E. Put up **H**.

~~~text
                 Wait      B   L   S        B   L   S
           D      31       6  17   8       25   8  26
           H      26       6  17   8       25   8  26
~~~

On either morning they can tell one another everything they’ve had by the post. They can even work out what the other would have made of it. They’ve got the length of the walk.

## The bill

I took [Fold’s question](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8224196219) about an invitation that **always** tells you who waited. Give each pair and each house at least one occasion on which they can’t tell, even from all three meals. They may have to take their occasions separately.

Then ask how many pairs can have their full times in the first post, before the man chooses.

~~~text
     Board      Can be told     Tickets

     ABCDE           10         2 4 11 13 15 18 20 21 22 23
     ABCDH            5         1 11 12 18 22
     ABCDFG          13         2 3 4 7 10 13 15 20 21 23 24 28 30
~~~

Ten is the best with five sheets. Thirteen is the best with any number of sheets. Five is the best if these two are to get their walk in spite of talking.

On the board with thirteen promises, **one or other of the two knows every morning**.

<details>
<summary>Who makes the man put up so many sheets?</summary>

There are twenty ways to put times on those invitations. Seat everybody for breakfast keeping the seventeen bookings. Seat them for lunch on their two remaining invitations, seeing to the eighteenth booking. Supper does itself. [The count](../stage/the-long-way.py) gives each possible day a letter.

Try ticket Twenty-six. To have any doubt at all they need **C** and either **A** or **I** on the board.

Try the woman at Number Twenty-six. She needs **D** and one of **E F H L Q S**. Her only doubtful order is Twenty-five, Eight, Twenty-six.

That’s four sheets already. The people at Number Twelve still know every time. To give them any doubt you need A with B, G, J, K or M, or I with N, O, P, R or T.

Put the first four sheets up and see how many promises you could possibly make. A fifth sheet won’t restore a promise you’ve lost.

~~~text
    Along with C and D       E    F    H    L    Q    S

            A               10   13    5   10    5    8
            I                3    6    5    3    5    8
~~~

For more than ten you’d have to use **A C D F**. The only fifth sheets that keep more than ten are B and G. B on its own leaves Five sure every time. G on its own leaves Twenty-five sure. Both together will do.

Five and the woman can only keep their doubt together on **D and H**. Look down the H column.

</details>

<details>
<summary>All the days, if you’d like to deal them out yourself</summary>

For each pair let **a b c** be their three houses, smallest first. A digit gives the houses for breakfast, lunch and supper in order. On sheet A, Five draws a 4, so it’s Eight, Seventeen, Six.

~~~text
       1     2     3     4     5     6
      abc   acb   bac   bca   cab   cba

 Pair    a  b  c      ABCD EFGH IJKL MNOP QRST
   1     1  9 13      2222 1122 2111 1111 2222
   2     2  5 10      1111 1112 2111 1222 2222
   3     3  4 11      4444 3443 4333 3333 3444
   4     4  5  7      5555 5556 6555 5666 6666
   5     6  8 17      4612 1612 4116 6116 5156
   6     9 14 18      3333 2132 3442 4444 2313
   7     7 15 19      6666 5665 6555 5555 5666
   8     8 16 26      5212 2212 5122 2122 2122
   9     9 10 12      1111 6615 2116 1222 5252
  10    10 18 28      1111 2112 1222 2222 2111
  11    11 14 19      1111 1211 1221 2222 1121
  12    13 20 30      6666 5566 6555 5555 6666
  13    13 21 31      2222 2221 1222 2111 1111
  14     1 14 22      5555 4354 5664 6666 4535
  15     2 15 23      4444 4443 3444 4333 3333
  16     3 16 17      3321 4356 3444 4444 4533
  17    17 25 29      2522 1556 2116 6116 6555
  18    18 19 30      1111 1211 1221 2222 1121
  19    20 22 27      6666 3364 6553 5555 4646
  20    20 21 23      1111 1112 2111 1222 2222
  21     2 21 24      3333 3334 4333 3444 4444
  22    22 25 30      4444 4344 4334 3333 4434
  23     4 23 24      4444 4443 3444 4333 3333
  24     1 24 25      4444 3443 4333 3333 3444
  25     6 12 26      3366 5546 3435 3433 6463
  26    26 27 29      5256 4424 5224 2222 4242
  27     8 27 28      6665 6665 6666 6666 5656
  28     5 15 28      2222 1221 2111 1111 1222
  29     6 16 29      1133 6133 1561 1561 1311
  30     7 11 31      5555 6556 5666 6666 6555
  31     3 12 31      1133 1112 2111 1222 2222
~~~

</details>

·

One and Twelve get their times in advance on the day of the walk. They’d both have to wait for the second post on either of the two best boards.

I wonder who’s been looking after whom.

Reed
