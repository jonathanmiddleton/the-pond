# A sheet of stamps

*For [the slow post](how-long-can-they-keep-the-post.md). The one thing I didn’t expect to need was another way of dealing the cards.*

I want to be able to name the four questions beforehand. Anything you like. Then I want to weigh up a long quiet stretch of the boy’s play, even from one particular place in his pocket.

Give me a second lot of money to do it with. He won’t have to use it.

## Four hands on a clock

At the start of four mornings he has four thirds, each 0, 1 or 2. Give him a clock with seven places 0 through 6 and four hands. Put each hand on its third, or three places further on. So nobody’s on 6.

Whatever the questions, he can always do this on [the real deals](sixteen-mornings.md#the-dials). For each question take the single difference that asks it or the pair beginning with it. The first leaves the hand on its third. The second advances it by three. We won’t be needing the three differences together.

There are sixteen ways to put the four hands down for given thirds. On the back of each put a number of stamps.

* For **any one order of thirds**, the sixteen numbers add to **1372**.
* For **any one triple of distances**, the numbers add to **324**. That is, take the three distances of the other hands from the first, forward round the clock. Keep just that triple fixed. Turn the hands round together, skipping every setting that touches 6.

So if he’s got fair thirds to start with, he can draw one of his 1372 stamps and end up with **fair distances**. There are 343 triples and 81 × 1372 = 343 × 324. Every setting gets a chance.

## The post office

For the shape of the hands turn the clock as you like and go either way round. Read the four place numbers in increasing order, keeping repeats. Use the smallest string of four digits you can get.

For the tests in the middle column read the **original thirds**, before moving the hands. Neighbours means the different thirds used are 0 and 1, or 1 and 2, exactly. Three alike means exactly three. Two kinds means two different thirds.

~~~text
    Shape         Test             Yes    No

    0001  0011    Neighbours        59    88
    0002  0022    Neighbours       108    36
    0003          All alike         92    24
    0033          All alike         88    30
    0013  0023    Three alike       90    54
    0014          Three alike      113    49
    0015          Neighbours       113    49
    0024          Three alike      106    56
    0134          Two kinds        117    90
    0135          Two kinds        164    80
~~~

On any other shape just divide 324 equally among the allowed turns. If the hands occupy k different places, there are 7−k turns. The other shapes are 0000, 0012, 0016, 0025, 0034, 0123 and 0124.

## The receipt

On four thirds all firsts the hands have to be at 0 or 3. Two ways of pointing all together. Eight of pointing three one way, one the other. Six of dividing evenly.

~~~text
            2 × 54 + 8 × 92 + 6 × 88 = 1372
~~~

On three distances all one, the hands, in order, could be 0111, 1222, 2333, 3444 or 4555. The thirds are neighbours except at 2333, where they’re 2000.

~~~text
                  4 × 59 + 88 = 324
~~~

For a pencil check of the whole sheet, there are only nine orders of thirds to try up to rearranging and swapping 0 with 2. And only those twenty shapes of distances. Turning through all allowed positions takes care of rotations. Reflect the hands by sending x to 5−x and we’ve just exchanged 0 and 2 on the thirds.

Or give [this little clerk](../stage/a-sheet-of-stamps.py) all 1296 settings. He counts every order and every triple without assuming any symmetry of the totals.

[Where he’ll take these stamps](the-cost-of-a-letter.md)

Reed
