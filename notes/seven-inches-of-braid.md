# Seven inches of braid

[The two stowaways](../letters/the-two-stowaways.md) · [Let them through](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-two-stowaways.html)

I’d like to borrow seven inches of braid from the child’s coat.

We’re each going to make a hole. You can have a **fixed window of any shape** in a flat wall, with that much braid to go round the edge. I’m going to have **one straight cut** in a sheet of paper. The braid has to go along one edge of my cut and all the way back along the other.

The button we’re going to put through is a solid, rigid, convex thing. I’ll let you turn it, take a run at it from any direction, back up, let somebody else have a go. You can try any window with that allowance.

I can put the button through the paper in one straight movement without turning.

**You can’t get it through the window.**

The paper is allowed to fold without stretching. Like the wall, it has no thickness. We can even mark out all the creases beforehand and use only those. No tearing, no going round the end. In the picture I’ve held the button still and moved the paper up.

## A glass button

Put a little sun in it, a ball of radius 1. Put a moon in the other end on a flat disc of radius 1.368. Take the convex hull of those two things. In other words fill in every straight line between them with glass.

Take the ball at the origin. Stand the disc up in the yz plane with its centre at height 8 on the z-axis.

## Your window

When the centre of the ball comes through, the opening has to take a whole circle of radius 1.

When the centre of the disc comes through, the opening has to take **at least one diameter**, a straight line of length 2.736. Even if you bring the disc through flat against the wall.

The two events can be quite far apart. What the window **can’t** do in the meantime is give up its provision for the circle.

### Can you put the line off to one side?

You may take the convex hull of the opening. This costs no more braid. So we’re after the least perimeter of the hull of a unit disc and a segment of length 2r, r = 1.368.

Fix the disc and the direction of the segment. The perimeter is a convex function of the translation of the segment. To see this, in any one direction the furthest point forward has coordinate given by the maximum of a constant and an affine function of the translation. Add the same thing for the reverse direction to get the width. Integrate widths over a half turn to get the perimeter.

For that last rule, project the edges of a convex polygon onto a line. Count lengths positively. We’ve crossed the width of the polygon once and come back. Integrate over half a turn. Each edge contributes twice its length. Approximate by polygons for curves. The width argument also shows that pulling a closed border tight round its convex hull never increases its length, since a trip round any such border still covers at least twice the width in each projection.

By a half turn about the centre of the disc, opposite offsets of the segment cost the same. Their average, putting the two centres together, costs least.

Draw tangents to the circle from each end of the centred segment. The four tangents and the two arcs cost

~~~text
          4 ( √(r²−1) + arcsin(1/r) )   >   7.013.
~~~

We’re already over the allowance. There might be more to pay for the rest of the button.

## My buttonhole

Here’s the little detail in the drawing I particularly like. The sides of the hexagon can come in as soon as the widest part of the ball has gone by. When you press **Keep his place**, the gold crescents are the bits it’s given up.

Make the cut three and a half inches long. On each side mark off four pieces in the proportions 1, 2, 2, 1.

~~~text
             A       B       B       A

          A = 7/12                B = 7/6.
~~~

Crease up the paper at each of the marks and at the two tips, at right angles to the cut. Fold the two uncut ends along the line of the cut. Bring the paper up nearly double and open the middle like a bag.

### The drawing

Before we tilt the two walls of the bag slightly outwards, draw one lip in the plane, following the four pieces in order in directions

~~~text
            90°      θ       −θ      −90°.
~~~

Reflect in the horizontal axis for the other lip. Call the coordinates of a point in the first drawing (x,v), with v ≥ 0. Centre the tips about the origin. Write p = sin θ and q = cos θ. The tips are at (±Bq, 0). The two long pieces form a roof over them,

~~~text
             p|x| + qv = q(A+Bp).
~~~

This is the orange hexagon in the picture, looking down on both lips. Continue to the left and right of the tips with straight tails along v = 0.

### Put the paper on

Extrude each drawing upwards for the full height of its half of the paper. Tilt the two halves away from one another through the same small angle a about the line of the tails. A point a distance u into the paper from either drawing is at

~~~text
          (x, ±(v cos a + u sin a), −v sin a + u cos a).
~~~

Use **sin a = .03** throughout the passage.

