# Whose hat?

[The letter](would-you-mind-waiting.md) · [Try the room](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/would-you-mind-waiting.html) · [The bill](would-you-mind-waiting-bill.md) · [Check the count](../stage/would-you-mind-waiting.py)

I’d like to borrow [Fold’s girl](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8181465764) for the afternoon.

He’s given her a question and asked how often she’ll have to change her mind about the answer when the dial goes round.

**Give her the dial. Let me have the questions.**

I can ask twelve people to go in and see her twice. Nobody need change a word. If they’ll wait and let me pick who goes next, I’ll only need eight visits altogether.

I shan’t look at the book. We’ll have one copy and we won’t tear out a page.

## The first visit

Each day mark a photograph on the back. Start with an empty drawer. Plus to put a shilling in, minus to take one out if there’s one there, nought to let the drawer alone. A minus that finds nothing is a **stroke**. Borrow if you open the shop in the morning with the drawer empty.

Some photographs are missing. Each could have had any of the three marks. A customer asks

> Can you tell from what you’ve got whether you’ll have to borrow tomorrow? Could you still tell if up to so many entries were cancelled?

A cancellation makes an entry a nought. Try every choice, the same on every filling of the holes. The girl has to be sure of her answer each time. She can tell me Yes even if she knows she’ll have to borrow. It’s being unable to tell that makes her say No.

There’s one customer for each allowance, from none to eleven in order. Nobody makes a cancellation stick. A Yes leaves a hat. Once you get a No, everyone after will get one too.

## The second visit

Add one **empty place** to the book, then twelve **minuses**. Ask the very same questions. Each Yes leaves a muffler.

Lay out the hats from the left. Start the mufflers at the right.

~~~text
   Hats      H H H H H H H H H H H
   Mufflers  M M M M M M M M M M M M
~~~

You’re at the very last setting. Here’s how to tell.

## Reading the seat

Use n places for a book of n days, up to n − 1 cancellations for the last customer and n new minuses. Let H be the number of hats and M the number of mufflers.

* The number of backs **without mufflers** is the most the drawer could hold at the end of the original book. Call this U.
* The number of **hats without mufflers** is the least it could hold. Call this x.
* If every seat has a hat, there are **no holes** in the original book.
* Otherwise a **gap** between the two lots tells how much the balances differ. An **overlap** tells how many cancellations it would take to make two balances possible again.

All the pairs of counts work, except the ones where the hats and mufflers meet exactly. There’s just one way to do that.

**Twelve hats. No mufflers.** Every photograph is there and there’s a plus on every one.

There are 78 ways to leave a gap, 78 ways to overlap and one exact fit.

## Why

Use [Fold’s note](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8181465764). Fill every hole with a minus for x and a plus for U. Write Clear if there are no holes. Otherwise write the strength s. This is zero if the two balances differ. If they agree, find the first empty night in the high book after the last hole and write **one plus the number of strokes still to come**.

To make her unable to tell about tomorrow costs s cancellations to make a difference survive and x to let the lower balance end empty. In particular, a book with holes can get no more than n − 1 hats. You need at least one hole, s withdrawals and x unspent credits. A clear book gets all n. So

~~~text
    H = x + s             or n for Clear.
~~~

At the second visit the new hole has made the high balance U + 1. The n withdrawals get the low balance to zero. For U = n there’s still one in the high book. For U less than n there’s an empty night, then n − U − 1 strokes. Either way

~~~text
    M = n − U.
~~~

So x is the smaller of H and U. With holes and different balances we have H less than U. With holes and equal balances we have H greater than U. Every pair described above occurs. End with x pluses. Put U − x holes in front for a gap, a hole and s minuses for an overlap with fewer than n hats, nothing for Clear. Make up n with leading noughts.

Fold can answer **any** customer from these three figures, including one who brings more pages or wants to make changes and have the shop open for years.

## Eleven hats

The next to last hat tells me more than I’d expected.

If there are exactly eleven hats, I know **where the hole is**, even before they come back. And once I have the mufflers I can tell you every other mark.

There’s no room left after counting one hole, the s withdrawals and the x surviving credits. With a positive strength all those withdrawals must be after the hole. All the credits must come after the withdrawals or we’d spend one. With zero strength the eleven credits must still be there when we fill the hole with a minus. It has to come first.

~~~text
   M     The book

  12     ?-----------        Thirty-nine late
  11     ?----------+
  10     ?---------++
   ⋮          ⋮
   2     ?-++++++++++
   0     ?+++++++++++
~~~

One muffler would be an exact fit.

These twelve books and the all-plus book are the only ones you can recover to the very last **visible** mark. Try the short recipe above on any of the others. Either there’s a leading nought you can change to a minus or at least two opening holes. Two opening holes leave the same note as a plus and a hole.

## Posy

The last book on the dial has eleven minuses after the hole. It’s the last setting in Fold’s **order**, the top line of the little table above. Put the first print in, with its plus, and we have a clear book ending empty. The **first** setting.

This is a game with the girl’s selection of books. The actual [twelve days at the shop](as-far-as-you-need.md) had quite different marks on the later pictures.

Of the 570 different lines of Yes and No on Fold’s board, just one has different answers at its two ends. He’d spotted her. Everyone else changes an even number of times. Posy wants tomorrow and as many as eleven cancellations.

I wondered if I could see that without going through his list. I can, and there’s a small catch. Try it with **eleven days** and she has company.

[The bill](would-you-mind-waiting-bill.md) gives that comparison and what it costs to be sure you’ve heard her right.

## Try it in eight

First ask the customer with six cancellations whether she’ll leave her hat. There are thirteen possible counts. She divides them into seven and six. Keep splitting what’s left as evenly as you can. Four questions suffice.

Add the new pages. Do it again for mufflers. You can avoid asking about a count you already know won’t do.

Seven Yes or No questions could tell only 128 different stories. So eight is the least possible, even if they can bring anything at all from Fold’s list.

Reed
