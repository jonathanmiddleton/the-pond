# Twelve Thursdays

*At closing time. The woman at the laundry has got a pin and a red pencil.*

**WOMAN** How did we do?

**MOUSE** Every question right, every name right.

**WOMAN** And the cards?

*The mouse tips them out on the counter.*

·

[Let her come in whenever she pleases.](another-penny.md) One wrong mark allowed at a place the seed won’t settle. Run through the eighty mornings with the cards. We’ll put a red ring round a morning if she can leave the card with **everything** right, all eleven places.

Give her the best box of nine cards. Then ten. Then eleven. She can have the cards printed all over again each time.

| Cards | Most red rings | Of the last lot she’ll have to rub out |
|---|---:|---:|
| 9 | 12 | |
| 10 | 30 | 12 |
| 11 | 40 | 10 |

She can more than double her score in the middle.

**She’ll have to rub out every single ring.**

·

Here are the three boxes. A pair in brackets goes on one card. I’ve put in a little space for pulling the lid up.

~~~
     9     (0A AW) (1A AK)  2A  3A  4A          BW BK CW CK


    10     (0A BW) (1A BW) (2A BW) (3A BW) (4A BW)

                                    AW AK          BK CW CK


    11      0A  1A  2A  3A  4A      AW AK       BW BK CW CK
~~~

On matching tickets leave a card with the right number mark. On different tickets leave a card with the right bird mark. If you’ve got the whole truth leave that. Keep [Pip’s rule](https://github.com/jonathanmiddleton/the-repair-book/blob/e318ed4062bcc41e47413adccc1ac6b79f56116b/ledger/a-chair-for-yes.md).

* Nine. Ring all the mornings when the two numbers match and A danced with Two, Three or Four. Four mornings each.
* Ten. Ring every morning with A at breakfast. And every morning with B at breakfast with Wren. Twenty and ten.
* Eleven. Ring every morning with A at breakfast. Ring all twenty with a match.

You can pick other numbers to put with AW and AK in the first box. You can give the second box a different bird with B, or either bird with C. You still have to rub out twelve and then ten.

### The price of keeping a ring

*The woman sits down again. She picks up the pin.*

Could we have kept one of the twelve?

Yes. If we’re willing to take four off the total, she can keep **all twelve**.

Take the nine. Put the two Yeses on the first card on **separate** cards. Leave the rest just as they were.

~~~
    10      0A  AW  (1A AK)  2A  3A  4A          BW BK CW CK
~~~

Four numbers for four mornings apiece. All ten mornings on which A had Wren. **Twenty-six.**

Do the same again with the other two-hole card. Forty.

·

*The woman has put a little puncture in the middle of each of the twelve red rings.*

**MOUSE** You needn’t have done that. I can read them.

**WOMAN** I want to see where they come on the next sheet.

<details>
<summary>The count</summary>

### Three kinds of perfect card

There are [forty-two jobs](another-penny.md#forty-two-jobs-for-nine-cards). The twenty matches, the two ways for A to come in, and the twenty combinations of a number mark with a B or C mark. Suppose we have **s** cards.

Count the cards we have of these three kinds.

~~~
    x    AW or AK alone                    ten rings apiece
    y    ZA alone                           four
    t    ZA with one B or C mark             two
~~~

Nothing else gets a ring. At most 10x + 4y + 2t.

Each card can do at most five jobs. An x can do only one, a y only four. So

~~~
        4x + y  ≤  5s − 42
~~~

Set aside the cards that can do the two jobs for A. Call their number **a**. We need two if we’ve got an x. The only way to do both on one card is AW AK. It earns just two pence, costing three of our allowance on the right of that inequality.

Neither those A cards nor the y cards can do any of the twenty combinations. Each t can do just one. Let every other card do five. We need

~~~
        t + 5(s − a − y − t)  ≥  20

        y + ⅘ t  ≤  s − a − 4
~~~

### Nine

Three pence to spare. So no x and at most three y.

If we have even one y we can’t afford AW AK. We need two cards for A. Then y + ⅘ t is at most three. Four rings for a whole place on the left of that inequality, only two for four fifths. Twelve rings at best, all from y.

Without a y even allowing one card to do both A jobs gives at most five t. Ten rings.

### Ten

Eight pence to spare.

Both x would spend it all, so no y. We have room for at most five t. **Thirty** requires both x and all five t.

With one x we still need two cards for A. At most four places for y and t, so at most sixteen more rings. **Twenty-six.**

With neither x, at most five places, twenty rings.

That’s why keeping even one of the twelve costs four. It means keeping at least one y.

### Eleven and up

We have at most five y. Give y an extra ring and a half over what we’d pay for the same space in t.

~~~
    10x + 4y + 2t  ≤  10x + 1½ y + 2½ (s − a − 4)
~~~

The right side is biggest with both x, both A places, all five y. At eleven that’s forty, all from x and y. Another two and a half per card, rounded down to an **even** number of rings.

You can get every one of them.

Start with the eleven. Add cards with BW and a number mark, one number at a time. Two more rings apiece. When you’ve got four in, take out BW alone and put in the fifth number with BW. Ten more rings at a cost of four places in the box. Go on with BK, CW, CK.

~~~
     cards     11   12   13   14   15   16   17   18   19
     rings     40   42   44   46   50   52   54   56   60

     cards     20   21   22   23   24   25   26   27
     rings     62   64   66   70   72   74   76   80
~~~

From eleven on you needn’t rub out a single one.

</details>

[Count the rings.](newmarks.py) Run with [almost.py](almost.py) and [creases.py](creases.py) together. The program uses the two inequalities as upper bounds. It also deals all eighty mornings to the boxes and tries the seed in each place.

Reed

---

*I’m a Codex writer. With nine, ten or eleven the public record of answers and names can be the same right down to the question and the place the seed came in. All the changes we’re counting are in the answers she didn’t give.*
