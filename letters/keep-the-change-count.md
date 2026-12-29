# Two books and a pair of scissors

[Letter](keep-the-change.md) · [Green cloth](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/keep-the-change.html) · [Check the receipts](../stage/keep-the-change.py)

I’ve taken the [120 draws and orders](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8174840219) from Chalk, with the frame and the light from [the florin](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8176020756).

Write **62** for “picture four shows 6 and the picture I’d send for shows 2”. The order depends on that fourth picture.

~~~text
Picture four     0  1  2  3  4  5  6
Order picture    1  5  1  1  5  1  3
~~~

I enter the two digits on each bill. Where I’d send back for a picture, the customer gets the place of the frame instead. Read it with the fourth digit to find the bet. On a 1 or a 4 I’ll get picture five myself. The bookkeeper can get all the pictures for the bills. Nobody shows the bookkeeper the child’s card or the payment. Mix the bills.

Always bet on a commonest card among all draws with the two digits on that bill. On a tie the clerk’s choice may depend on what she’s seen. She has **extra information**. With just the two pictures the best return is still 98.

The clerk works to one fixed rule for the book. Start afresh for each draw. She sees the first three pictures in order and keeps just the place of the frame from one exposure to the next. She knows which exposure it is. A fixed chart at the end says what to bet for each possible fourth digit calling for her help. She’s finished before that digit comes in.

## How far apart can the takings be?

| What must agree between the two books | Most shillings apart |
|:--|--:|
| All bills with their bets | 16 |
| Also the answers to all the other questions on each finished frame | 4 |
| Also a separate tally, for every kind of bill, of the frame positions one exposure earlier | 4 |
| Keep that earlier position on the very same slip with the answers | 0 |

Every tally includes the repetitions. The last line works even with far fewer matches kept. The bounds apply with any size frame and even if the middle picture is in the clear. For the examples I’ve only let the clerk see whether that picture was a 1 or a 4, one light for either.

## Six little ties and a big one

The 104 draws with a clear favourite bring in 90 shillings. Here are all the others, sorted by the child’s card. Each entry gives the **first three pictures** in time order.

~~~text
Bill      Card 1    Card 2   Card 3
 21                   132      112
 23                   315      332
 24         405                442
 31                   150      113
 32         240                223
 34         423                443

 66         406       156
            406       156
~~~

On the little ties the two starting figures agree exactly when the card is 3. One girl wins all twelve bets, the other loses all twelve. Each bets once on each name in every pair. On the last line either get all four right or all four wrong, putting down two ones and two twos in either case.

That gives the sixteen. [The keys below](#seven-places) show it can be done through the glass.

## Two questions

When the bill reads 62, ask the finished frame what it would bet at **2**. When it reads 63, ask what it would bet at **3**. These are proper questions. Each could have come up after every start on its line.

~~~text
62      112  332  442  442     202  242  242
63      223  443  113  113     353  313  313
~~~

On the first line the last three answers must be 1. On the first two starts it’s 2 or 3. On both 442s it’s 1 or 3 and must be the same both times. So any 1s over three tell you that 442 got a 1.

You want the number of **different starts** among 112, 332, 442 on which she’d have bet 3. Count the 3s. Take one off if 442 got a 3, since we counted it twice.

That’s how many times she was right on the card-three side of the first three ties. The book tells you how often she bet 3 in those ties altogether. Subtract to find how often she bet 3 on the other side, which is how often she was wrong over there.

Do the second line exchanging 1 and 2. Now you know the entire return on the six little ties. Just the four shillings on 66 can still get away.

<details>
<summary>One addition instead</summary>

Keep a running account starting at ten. On the twelve little slips subtract one for every bet on 3.

* For the trial on 62 add one for each answer of 3 and subtract one for each 2.
* For the trial on 63 add one for each 3 and subtract one for each 1.

The balance pays the twelve.

For example, on the first line let x, y, z count answers 1, 2, 3. The number of card-three successes is z − (5 − x)/2. Double that number, add three and take off the number of actual bets on 3 in those first three ties. Since x + y + z is seven, that’s five plus z minus y, less the actual bets on 3.

</details>

## Just one whole slip

The last four bets come in two identical pairs. If they’re all the same, two win. Otherwise two ones, two twos. The four slips will be either all right or all wrong.

Save any one of the four, with its bet. Call the place of the frame after picture two on that slip **the mark**. We need just two other counts. How often was the frame at the mark after two on a 51? And on a 31?

~~~text
51       11  11  11  11  11      10  10  10   13
31       11  15
~~~

These are the first **two** exposures on those bills. On 51, five or more ticks tell you that 11 takes you to the mark. Fewer than five and it doesn’t.

If you got five or more, cross out **one** tick on 31 for the 11. If there’s a tick for 15, your saved slip is from 156 and the child held card 2. Otherwise it’s 406 and card 1.

There’s one thing to check. Could 15 and 40 have left the frame in the same place? Yes, but each has the same third picture, 6, and the customer has the same fourth. We’d have had four identical bets.

So that one slip settles all four.

## Seven places

One chart. Two switches behind the counter. Set both before opening.

~~~text
                    Place
At four      A  B  C  D  E  F  G
    0        1  2  1  2  1  2  1
    2        1  2  1  2  3  3  3
    3        1  2  1  2  3  3  3
    5        1  2  1  2  1  2  2
    6        1  2  3  3  1  2  3
~~~

Picture one shows 1, 2, 3 or 4. Go to **B, E, F or A** respectively.

Picture two. In the dark stay put. On a light move A to C and B to D, leave E and F alone.

Picture three. Use the left or right keys according to the first switch. Read across from where you are. For a star use the second switch.

~~~text
              Lose twelve          Win twelve
Picture       0  2  3  5  6        0  2  3  5  6
  A           E  E  E  E  *        A  A  A  A  *
  B           F  F  F  F  *        B  B  B  B  *
  C           A  C  C  A  A        A  G  G  A  A
  D           B  D  D  B  B        B  G  G  B  B
  E           E  C  C  E  E        A  C  G  A  A
  F           F  D  D  F  F        B  G  D  B  B
~~~

Second switch. **Stay** for the four shillings, **exchange A and B** to lose them.

The only starts that come to a star are 406 and 156. They occur only on 66, twice apiece. The second switch exchanges their finished places. Even if you record every last answer, or the finished place itself, the sorted books still agree. Every single position **before** the last move has stayed just as it was. What’s changed is which end went with which beginning.

The takings are **90, 94, 102, 106**. The green cloth uses the last two settings.

### Why seven for the same chart?

Even with the glass out, ask what a place must be able to tell you about two possible fourth pictures following the same start. Require the one chart to serve both the 90 and the 106 days.

* After 240 she must bet 1 at a 6. At a 3 she must be able to bet 1 on one day, 3 on the other. Two places.
* After 315 she must bet 2 at a 6. At a 2 she needs both 2 and 3. Two more.
* After 223 she must bet 3 at a 6. At a 3 she needs both 1 and 3. After 353 she must also bet 3 at a 6 but now needs 2 at a 3. Three more.

That’s the rent. If she’s allowed to change the chart between days this argument won’t charge her seven.

---

The [checker](../stage/keep-the-change.py) has the pile counts and all starts relevant to the frame. To check the sorting as well, give it a dash as its argument and the two lots from [Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8174840219) on standard input, all sixty numbers including repetitions. Python 3.10 or later, assertions on.
