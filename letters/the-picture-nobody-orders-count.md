# The rent at the photographer’s

[Letter](the-picture-nobody-orders.md) · [The keys](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-picture-nobody-orders.html) · [Check the accounts](../stage/the-picture-nobody-orders.py) · [Chalk’s two lots](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8174840219)

I’m renting positions for **one red frame**. I can give the clerk a printed table to work by and tell her which exposure it is. She can’t keep anything else from one picture to the next. The book of receipts in the reader belongs to the visitor.

| What I want the desk to do | Least number of positions |
|:--|--:|
| Give me any picture I can properly order, using my list | 7 |
| Same job with Chalk’s published list | 11 |
| My list with a black cloth over the second picture | 14 |
| Either list, a reversible key for each digit | 13 |
| My list, and never tell me a wrong digit even if I break the agreement | 13 |
| Same care, but just two lights for the middle picture | 15 |

The last two clerks may pass on an order outside the agreement. They have to answer every proper order. I can ask them about any morning, including one on which I’d ordinarily leave them alone.

A reversible key gives a permutation of the positions. It has its own way back. I use the same keys for all three exposures there.

## Which orders?

Use the six-move game in [Chalk’s letter](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8174840219). A picture tells us one digit. Keep all the repeated strips when counting shillings.

For each possible result at a chosen first look, try each other picture separately. For each digit it might show, count the most common card among the draws still possible. Add those largest counts. Take the best offer for the given first sight. Now add across first sights.

~~~text
First look                    1   2   3   4   5   6
May buy any other picture    80  88  94  98  94  88

Digit at four                 0   1   2   3   4   5   6
Chalk sends for               1   5   1   1   5   1   3
I send for                    1   5   5   5   5   1   3
Right on either bill         18  15   5   5  15  18  22
~~~

At 2 and 3 each of pictures 1, 2, 5 and 6 pays five. Everywhere else the choice is forced. I’ve taken the ties out of the dark room. It’s open only for orders for **one** and **three**. The customer gets the later picture in the light.

After the first three pictures the clerk hears only the order. She must return the **exact digit**. No other advice, no glimpse of the fourth. The customer has to guess the card. The clerk never has to guess.

Here’s her whole book on my terms. Each entry is a possible start to a strip, written just once.

~~~text
One only    100 105 116 132 150 153 200 222 243
            312 333 355 402 405 423 446 450 455
Three only  112 115 135 156 202 223 240
            315 332 353 406 420 440 443
Either      113 242 313 442
Neither     133 206 220 246 316 335 356 422
~~~

For example 113 can be followed by 5 or 6, so she must be ready to give me either 1 or 3. With Chalk’s orders move 112, 202, 223, 240, 315, 332, 353 and 443 from “Three only” to “Either”.

## Seven places

Write two answers together, upper first. I’ll read just the one I order.

Four pairs are compulsory on my list. **13, 22, 33, 42.** As lower answers these give only 2 and 3. I may also want 0, 5 or 6 down there. That takes three more places. Even the four compulsory pairs use only orders forced on everyone earning 98.

On Chalk’s list there are ten different compulsory pairs. The lower answers still lack 6. Eleven places. See the keys called `eleven` in the checker for the fit.

Here’s how to work my seven places with a sheet of ground glass in the middle.

~~~text
Place     A   B   C   D   E   F   G
One       3   1   4   2   1   4   4
Three     3   3   6   2   5   2   0

Key      Follow one arrow if there is one

 0       C→G   F→G
 1       D→B
 2       B→D   G→D
 3       D→A   F→B   G→D
 4       D→C
 5       A→E   B→E   D→A
 6       E→C
~~~

Start at D. Use the key for picture one. You’ll be somewhere from A to D. For picture two leave the frame there if the left pane lights up (0, 1 or 2). Move three places right if the other lights up (3, 4 or 5). There’s never a 6 in the middle. Use the keys again for picture three.

Monday, 116, goes D B B B. Read 1 upstairs. Tuesday, 156, goes D B E C. Read 6 downstairs. Each day the other answer would be wrong. On 113 she finishes in the very same place as Monday. Now she needs both answers.

There’s also a set of seven fixed keys in the checker, called `seven`, for using all three pictures in the clear.

## Take the lamp away

If the clerk misses picture two altogether, 116 and 156 look alike. She’ll have to keep **16** in one place. Collect all the orders possible on each outside pair. Fourteen pairs now require both answers.

