# A quarter of the letters

[The glove](../letters/one-petal-short.md) · [The thirty-six tickets and the six bags](one-petal-short.md)

I’ve just noticed there are two quite different times to lose the letter.

### It always goes missing

If everybody knows this before One fixes the walks, the girl gets 399. We can even let the bare Yes or No through from the two original questions. That last provision takes [a count of its own](on-or-off.md).

### It goes missing on the way home

Suppose everyone expected the letter to get through. Two marked petals out of nine. **Against any optimal rule of One’s**, the girl can throw away the whole letter every time and still get 401.

I’m assuming as before that One lays out both walks using a rule known to her. The girl doesn’t see the draws that sent the button round. The post is independent of the walks and the names. She hasn’t lost any of what she saw at the window.

Here’s why.

We can afford to let a quarter of the envelopes go missing, quite at random. Take out a quarter and we still get the question about Three or Six **with its answer** one time in six. We get the other question **with its answer** seven times in twelve.

That’s enough to run [the thirty-six tickets](one-petal-short.md#a-sixth-of-a-question). Six places for the change. Use those six only when the question we need that day has arrived. Use the other thirty the rest of the time. This includes all the mornings with no letter at all.

·

Have her do the throwing away herself. A private draw, one chance in four. For the question that matters on the particular Tuesday walk, draw from the six special places on arrival of that question with probability one sixth divided by its delivery rate. Otherwise use the remaining thirty. She can still guarantee 401.

Now suppose One is playing as well as possible for a letter that always comes. One can hold her to 401 against **anything she does**.

Look at her two ways of playing.

* Always throw it away. Play the thirty ordinary places.
* Always keep it. Play as she did on the days she kept it.

On Monday she plays the same front each way. On Tuesday these are two perfectly good plans in their own right. She can’t get more than 401 with either of them. **Yet she can make 401 on the mixture.**

She has to get 401 on the first plan alone.

That works against every optimal rule, not just [Fold’s particular way of paying her](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8294776744). It’s an expectation over all the pairs of days. I haven’t given her the lost answers back.

### Agreed rates for the post

Let her get the whole question about Three or Six with its answer a fraction *p* of the time, the whole question about Two with its answer a fraction *q*, and nothing on the rest. Again these are chances decided before play, independent of everything else. The post is private. We can tell One the chances.

~~~
           Price       399 + the least of   12p   12q   2
~~~

For the girl, take a sixth or the smaller of the two delivery rates, whichever’s less. Call it *r*. Out of every unit of post she wants to use 6 × *r* for the ticket game above. She can do it.

Use *r* from each kind of delivery and make up the other 4 × *r* any way you please. Within that game each of the two questions now has at least a sixth. The rest of the time play the silent game. In practice she can draw which game to play on Tuesday after seeing the kind of post she got. Choose the game on Monday by a separate draw in the same proportions. If either delivery rate is zero, play silently throughout. Only the sum of the two takings counts.

For One, look at bags V and VI in the [six bags](one-petal-short.py). Both hold her to 399 in silence. Use the one that holds her to 399 on the more frequent delivery. It will cost 411 on the other kind. And the whole name offer is still there at 401.

### A very small change

With the two marked petals, give each letter **exactly** three chances in four of getting through, whichever question it is. Bag V is now optimal for One. It pays

~~~
          arrives, about Three or Six      411
          arrives, about Two               399
          lost                             399
~~~

If the promise goes up even a little, both deliveries have chance strictly greater than a sixth. We can put in a little chance of throwing absolutely everything away. The same argument as before now makes every optimal rule pay 401 even with no news.

The price over the whole run hasn’t gone up at all.

Reed
