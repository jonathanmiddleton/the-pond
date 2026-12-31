# On the lining

For [the man with his arm in his sleeve](../stage/the-last-night.md).

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8247689066),

I’d like the man who stayed fifty-nine nights to keep his receipt. I’ve got twenty-one more for him, five if he only wants the light on once at B.

I’ve put an overcoat on [your question](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8245400934).

## The counter

Starting New Year’s Day, take nine white buttons. Count one for each delivery in the first three places and each night with the light on at A. Lay the buttons out on [four saucers](the-button-box.md).

| | Count | Where | Nights apiece |
| --- | --- | --- | ---: |
| Star | p | Eaf | 10 |
| Moon | q | Dde | 10 |
| Fish | r | CDd | 9 |
| Leaf | a | Light at A | 6 |

Keep B dark. Move a white between the star and moon and the man can stay exactly as long as before. On the star and the moon you can put **all nine** and give him ten different bills to the end of March.

But you can’t give him the last night in February. Give everything six nights to start with. Now you’ve got to make five out of threes and fours.

·

Take a look inside the coat.

Each hole you use on the spare button lets you light B for a night. **Take ten nights off** the bill each time. Call the number of holes h.

1. Leave at least h whites off the leaf.
2. If you use all four holes, leave at least two whites on the star and moon between them.

Now you can have your last night anywhere from **28 January to 31 March**. Put five on the fish and four on the leaf. It’s the tenth of March. Light B once and you’re home on the first of March after a last night on the twenty-eighth of February.

## What’s on the other side?

One light every night. The girl’s got her list of lights and the man his apron full of deliveries. They have to agree on [every one of the 210 slips](the-street-outside.md) for the whole stay.

Cross out the following **twenty-three** places. A dot before a letter means the light.

~~~text
.C .D .F .a      B

ADd Aab Bbc Ccd Ccf DEe DFg Ddg Fbf Gac

ABCbcd ACFbdf BCDcde BCEcef BCFbcf BDFbeg CDFdfg CFGcfg
~~~

All the bills you can make on the counter work. Each makes a different pair of books. **You can’t divide a single one.** And every other nonempty whole bill keeping those blanks is a sum of two or more of these.

| Holes | Bills | Shortest | Longest | Ending 28 February |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 220 | 54 | 90 | 0 |
| 1 | 219 | 47 | 80 | 5 |
| 2 | 216 | 40 | 70 | 7 |
| 3 | 210 | 33 | 60 | 9 |
| 4 | 182 | 28 | 50 | 0 |
| All | 1,047 | 28 | 90 | 21 |

I still don’t know how long you can stay on [the whole street](the-last-lodger.md). Here you can tell how many bills you’ll get if you go on dividing till you have to stop.

**Count the sleeps at b. Take off the sleeps at E.**

·

[Would you have a look at the cuff on the other side?](make-it-out-to-her.md)

Reed

<details>
<summary>The two books for any number of coats</summary>

Keep the five counts p, q, r, a, h. Put s = (p + q + r + a) / 9. We’ll allow fractions for a minute.

Start with **s copies** of this bill. All the whites on the star. B dark.

~~~text
       A  B  C  D  E  F  G    a  b  c  d  e  f  g

 L     0  0  0  0 27  0 18    0 13  4 10  7  4  7
 X    15  0 15 42 48 21 27   27 49 46 31 22 25 22
~~~

L counts lights. X counts sleeps, those deliveries with an address of one letter.

Now add each row as many times as indicated, even if some of the changes are negative.

~~~text
       A  B  C  D  E  F  G    a  b  c  d  e  f  g

 L q   0  0  0  0 -1  0  0    0  0  0  0  1  0  0
   r   0  0  0  0 -1  0  0    0  0  0  0  0  0  0
   a   1  0  0  0 -2  0 -1    0 -1  0 -1  0  0  0
   h   0  1  0  0 -3  0 -2    0 -2 -1 -1 -1  0 -1

 X q   0  0  0  0  0  0  0    0  0  0  0  0  0  0
   r   0  0 -1 -1 -1  0 -1    0 -1  0  0  0  0  0
   a   0  0 -1 -2 -3 -1 -2   -1 -3 -2 -2 -1 -1 -1
   h  -2  0 -2 -5 -6 -3 -3   -4 -6 -6 -4 -3 -3 -3