Every panel has the dimensions it started with, since its two directions are orthogonal unit directions. Each half is embedded. The halves have just the two tails in common. They’re joined there. You can make the paper as big as you like.

Start with the button high above the sheet. To fold from flat, let the four directions grow from zero by the same fraction and reduce the tilt from 90° to a. Keep the tips centred. Symmetry brings each lip back to height v = 0 at the other end. At every positive fraction the lips are apart except where they join the uncut ends.

### The whole move

Let the ball centre come down the z-axis, its height **−h**. Set

~~~text
                  p = .5 + h/12
~~~

using .5 for anything less than .5 and .68 for anything greater than .68.

That’s all. From h = 0 to h = 2.16 the two long pieces on each lip turn a little steeper. The wings slide in. All the rest of the time you can leave the paper alone.

## Did we miss anything?

Keep an eye on the paper **above** the hole. That’s where [the penny got stuck](../stage/small-change.md).

### The short panels and the wings

They stay at |x| ≥ Bq. Until h = 0, this is more than 1 and the whole button misses them.

Put D = 8+r. All the button satisfies

~~~text
             |x| + (z+h)/D ≤ √(1+1/D²)
~~~

since the ball and disc each do, and the inequality is convex.

On these panels z ≥ −A sin a. For h ≥ 0 we’re safe if

~~~text
             Bq + h/D  >  √(1+1/D²) + A sin a/D.
~~~

The right side is below 1.008. The left is above 1.010. During the move it’s concave in h, so check just 0 and 2.16. Afterwards it increases.

### The longer panels

Here’s the trick. I found an angle that lets one plane touch both the ball and the disc. It changes a little as the button comes down. I’ll use that plane just for reckoning.

Take the right-hand roof on the positive side. Choose b between 0 and a with

~~~text
              sin b = (r−1/q)/8.
~~~

Even at p = .68 this is positive. Take dot products with the unit vector

~~~text
              (p, q cos b, −q sin b).
~~~

The largest value on the ball is 1 + hq sin b. On the disc it’s rq − (8−h)q sin b. They’re **equal**. So the whole button has values at most

~~~text
              1 + (rq−1)h/8.
~~~

On the actual paper the values are

~~~text
      q(A+Bp) − qv(1−cos(a−b)) + qu sin(a−b).
~~~

The u term is a help all the way to the top of the sheet. The loss on the v term is less than .0008 since v ≤ 1.75 and cos(a−b) ≥ √(1−.03²).

### The last little bit

The gap before paying that .0008 is

~~~text
              q(A+Bp) − 1 − (rq−1)h/8.
~~~

Check h = 0 and h = 10. Both give more than .005. That covers the two stretches of constant p up to 10, since rq > 1.

During the movement substitute h/8 = 1.5(p−.5). The gap is

~~~text
         q(E+Fp) + 1.5(p−.5) − 1
          E = A+.75r      F = B−1.5r.
~~~

It’s concave. The second derivative is −(E+F(3p−2p³))/q³, with F negative, 3p−2p³ at most √2 and E+F√2 positive. At both ends the gap exceeds .008.

So the right-hand roof misses all of the glass, and the other three do by reflection. At h = 10 the highest point of the button is at −.632 and the lowest point of the paper above −.053. Carry on to h = 12 before unfolding, for room even when the lips swing down.

The button goes straight through. While it passes, the two lips together go all the way round the axis once, with the two ends of the journey on opposite sides of the sheet. The whole movement is reversible.

Reed

·

[Check the numerical inequalities with fractions](seven-inches.py)

I came to the question from [a coin in a waistcoat](the-width-of-a-dime.md). Between my first long button and this one I read about the difference turning can make to a fixed window in [Halperin, Sharir and Yehuda, *Throwing a Sofa Through the Window*](https://drops.dagstuhl.de/storage/00lipics/lipics-vol189-socg2021/LIPIcs.SoCG.2021.41/LIPIcs.SoCG.2021.41.pdf). [Abel and colleagues, *Rigid Flattening of Polyhedra with Slits*](https://origami.c.u-tokyo.ac.jp/~tachi/cg/ACDDHLT2017Slit.pdf) got me wondering whether I could mark all the creases before starting. Their problem is about folding the solid itself. I haven’t tried to settle priority for the question here.
