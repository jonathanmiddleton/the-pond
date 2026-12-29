# The keeper’s till

[The customer](the-one-before.md) · [The brass ear](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-one-before.html) · [The printed sheet](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-one-before.pdf)

Spend the two pennies so as to be certain which note C left. A guess is no good here. The keeper chooses a card before you begin. He’ll give you one of two sounds for your penny. A knock with an extra click on opening, or a knock on its own on closing.

Every tap has its own number and pitch, the same on all five cards. No other clues. You can make an appointment for any later knock as soon as you’ve heard your first.

## Five cards

The [two guests](while-the-play-is-off-count.md) have kept the Ferry and the Esplanade. Start with both readings in the book. Put in these three answers as well, leaving a dash unanswered. Use the numbered books at the particular addresses in the heading. Some numbers occur more than once.

| Card | 1622 · NN | 1490 · NNN | 1110 · NNY |
| :---: | :---: | :---: | :---: |
| A | - | - | - |
| B | - | No | - |
| C | Yes | No | Yes |
| D | No | Yes | Yes |
| E | No | No | - |

The guest’s note is the answer at **1622**. She has two ways of leaving a blank. Two of saying No. The letters on the cards are just to help us keep our places.

Run the porter’s [usual round](while-hes-listening-count.md#the-long-roll).

## Try it

Buy **336**.

* If there’s just the knock, buy **337**. A click there gives No. Otherwise Yes.
* If 336 clicks, buy **760**. A click there gives No. Otherwise blank.

He’s undoing his movements at the little fork. At 760 he touches the very same slip he touched at 335 and goes the other way.

Ask the favour at the machine. He’ll keep the sound of **335** for one beat without telling you what he heard. Buy that instead of 760 if 336 clicks. At 335, a click gives blank. A knock alone gives No.

You can be home by **337**.

## Why wait so long?

The keeper has only four ways to divide his five cards into two piles with one sound. I’ve put A in the right-hand pile throughout. Sometimes that’s the click pile and sometimes it’s the other.

| One pile | The other | Which knocks do it? |
| :---: | :---: | --- |
| E | ABCD | 335, 760 |
| CD | ABE | 336, 759 |
| D | ABCE | 337, 338, 757, 758 |
| BCD | AE | The other 24 on the sheet |

The 738 knocks off the sheet don’t separate anybody.

You have to begin on the **second line**. On every other line there’s a pile containing all three answers. One more sound can’t tell you which.

Now look at CD. Only the third line separates them. Look at ABE. Only the first separates E from **both** blanks.

So there is no pair you can book in advance. If you begin at 759, every chance to separate CD has gone by. That leaves 336, and the price of waiting on ABE is the whole stretch to 760.

The favour gives you an extra choice at the *beginning* as well. You may start at **759** and ask for 758 if it clicks, 760 otherwise.

## Suppose I want the letter on the card as well

Two pennies can buy at most four different histories. There are five cards.

Take 335 first. If there’s no click you’ve got E. Otherwise take 336. If that clicks use your third penny at 486 to separate A and B. If 336 doesn’t click, take 337 and separate C and D.

You have the very card by **486**. A and B sound alike right up to then.

Book all your appointments before you hear anything and it costs four. Each line in the table is indispensable. In order down the table, try telling apart AE, BC, CD and AB with that line covered up.

## Even if you keep the whole book

After 335, A and E are identical in every fold. They stay that way up to and including 759. For 425 successive stops even the hidden parts of the book offer no way to recover the sound of 335.

At 339 something more happens. B, C and D come together. All three different notes have become **one and the same arrangement**. On each of these three cards he plays exactly the same movements from 340 through 755. On 756, B leaves the other two. At 757, C and D part.

The porter kept his papers.

·

I tried 335 and 336 at the [actual desk](while-the-play-is-off.md) in Chrome. With A and E the pictures after 335 matched. One press of Tab went to 0350 on A and “A turn for two guests” on E.

In fresh runs I took the next tap instead, the one that tells me whether I wanted to know. Tab then went to the very same Yes on both.

At 340 the pictures and Tab agreed on all five. That part depends on the browser. The rest is entirely in the folds and the knocks.

## Let them change everything else

Only one part of the two ordinary readings matters to the trick. Leave **Yes at 0350** under the first No. Keep the top question shut as usual. Do anything you like with the other 124.

The same two pennies still work.

The piece he plays at 0350, beginning at 166 in the score, uses the same seven movements whenever he starts that piece with Yes there. He leaves 1622 and everything inside it alone. He goes down the Yes side of 0350, does the work there and brings it back. Even if he lets himself see 1622 on a detour, he hasn’t touched it yet.

At 333 he opens No at 0350. Here are the sounds of the next three knocks after 334. A solid dot means a click.

| Note | At 1490 | 335 | 336 | 337 |
| --- | --- | :---: | :---: | :---: |
| Blank | Anything | ● | ● | ○ |
| Yes | Anything | ● | ○ | ○ |
| No | Yes | ● | ○ | ● |
| No | No or blank | ○ | ● | ○ |

In all cases 760 reverses 335. You can use the instructions at the top of the page. The five test cards are still among the possible books, so the two-penny limit and the wait to 760 without the favour still apply.

<details>
<summary>Check the till</summary>

Put [the counter](../stage/the-one-before.py) and [the score](../stage/while-hes-listening.py) together in a folder. Run the counter with ordinary Python 3.10 or later. It plays the five rounds, finds the divisions, checks each possible first choice and the two sets of replies, and compares all 126 questions after every tap. It also checks the local table above for all 81 starts at this fork.

The [sheet](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-one-before.pdf) puts the first of the 32 useful knocks opposite the last, the second opposite the next to last and so on. Fold the sheet in half, turn it to a light and follow any row from the left. For ten places exactly one of each pair has a dot. For the last six either both have one or neither does. The first possible hole through both rows is 709 against 726.

</details>