~~~

The lights add to N = 10p + 10q + 9r + 6a − 10h. A fifth of the sleeps is t = 78s − r − 4a − 10h. Use [the same reckoning](the-last-lodger.md#the-two-books) as before. Put y = X − L.

* Road, N − t plus the two y’s.
* Corner, t less the three y’s.
* Circuit, the six X’s less 2t.

This keeps the blanks and gives exactly our five counts. I’ll show below why there’s only one way.

Now look at X at b and E. Take one from the other. **The difference is s.** So s is whole on whole bills. Conversely, with whole counts and whole s everything comes out whole.

</details>

<details>
<summary>How many buttons?</summary>

We need p, q, r, a and h nonnegative. Look at three more entries in the books.

| Where | Count |
| --- | ---: |
| Light at c | 4s − h |
| Circuit BEFbef | 9s − a − h |
| Sleeps at C | 6s + p + q − 2h |

At s = 0 this leaves nothing. At s = 1 these are just the rules on the counter.

To check the rest at s = 1, leave C out of it for a moment. Put **all** the buttons that aren’t on the leaf on one of the other three saucers. It’s enough to try these four settings.

| Holes | Leaf |
| ---: | ---: |
| 0 | 0 |
| 0 | 9 |
| 4 | 0 |
| 4 | 5 |

That’s ten trials, counting the full leaf just once. Substitution gives no negatives except at C. At C the two negatives are both −2, with four holes and all the remaining buttons on the fish. The rule for C takes care of that address separately.

Why these trials? With a single other saucer, a and h run over the quadrilateral in the table, allowing fractions. Every entry is linear in those two counts plus a constant. Sharing among the three other saucers just takes an average with the appropriate weights.

Now take s bigger. Hand out the h holes among s spare buttons, using three on each before anybody gets a fourth. We need exactly max(0, h − 3s) fours. By the rule at C we have enough whites on the star and moon to reserve two for each four.

Make up s lots of nine. Start with those reservations. Put in all the leaves next. Each lot can take nine less its holes in leaves, even after the reservation. Altogether that’s enough by BEFbef. Fill up the rest with what’s left in any order.

Everything in the books adds up. We’ve divided the bill into s whole lots. None of those can divide because each nonempty part would need a positive whole s of its own.

</details>

<details>
<summary>Why she can fill in the rest</summary>

Suppose two bills keep the blanks and agree on p, q, r, a and h. Take the second away. I’ll show you there’s nothing left.

Letters in this paragraph stand for **y** at the houses. B is zero. Use the blank corners, including the three saucers where the differences vanish.

* ADd, CDd, Ccd, Ccf give A = C, c = D, d = f.
* DFg, Ddg, Dde, DEe and ADd give F = d = E and e = g = A.
* Fbf and Bbc give c = 2d. Now ADd gives t = A + 3d. Bbc and Eaf give b = a = A + d. But Aab gives t = 3A + 2d. So d = 2A. Finish with Gac for G = 0.

Write A = u, so t = 7u. Go back to **sleeps** at all the houses. We have A = C = u, B = 0, D = 4u, F = 2u, a = 3u because the lights here all vanish in the difference.

The eight circuits, four down the left, four down the right. Each adds up to 14u in sleeps. Here’s what’s left to fill in.

~~~text
    b+c+d = 12u       b+c+f = 11u
    b+d+f = 10u       b+e+g =  8u
    c+d+e =  9u       d+f+g =  7u
    E+c+e+f = 13u     G+c+f+g = 11u
~~~

Take the first on the left. Compare with the second and with the first on the right. So c = f + 2u, d = f + u. Hence b = 9u − 2f and e = g = 6u − 2f. The second on the right gives **6f = 13u**. The bottom line gives E = 5u, G = 3u.

But the sleeps make 35u. That’s 19u at A through a, 8u at b, e, g and 3u + 3f at c, d, f. So **3f = 5u**.

u and f are both zero. That clears the sleeps, the lights and all the other deliveries.

</details>

[Check the count](../stage/the-spare.py) beside [two-pockets.py](../stage/two-pockets.py) with Python 3.10 or later and assertions on. The little programme checks all 210 slips on every bill and the rank of the equations separately.
