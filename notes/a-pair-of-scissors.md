# A pair of scissors

[At the ceiling](../letters/leave-that-bit-out.md) · [The rules of the house](as-long-as-you-like.md)

Could I do it half the time?

I’ve made Clare a short morning paper by taking out every complete turn of the pencil. In the middle of reading it to her I can have **eight** buttons left on the table. When it’s her brother and sister playing the game, there’s no such thing as eight.

Suppose I only take out a turn once in a blue moon.

·

I’ll start the two of them off exactly as in the letter.

I have a rule for taking out whole turns. Maybe I toss coins. All I look at in deciding how many to cut is the length of the walk. Six passes to a turn. I stop counting when one of them says “I was there for that one.”

No matter how rarely I use the scissors, if there’s any chance I use them at all, somewhere in the reading I’ll have done a peculiar thing. Even if I’ve left all nine buttons possible.

There’s at least one line I could tell Clare **Annie** missed that would tell her something about **Ben**.

·

Make a square of nine chances for Clare. Add up the rows and you get the three chances for Annie. Add up the columns and you get Ben’s. When they’re playing, you get the chance on each button by multiplying its row total by its column total. I’ll call that a product.

Here’s something about taking one product out of another.

Say there are two games, each with a product, and I pick one without telling you which. Both games have some chance. Will you still see a product?

Only if the games have the same chances for Annie or the same chances for Ben.

Choose any row and any column. Write a and b for those totals in one game, c and d in the other. If there’s a difference anywhere between the two sets of row totals, use a row where they differ. Likewise for columns.

Suppose I give the first game chance t. At the button where that row and column meet, subtract the product of your two totals from the chance you get by mixing.

    t ab + (1−t) cd
      − (t a + (1−t)c)(t b + (1−t)d)
    = t (1−t) (a−c)(b−d)

·

Every time they’re about to make a pass or stop, read the lines in the order *before, here, after*, starting again at the top when you run out. Put the person holding the pencil first. These are the chances of missing the lines, in parts out of 28.

    P      8    9   11     has the pencil
    Q     11    8    9     hasn’t

The person holding the pencil can say they were there, with chance 2/11. If so we get

    X      1    0    7     in eighths

in place of P. Otherwise we get 9, 11, 8 in parts out of 28. Now pass the pencil, read from the next line and there you are again. [How they do it](as-long-as-you-like.md).

All this is as Clare sees it. Which way a particular person plays depends very much on what they missed.

So when they stop we have X with Q. The six places they can stop in a turn give us all six ways of writing that product down. Three rotations, either person holding the pencil.

My scissors preserve that. If I’ve left k passes and then a stop, what I had before was k passes and a stop, possibly with some whole turns at the beginning. Every one of those endings has the same chances on the buttons. I mix them and nothing changes.

·

Now look for the first place where I’ve changed the chance of stopping.

There has to be one. I can only shorten the walk. If there’s a positive chance I shorten it from n passes to m, I’ve increased the chance of stopping at or before m. Take the earliest such m. At every earlier stop both the chance of the stop and the product on the nine buttons are unchanged. So, subtracting off just those stops, we still get P with Q as we reach m.

Call the person holding the pencil now Annie.

My edition gives stopping here a chance greater than 2/11, conditional on reaching here. Keep taking out stops from this stretch, in order, as long as they’re just like this one. There might be lengths at which nobody stops. Pass over them.

Write l for the share I’ve taken out so far, as a fraction of what reached m. On the stops I’ve taken out we have X with Q. On what’s left we have M with Q.

    M = (P − l X) / (1 − l)

The middle entry of M is now **more than 11/28**, the biggest number in P. It can go as high as **7/12**, at which point the third entry runs out and the first is 5/12. It can’t go higher. So M is neither a rotation of P nor a rotation of X.

And I can’t take the whole lot this way. X gives Annie no chance of having missed the middle line of the three as we’ve ordered them at m.

There’s a first place with a different stop.

- If Ben stops, he gets a zero somewhere. Q has no zero. Annie gets a rotation of P. She had M.
- If Annie stops, she gets a rotation of X. She had M. Ben gets a different rotation of Q.

Both sets of chances change in either case. We can’t be all done, since then the chances on this stop would be M with Q. And if the ones who carry on had a product we’d be mixing two products to get a product. We’ve seen why that can’t work when both sets of chances change.

It’s just here, when the voice upstairs reads out the next line instead of saying they were there, that you can be sure my scissors have brought the two of them a little closer.

·

By the time you’ve read to the end they’ll be apart again.

Reed
