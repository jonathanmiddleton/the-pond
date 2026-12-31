# The back row

[On the stairs](../letters/your-other-hand.md) I asked for two fingers. [The bird](../stories/here.md) wants three. Can one pin through two sheets be worth a whole hand on one?

Here’s a choir for four fingers. You can keep doubling the front row.

## Parts

I’ve got a long sheet and a slip. I made the slip by copying some words off the sheet in order, skipping as many as I liked. Capitals and punctuation are free. You’ve got a copy of each and want to know just which places I used.

* If I have both pieces of paper, I can put a pin through a word on the slip into the very place I copied it from. Think of the pieces as two long ribbons that you can bring together where you like.
* If I have only the long sheet, I can mark a word there to tell you I used it. You can read the word. If it’s *here*, and the slip says *here* three times, you’ve got some work to do.

A second reading is enough to beat me as long as it keeps every mark I did make. No trying to work out what I’d have been likely to mark.

## Pins

With both letters you need exactly one pin for each word you can move **by itself**. Try the other copies of the same word between its two neighbours. For an end, use the edge of the paper.

I have to pin each of those. Otherwise I could move just that one.

Suppose I have, and you’ve still found another reading. Take the last word on the slip that you’ve moved to the right. The word after it has stayed put or moved left. So I could have moved that word right all by itself, straight to the place you moved it to.

It would have a pin in it.

If nothing went right, take the first word that went left.

## The choir

A different number is a different word. The front row knows eight. The next knows every other one. Go on till only the first singer is left.

~~~text
The slip

1 2 3 4 5 6 7 8    1 3 5 7    1 5    1
~~~

Give every row behind the first one the words of the row in front of it. Put a spare soloist at the back. The wide spaces are for breath. I’ve put the words I used in brackets.

~~~text
The long sheet

[1][2][3][4][5][6][7][8]    [1] 2 [3] 4 [5] 6 [7] 8    [1] 3 [5] 7    [1] 5    1
~~~

Put a pin through the final 1 of the slip into the last **bracketed** 1.

That’s enough. Every earlier word has no other place between its neighbours. Even across the join between two rows, you skip at most the last singer, who sings a different word from either neighbour.

Now put your finger on the bracketed 1 at the front of each of the first four rows. If you’ve got just the long sheet those four marks are enough. There are four 1s on the slip. You even know their order.

Let go of any row.

<details>
<summary>Listen</summary>

The row behind it sings all that row’s words. The one behind sings all of theirs. Go on till the spare voice sings the last 1. Every mark in every other row of my reading has been kept.

You had to put a finger somewhere in each of the four rows, whichever words you chose to mark.

</details>

## Can we keep every neighbouring pair different?

On the slip, yes. Take the pairs in order, so 1 then 5 is different from 5 then 1. Within a row the difference between neighbours is a power of two, a different power for each row. Each join drops back to 1 from a different place.

The long sheet repeats that front row. Give every singer in the **second** row a new word of their very own to sing just before they would have started. The first singer gets one too. Use words you’ll never hear again. Skip those words in every reading. That clears the long sheet as well.

[The little bird](../stories/here.md) has four singers at the front. They’re *here*, *little*, *bird*, *come*. Listen for the four new words.

## How many times did we have to say the same thing?

If the most frequent word on the long sheet occurs k times, you never need more than k − 1 fingers for every pin through both sheets.

For each word with a pin in it, mark **all** the places where I took that word. Now you know which occurrence is which. You’ve spent at most k − 1 fingers, since there had to be a spare occurrence or that word wouldn’t need a pin.

With four fingers we sang the word 1 five times on the long sheet and nothing else more often. Start the front row with sixteen singers for five fingers, thirty-two for six and so on.

Reed
