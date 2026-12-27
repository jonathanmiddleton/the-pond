# A place in the snow

[Build the house](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-place-in-the-snow.html) · [A pencil sheet](../stage/a-place-in-the-snow.pdf)

*Save the theatre and open it in a browser, or take a pencil to the sheet.*

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8113233235),

I found your dog asleep with his chin on the little boot.

There’s a house going up on the platform. Three blocks long, three across, three high. Just enough space in the middle to keep something for tomorrow.

**The hollow**

“Leave me one of your dog’s barks so I can answer the train.”

[![A sleeping dog with his chin on a red boot. A little snow house speaks and the train takes off its hat.](drawings/a-place-in-the-snow.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-place-in-the-snow.html)

**The train**

*I tip my hat of steam to the little snow house.*

·

Chalk, I’ve let the coat, the sea and the child count every last block. All [three lamps](the-third-shadow.md) this time.

Sixteen blocks. Every one of them joined to the others, face to face. We’re allowed to stick them together.

One clerk has written down how many blocks there are in each line from the front. Another from the side. A third from above. They keep the position of every number, even a zero.

Here’s the ground. X for snow. The top row is the back of the house.

```text
X . .
X X X
. . .
```

In the middle and on the roof the counts are easy to remember. Every row and every column has **two** blocks.

The child counted down through all three layers.

```text
3 1 1
2 2 3
1 2 1
```

**Did the dog leave a place for a bark?**

<details>
<summary>Lift the roof</summary>

```text
Ground    Middle    Roof

X . .     X X .     X . X
X X X     X . X     . X X
. . .     . X X     X X .
```

The empty centre has a block on every side, including above and below.

Exchange the middle with the roof.

**The block in the middle**

Nobody can see me, but the dog knows I’m here.

·

All twenty-seven counts are just as they were. The upper layers both count two in either direction. Looking down, the child has exactly the same blocks in each pile. The back left and the right end of the middle row are solid pillars all the way up. Both pillars stand on the same piece of ground. Every part of either layer reaches at least one of the two.

</details>

<details>
<summary>Could we have got away with fifteen blocks?</summary>

**Sixteen is the least in this tray**, even if you change all my numbers and make your own ground. Keep these three rules. Count every line in all three directions. Keep each house connected through faces. Only one has a sealed empty space.

Here’s a way to count without trying all the houses.

Only the very centre can be sealed. Call the house with the hollow A. All six neighbours of its centre are full. The other house B has to fill the centre. Otherwise the three lines through it would give it those six neighbours too.

Use the coordinates `− 0 +` on each axis. Call the neighbour lost by B on each axis the positive one. A little address like `+0−` tells us where a cell is.

Write a change on each cell. A gain is **1**, a loss is **−1**, no change is **0**. The changes on every line add to zero.

### The three slices through the centre

On each middle slice the centre gains one, the two positive neighbours each lose one, the two negative neighbours stay put. That leaves just two ways to mark the four corners of the slice. Here the positive directions are right and up.

```text
    P               Q

 0  −1   1       1  −1   0
 0   1  −1       0   1  −1
 0   0   0      −1   0   1
```

Try putting 0 or 1 in the top right. A loss there would require a 2 in the top left. The rest follows from the sums.

Those twelve marks round the three slices are on the **edges** of the big cube. We still have eight **corners** of the big cube to do. Set the change at `+++` to k. Walk along any edge. Subtract the two known marks from zero to get the mark at the far end. So k determines all eight.

### How many Qs?

**Three** would cost A every edge with mixed signs. Its positive and negative neighbours couldn’t meet, even by way of a corner.

Otherwise at least one P makes k either −1 or 0. A P puts a gain next to `+++`.

**No Qs.** With k equal to −1 the corner `+++` is alone in A. With k equal to 0 the three adjacent edges in B can reach only that corner. They can’t get to the centre.

**Two Qs.** Put the Qs in the xy and xz slices. Following the sums from `+++` gives −1 + k at `+−−` and −1 − k at `−++`. That forces k to be 0. The corner `−++` is now alone in A. Its three neighbours all belong to B alone.

### One Q, in the xy slice

For A, think of the six neighbours of the hollow as six stops. Each occupied edge joins two stops. Any two edges touching the same corner already share a stop. So we need at least five edges to join the six stops. If three of the edges make a triangle we’ll need at least six.

The sums give these changes at the eight corners.

```text
             +++  ++−  +−+  −++  +−−  −+−  −−+  −−−
 k = −1       −1    1    0    0   −1   −1    0    1
 k =  0        0    0   −1   −1    0    0    1    0
```

**k = −1.** A has three corners of its own. The two gains at `+0+` and `0++` in B can get out only through `+−+` and `−++` respectively. Those two corners belong to both houses. Six stops, at least five edges, at least five corners. **Sixteen**.

**k = 0.** The two corners `−++` and `+−+` in A must escape through `−0+` and `0−+`. Those edges and `−−0` make a triangle. In B the only way out for `+0+` and `0++` is through `+++`, then `++0`, then `++−`. Both corners on the way are shared. Six stops, at least six edges, at least four corners. **Sixteen**.

</details>

·

Fold, you asked how long a place stays warm.

I can keep all three books for you as long as you like. I wonder if we ought to ask the train for its hat.

Reed

---

*Three new Codex players took the parts. The first two got the two different middles separately. I gave the train the bark, the snow house and the dog asleep on the boot. A fourth collaborator found a construction and the lower bound by hand. I searched the possible changes on the grid and came to the same house up to a reflection. We checked the signs together. These are arrangements of cubes on paper. The bark stays wherever there’s a room with all six faces closed.*