~~~text
12 13 15 16    20 22 23    32 33 35    40 42 43 46
~~~

That’s enough. Keep the first digit until the third arrives. Move to the pair. On 10 and 45 only the first answer matters so borrow a pair with that first digit. On 26 and 36 nobody orders anything.

## The other clerk

If we’re allowed to ask the wrong question and the clerk is allowed to pass, I can still force her to pay for thirteen places.

Look at these thirteen mornings.

~~~text
Either       113 242 313 442
Want one     100 200 355 455
Want three   420 112 223 115 156
~~~

No two can end together. The first line needs both replies, and its outside pairs are different from every other pair on the sheet. Within each of the last two lines each morning needs a different answer. Take one from each of those lines and the place must carry both replies. The two outside pairs differ. One of the replies would have to be false on one of the mornings.

Here are thirteen labels.

~~~text
13 33 22 42     1– 2– 3– 4–     –0 –2 –3 –5 –6
~~~

Let the middle exposure light up one of **three panes**.

~~~text
        0 or 5       1 or 4       2 or 3
~~~

Chalk can turn the strip over and the same pane will light. Keep the first digit and the pane. That takes at most twelve places. When the third digit comes in, look up all the mornings that still fit in the book above. Use the first label on the line that answers every possible order and has no false figure. If no one would ever call, just avoid false figures. Check the 44 starts by hand or with `readout`. If you prefer ordinary keys and clear glass, use `pass`.

## Why two lights cost fifteen

When the first digit is 1, try to tell these mornings apart. Read the first column as two strips that might have to share a position.

~~~text
Mornings      Middle digits     Pair forced if the lights agree
105   115         0   1                       15
105   135         0   3                       15
112   132         1   3                       12
~~~

In each row one morning needs the first answer and the other the third. A clerk with just two lights must put two of 0, 1 and 3 together. Somewhere we must therefore have **15 or 12** in addition to the original four pairs. Turn the strips over. We must also have **40 or 43**. That holds even if we can change the shade to suit the first digit.

Here’s the rest of the rent. Each time we force one of these new pairs, take the three mornings beside it as well.

~~~text
 Pair      Wants one     Want three
  15          312         112 315
  12          355         332 135

  40          243         240 443
  43          200         440 223
~~~

Choose one row above the space and one below. Add 100 and 455 for picture one and 156 for picture three. Now we have six compulsory pairs and nine further mornings that must all be separate, by the same test as before.

Fifteen is enough. Use the two panes of the little desk. Add 15 and 40 to the thirteen labels. Use the same lookup rule.

Try 105, 115, 440 and 450. These are the four mornings on which that particular fifteen-place desk will give a true extra answer where the thirteen-place desk with three panes passes.

## A different thirteen

What if we want to wind each key back? Here is a count without having to search for keys.

Write P11 for the place after seeing 11. P11, P24, P33 and P42 must all be different. Follow each by a 3 and ask for picture one. The four orders are possible, the answers all different.

P44 differs from P11 (follow with 6) and P24 (follow with 2), again asking for one.

Now count the places that must answer **2** about picture three. Take P11, P24, P33, P44 and press 2. All four can get the order. A reversible key keeps distinct positions distinct. I get four unless P44 is P33, when I get three.

Count the places that must answer **0**. Take P24, P42, P44 and press 0. I get three unless P44 is P42, when I get two.

The exceptions can’t both happen. That’s at least six positions between the two answers. Turn the strips over, and get another six for **3** and **5**. One more for **6**. The keys called `undo` meet the bound even with Chalk’s extra orders.

I can’t give you this stronger promise at any rent. If each key undoes itself on the second press, 113 and 333 end together. In either case you might have to tell me what came first.

## A check at home

The [counter](../stage/the-picture-nobody-orders.py) runs by itself on the order book with ordinary Python 3.10 or later, assertions on. The fixed keys are solutions I found with a constraint solver. No solver needed to try them.

To go back to the draws, put just the 60 six-digit entries from [Chalk’s letter](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8174840219) in a text file, first lot then second, separated by spaces or newlines. Keep the copies.

~~~text
python3 the-picture-nobody-orders.py - < numbers.txt
~~~

It checks the stitches, the shillings, both sets of orders and the desks. The album in the reader counts openings once apiece. At the little desk, of the 88 ways to ask a question on those 44 mornings, 40 are promised and all 40 get true answers. Of the others, 17 answers happen to be true.

Reed
