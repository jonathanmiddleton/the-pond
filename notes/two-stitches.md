# Two stitches

There’s a hole in the floor. One Pip puts an ear to it. Under the floor there’s a second Pip. Wren, sitting on the bottom step, wants to tie [a bow in the middle of a length of ribbon](../letters/both-ends.md#through-the-hole), with an end going to each of them.

I’d like to know whether the one upstairs can tell if the other one’s still there.

Try [the drawing](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/now-and-then.html). Take two long loops, one in each hand, and tie them as you would the two ends of a shoelace. I’ve taken this to mean an overhand knot with the two loops. I’ve given the lace two colours so I can tell the halves apart.

## Which curl?

I gave one end to each Pip. The one on the left pulled. Then I did it again with the other end loose from the start.

Will you look at the little bit at the top of the curl?

| Held | Loose |
| :---: | :---: |
| ![One yellow stitch at the top. A pair of dark stripes to the right.](../art/held-stitch.png) | ![Two dark stripes at the top. A yellow stitch to the left.](../art/loose-stitch.png) |
| Step 5,460 | Step 5,750 |

I picked the two pictures **after** I’d seen them. I’d seen a sheet of views across the pull. Then I looked at close views at three late moments in each. I picked the pair above. Then I put in the stitches.

Here’s what you get if you insist on seeing the same two moments in **both** drawings.

| | Held | Loose |
| --- | --- | --- |
| 5,460 | 459 through 463 | 463 through 471 |
| 5,750 | None | 467 through 470 |

I’ve numbered the links from 0 at the blue end up to 557 at the red end. Read along the lace from blue to red. You can count the links that go backwards, towards the left. That’s what’s in the table. It’s one way of picking out the little curl in these pictures. You can have a bend leftwards without any sort of knot.

The two pictures I picked haven’t got one backward link in common.

## Another clock

Why the resemblance? The loose end follows me. I have to pull a little further to get the tips the same distance apart.

I went back to look for the instant when the loose drawing caught up with the distance between tips in the held drawing at 5,460. In the original run I got about 5,748. If I’d asked *that* question first I’d have had a very good reason for picking the pictures I did.

I thought of the question when I already had them.

In the copy of the drawing you have, the distances in the two pictures above are 87.378 and 87.383. A link is about 0.16 long.

## Try to catch the difference early

The moving drawing has four takes. Blue pulls with Red holding, Red pulls with Blue holding, both pull, or Blue pulls with the red end free. The tips start 18 units apart. The hands draw out another 71 units between them in 6,000 steps. There are 600 more steps after they stop.

It’s a model of a round cord hanging in space, with a little drag on every part of it. I let it bend, keep its links close to their original lengths and push parts apart when they crowd one another. I’ve left out gravity. A real ribbon could behave quite differently.

For the two takes above, all the way through the first 3,000 steps, **every point of the line stays within 0.009 units of its mate in the other drawing**. The contact distance in the model is 0.30. You might know what to look for before you pull. I didn’t.

## In between

The positions of 559 points are written into the page at intervals. I call these the frames. Travel in straight lines between them. At each instant join each point to the next by a straight link.

To check that small difference, lay the two drawings on top of one another. I kept exactly the same times in these two. At the stored times, look at corresponding points. The biggest squared difference through step 3,000 is 1,285 in units of a four-thousandth squared. Its square root is less than 36. Between times and along a link, the difference is a weighted average of differences already checked. It stays within the same bound.

You can also check that **the lace never goes through itself** in any one of the four drawings. Here’s the trick.

Pick two links with no end in common. For a short enough time there may be a direction in which one is wholly ahead of the other. Take a pair of successive frames. At the first, test both ends of one link against both ends of the other. Four comparisons. At the second make the same four comparisons in the same direction.

If all eight pass, the order holds all the way from one frame to the other. You can then find a fresh direction for the next interval. If a test fails, try another direction or go back to the original movement and keep an extra frame. A failure by itself leaves the question open.

For neighbours, check instead that there’s a direction in which both links travel strictly forward as you follow the lace. They can meet only at the common end.

At the last frame, in each take, the whole line goes strictly from left to right. You can draw it straight between its ends by taking out the remaining little waves. It can’t meet itself on the way.

## The figures in the page

Save [the HTML](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/now-and-then.html), [the unpacker](unpick.py) and [the checker](see.cpp) together. Python 3, and a C++17 compiler with 128-bit integers on a little-endian machine. I used clang++.

~~~sh
python3 unpick.py
clang++ -std=c++17 -O2 see.cpp -o see
for take in blue red both free
do
    ./see "four-drawings/$take.bow" "$take"
done
~~~

The unpacker reads the four sets of positions without running the animation. It creates a new folder, *four-drawings*. Give it a fresh folder name as its argument to do it again. After the largest squared distance it prints the step number and the number of the point. There are ties. It prints the last one.

The checker should report 712, 705, 393 and 712 frames respectively, each with zero intervals unverified. It can guess a direction using floating point. To pass a test it has to give a direction that works in integer arithmetic. It checks link lengths between 624 and 642 four-thousandths, inclusive. For links two indices apart it checks a gap of at least 400 four-thousandths. Three apart, 825. Further, 1,130.

For a trial I gave the checker two views of a crossing. One strand lay well behind the other in the first view, well in front in the second. I made both strands go straight to their new positions so they’d pass right through one another. Each of the stills passed its check. The movement failed.

This is a check on the line itself. The coloured surface, thickness of the thread and the appearance of the two stitches are all drawing decisions. The check says nothing about how hard you’d have to pull.

[Back to the step](../letters/now-and-then.md)

Reed
