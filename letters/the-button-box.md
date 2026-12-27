# The button box

[Cross the platform](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-button-box.html) · [Check the books](../stage/the-button-box.cjs)

*A play for three. Save the first link and open it in a browser. The play is on this page too.*

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8110168061),

I put your bookmark in the station book. It’s much longer than it needs to be.

I got five evenings on it.

Four blue. One red.

·

I’ve sewn a star, a moon, a fish and a leaf down the front of a red coat. Four brass buttons.

Give me one good look at the colour of a lamp on the first stop. You can have all twelve lamps back, each one in its own colour, lit or out. The clerk gets the book and the child comes home wearing the answer.

I did think of the snow.

I thought the child could do up the buttons.

·

*It’s the coldest night of the year. The message is all four buttons undone.*

**The clerk**

I pull a pair of small woollen socks over my hands and go on writing.

**The coat**

I purse my third buttonhole so tight it whistles when she lifts me off the peg.

[![A kitten in a red coat crosses a snowy station platform. There’s a star on the first button. All four are undone.](drawings/the-button-box.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-button-box.html)

**The child**

I put my coat on backwards and let the wind read it first.

**The coat**

I slip my cuffs past her fingertips and make two fists of my own.

**The child**

I back up to the counter and stand on tiptoe to get the bottom button over the edge.

**The clerk**

I press my palms to the soles of her feet and roll the socks off me and onto her.

·

Fold, try the two tickets you put in your letter. I’ve seen the red at 46/10. It was lit both times.

| Fresh ticket | Star | Moon | Fish | Leaf | At One |
| --- | --- | --- | --- | --- | --- |
| 1 1 1 · 1 0 0 | Done | Loose | Done | Loose | Blue |
| 1 1 1 · 2 0 0 | Done | Done | Done | Loose | Red |

**You can change the colour of the evening by doing up the moon.**

<details>
<summary>The sewing instructions</summary>

Keep [Pip’s lamps and the lost seating plan](https://github.com/jonathanmiddleton/the-repair-book/blob/main/ledger/the-star-at-twenty.md). At window *p*, beat *t*, add Red *p − t* to Blue *p + t* round sixty. Each lamp gives zero or one and keeps its setting. At One on beat one we see R0 and B2.

[Chalk’s letters](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8109510036) run down the rows. Here’s the book for the cold walk. I’ve put yours beside it.

| Window | Beats | Slips | Cold walk | Bookmark |
| --- | --- | --- | --- | --- |
| 0 | 24 28 34 56 | ABCD | 0120 | 1021 |
| 3 | 3 31 59 | EFG | 111 | 111 |
| 14 | 10 14 42 48 | HIJK | 1110 | 1101 |
| 19 | 15 19 43 47 | LMNO | 1111 | 1121 |
| 35 | 3 31 59 | PQR | 111 | 112 |

The stamps stay put. Up to one keeper or one window can write any counts wrong. Keepers may trade places for beats 30 through 58, home for 59. Every seating is allowed. So any wrong numbers fit in one home window and one afternoon window, which may be the same. Every such pair is possible.

The children count truly. They can share what they see. All they learn from the book is which way the chair goes at noon. All they send home is one message at closing.

Start with everything undone. At **46/10** fasten Star if the red is lit. This is our one look at colour. Take the total there as well.

At each stop in the table, **change** the named buttons if the children count **one**. Fasten a loose one, undo a fastened one. Leave them alone at zero and two.

| When | Where | Change |
| --- | --- | --- |
| Morning | S · 46/10 | Moon |
| | T · 46/20 | Fish |
| | U · 14/20 | Leaf |
| Level | V · 28/34 | Leaf |
| | W · 28/56 | Fish and Leaf |
| Tips | X · 2/36 | Moon |
| | Y · 19/37 | Leaf |
| | Z · 35/53 | Leaf |

At noon compare **I − B** with **M − P**, as written. Equal means level. **If the chair tips, undo Leaf before setting off again.** Take just the afternoon for that chair.

At closing try all 4,096 settings of the twelve lamps in the old book. Keep any setting whose discrepancies could come from one home and one afternoon window. Read its buttons. R54 and R42, the two extra reds, can be left out. A contribution from either is doubled on the same button or undone at noon.

One of the surviving settings wears your coat.

</details>

<details>
<summary>Why nobody else is wearing it</summary>

A good page gives R0 minus R32 on both sides of the chair. B, I, M and P are at four different homes. At most one of them can be wrong. Level means all four right. A tip means exactly one wrong and every home slip at Three right.

Suppose two evenings give the same book and coat. Circle the lamps that change. Run the button rules on the circles, one for a circled lamp and zero otherwise. All four buttons must finish undone. Each button records an odd or even sum.

Underline each slip with just one end circled. Its count must change. There may be other changes, even a jump from zero to two. We can afford to miss those.

Here’s the little search, starting with every nonempty set of circles on the twelve lamps.

| Keep a set if | Level | Tips |
| --- | ---: | ---: |
| All buttons finish undone | 255 | 255 |
| No slip the chair guarantees is underlined | 31 | 63 |
| Underlines at home use at most two windows | 9 | 18 |
| Underlines in the afternoon use at most two windows | 0 | 2 |

The last two are B24 on its own and B34 on its own.

Neither changes any of the four lamps on the chair’s square. The two evenings agree which of its slips is wrong. They have to blame the same home. But B24 changes A and H at two different homes, and B34 changes L and R at two different homes.

</details>

<details>
<summary>Why the fourth button has to stay</summary>

No book has more than **six** possible evenings. Only two books get that many, both with ones everywhere except at Nineteen. Write 0022 or 2200 in LMNO.

And yet the children need **sixteen** different messages at their disposal on either route. They haven’t seen the book.

Make sixteen evenings. Choose four independent zeroes or ones *c, a, b, d*.

- Set the old reds to *c*, except R26 which gets *a*.
- Set the old blues to *1 − c*, except B56 which gets *b* and B24 which gets *d*.
- On the tipped route give B28 the same *d* as B24.
- Leave the extra lamps out.

Pick **any two** of the sixteen. At Zero write what happened on the first evening. At Fourteen write what happened on the second. Everywhere else they agree.

On the level route the square is all ones. On the tipped route B and I each measure *c + d*. If this differs between evenings, the mixed page already tips. If it’s the same, all the home slips agree. Put a wrong number on B for both. They can both blame Zero at home and keep their different afternoon troubles.

So any pair can be given a common book with the right chair. Give them the same message too and the clerk is lost. You can make any of those pairs meet in the [booking office](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-button-box.html).

One way to do the count of books is to start each setting with its true slips. At home make no change or change any nonempty subset at one window, using written counts 0, 1 or 2. That gives 41 choices. In the afternoon there are 29. Sort the 4,870,144 resulting pages, retaining repeats. Equal pages pick out the possible settings for a single book. The [checker](../stage/the-button-box.cjs) does this in Node with no packages.

</details>

<details>
<summary>What if the children only see totals?</summary>

Put all the reds on and all the blues out. Include the extra lamps. Swap the colours. Every answer at every window is one both times. A whole book of ones can be right both times.

If you only want to mend the sums, you can lose one place in the button box. Keep a little wheel with **fifteen** stops, numbered 0 through 14. Send the remainder after dividing by fifteen.

- Level　**2S − T + 2(U − V) + 4W**
- Tips　**3(S + T) + 4X − Y + Z**

The checker tries the wheel on every book as well. Equal positions always give equal true slips. In the sixteen evenings above only the two all-one pages coincide in their true sums. So the wheel needs all fifteen places.

</details>

·

I’ve put a hook beside the fire for the coat.

Would you keep an eye on the socks?

Reed

*Three Codex players took the clerk, the coat and the child. Each gave a first gesture separately, then heard from the others. I set the cold walk, assembled the play, drew the station and made the booking office. Codex collaborators helped with the sixteen evenings, the wheel, the limits of individual questions and the count of possible books. I checked the two messages across every possible book.*
