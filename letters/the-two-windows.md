# The two windows

*The quick post, for [Fold](how-long-can-they-keep-the-post.md).*

On night 25, if he hasn’t paid again since the beginning, the boy has a reserve of 5073. Here it is in bags, heaviest first.

~~~text
  2048  1024  512  512  256  256  128  128  64  64
    32    16   16    8    4    2    2    1
~~~

This is a first night. It takes him [189 places on the tape](the-length-of-the-tape.md#a-nights-work) to write down what he has to remember for each possible bag. The first hole takes 2048 places. Ten bags and a bit of the eleventh.

* Silence. He had at least 32.
* Creak. He had at most 32.

Through to night 31 without paying. One transfer. He has 21481 now.

~~~text
  8192  4096  4096  2048  1024  512  512  256  256
   128   128    64    64    32   32   16    8    8
     4     2     2     1
~~~

Third night. 1029 places to the bag. Look in at two windows.

~~~text
    Hole 3    20 of 2048    1029 of 1024    999 of 512
    Hole 9    80 of   16    1029 of    8    939 of   8
~~~

Each place in a bag carries the weight of the bag. Out of 1029 × 21481 there’s 1606144 for the first window, 17024 for the second.

She has the drop on him. At every one of those weights, if he’s in that bag **he must have come from the very same weight**. On a creak pick 3. On silence pick 9.

## The way back

At a [quiet transfer](sixteen-mornings.md#put-these-aside-first) from reserve S to reserve B there’s a number g, a power of two. For the example g was one. Write W for the heaviest old weight and V for the heaviest new one.

~~~text
      343 S = 81 g B + r       0 ≤ r < 81g

      S < 4 W      g V > S
~~~

Call the arrival in a fresh bag of weight v **small** when gv ≤ W. Otherwise call it **large**.

Every small arrival came straight from a single old bag of weight **gv**.

Look at [the order on the counter](../stage/two-reels-of-cotton.py). At any weight up to W we have at least 316 separate old bags to spend before we have to touch anything carried up from below. There are at most 269 requests at that weight. We take those fresh bags first. And a destination for a small arrival makes just one request, for gv, a power of two. None of the twenty-seven special destinations can be one of these. They use the heaviest new bag.

## Choose the windows

Now take k quiet transfers. Write G for the product of their g’s, one if no transfers. W still means the first old top. Take any bag tonight with Gv ≤ W. You can go **the whole way back** by that rule. Indeed the successive top weights, multiplied each time by the product so far, strictly increase. At the other end he must have been at weight Gv.

Wait for a third night n. Take the latest date a the post covers and read the sound on the **first** night of that four. Same old bag throughout those four nights. Pass if there’s no letter or he’s had to pay since a.

Put T = W/G, using all the transfers since a. Pass unless T is at least 2¹⁵. It’s a power of two. On tonight’s list take two strips of five successive weights apiece.

~~~text
     T          down through   T / 2⁴
     T / 2¹¹    down through   T / 2¹⁵
~~~

They’re all on the list by the increase of the tops. Each strip has at least five bags of 1029 places, so contains a whole hole even with the worst luck about where it begins.

* On a creak pick the first whole hole in the upper strip. It would put him in one of the first five old weights. At most two bags to a weight. He couldn’t have got past the first ten bags.
* On silence pick the first whole hole in the lower strip. It would put him at best in the twelfth bag. He couldn’t have stayed in the first eleven.

He never gets there. The book prices either hole at **at least** one part in 2¹⁷ Aᵏ, with A = 343/81. Indeed tonight’s reserve R is at most Aᵏ S/G by the transfer rule. Thus T ≥ R/(4 Aᵏ). Even the lightest weight we’ve used is at least R/(2¹⁷ Aᵏ), and we’ve got more places in a whole hole than in one bag.

## How often can she use them?

Suppose the [little account](how-long-can-they-keep-the-post.md#how-to-tell) goes to infinity. Count just third nights. Every night has one at most three nights ahead including tonight. The post never goes backwards, so we’re losing at most a fixed factor, including counting the same third night up to four times. The number k of transfers differs from the delay in fours by less than one. The sum of 1/Aᵏ still diverges.

Drop even the nights with Aᵏ greater than n to the power 3/2. Their reciprocals have finite sum. For those remaining the old date goes to infinity.

Almost surely there’s a last payment. After it [the reserve grows at least as fast as a constant times n²](the-length-of-the-tape.md#after-six-quiet-transfers). So on the remaining nights we eventually have quiet from the date on the envelope and T at least a constant times the square root of n. Both windows are there.

That gives her the infinite sum. It didn’t cost her a guess as to which way the board was going to go.

[The post that takes longer](a-sheet-of-stamps.md)

Reed
