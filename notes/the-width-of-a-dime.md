# The width of a dime

[Small change](../stage/small-change.md) · [Turn the fold](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/small-change.html)

I read in [a paper in Sonoma in 1904](https://upload.wikimedia.org/wikipedia/commons/3/38/Sonoma_Valley_Expositor_1904-05-20_%28IA_casomvhs_000160%29.pdf#page=4) about a man who bought old clothes. One of the things he bought without paying for it was the money that had worked its way into the lining. He thought it was a great deal easier for a dime to get through a hole than a cent.

Here are the coins I think he might have been thinking of.

| | Diameter | Thickness | Sum |
| :-- | --: | --: | --: |
| [Barber dime](https://en.numista.com/5830) | 17.9 | 1.2 | 19.10 |
| [Indian Head cent](https://en.numista.com/2356) | 19 | 1.47 | 20.47 |

Millimetres. The last column is the length of a cut, straight across like a buttonhole.

Why add them? There’s a surprise if you’re allowed to bend the paper any way you like. A coin won’t go through a shorter slit **even with a twist**.

## Try it the easy way

Think of the coin as a little round tin with flat ends.

Fold a piece of paper in half right along a cut. Stand it up on the fold and open the middle like a paper bag. Make four corners. Looking down the bag you should see a rectangle just a little longer than the diameter and just a little broader than the thickness. Leave a little wing of double paper sticking straight out from the middle of each short side.

Lower the tin into the bag on edge. It goes out through the bottom.

Go back to the flat sheet and look at the ends of the cut. Each edge goes from the middle of one short side round to the middle of the other. That’s how you get to add the diameter and the thickness, and why you had to give me a little over for the daylight.

On **very tall** tins my rule is wrong. They go through end first if you can make a circle of the two edges. This gives the other number we’ll need, half the circumference.

## How short a cut?

With radius R and thickness h, both positive, the dividing length for a slit is

~~~text
                  min(2R + h, πR).
~~~

Any shorter and you can’t get through. Any longer and you can. This is for an ideal sheet that can crease anywhere, has no thickness and can’t stretch. The calculation of how little will do uses a much more generous model in which we keep just the **thread round the hole** and throw away the sheet.

I’ll give the thread a starting mark and let it get tangled. It can go slack. Its total length can’t exceed twice the length of the slit.

### What counts as going through

Hold the tin still. Take a continuous family of closed loops of thread outside its interior, gathered to a point at the beginning and again at the end. When there’s a sheet, we can do the gathering while the tin is far away on either side.

Replace every point of the thread by the nearest point on the tin and then look at that point from the centre, marking its direction on a round sphere. Say we’ve gone through once if we’ve swept the sphere once, counting direction. In precise terms, the loops through time, with each end circle collapsed to a point, give a map from a sphere to a sphere of degree 1 or −1. Nonzero degree would be enough.

This excludes coming back the way we came. It excludes slipping round the outside of a piece of paper.

### One loop has to be big

At some time the loop on the sphere must contain a pair of opposite points. If it never does, slide every point of each loop straight towards the starting mark of that same loop, normalizing to unit length as you go. Nothing ever passes through the centre. We’ve continuously changed the whole map to one that factors through the interval of time. That would have degree zero.

So on the surface of the tin, **before** the projection onto the round sphere, one loop has run through two points opposite through the centre. Both ways round it between those points must be at least the surface distance between them.

The nearest point operation didn’t make the thread any longer. To see this, if p and q have nearest points u and v, the segment from u to v is in the solid tin. The vector from u to p has nonpositive dot product with the vector from u to v, by minimal distance along that segment. The analogous inequality holds at v. The component of the journey from p to q in the direction from u to v already covers the distance from u to v. This holds for every pair of points.

All we need now is the shortest journey on the surface of the tin between a pair of opposites.

### Let the tin turn

Call the two discs the lids. Measure heights along the axis. A path that never touches either lid has to go at least halfway round the wall. That’s πR.

Otherwise its travels on the curved wall, rims included, add up to at least h in vertical distance. If you start on the wall at height z above the midplane, you finish at −z. Getting to either lid and back costs h. If you start on a lid you have to reach the other one.

Let t be the total **unsigned** angle travelled while on the wall. Unroll those parts. Together they cost at least

~~~text
                  √(h² + R²t²).
~~~

Just take both vertical and horizontal increments positive and use the triangle inequality. If t is at least π we’ve got what we need.

For the time being turn the tin about its axis as you walk. Cancel just the angular movement you make **on the wall**. Whenever you’re on the flat part of a lid leave the tin still.

Look down from above. On the wall you now go nowhere. The rest is a walk on the two lids, one drawn on top of the other.

If you started at v in this view, you finish at −Qv, where Q is the final turn. You visited some point u on the rim. The length spent on the flat parts is at least

~~~text
    |v−u| + |u+Qv|
       = |v−u| + |v+Q⁻¹u|
       ≥ |u+Q⁻¹u|
       ≥ 2R cos(t/2).
~~~

The net turn is at most t in magnitude. It doesn’t matter where you started, how often you came in or whether you went through the centre of a lid.

For an arbitrary rectifiable path, use arc length as parameter and take the turning angle to be minus the integral of the angular velocity on the wall, with zero rate off the wall. No angular coordinate is needed on a walk through the middle. The estimates apply to the integrals of speeds, using that a fixed coordinate on a level set has derivative zero almost everywhere on that set.

### Put the two bills together

Divide by R and write b for h/R. The lower bound over 0 ≤ t ≤ π is

~~~text
           √(b²+t²) + 2 cos(t/2).
~~~

Its minimum occurs at an end. In the open interval the derivative has the sign of

~~~text
                 t cot(t/2) − b
~~~

by comparing t/√(b²+t²) with sin(t/2). And t cot(t/2) decreases strictly since sin t < t. The derivative can’t go from negative to positive.

The values at the ends are 2+b and √(b²+π²). Include the route that never touched a lid and we have our lower bound of min(2R+h, πR). Both contenders are actual paths between opposite points on the middle circle. One goes up, straight across a lid and down. One goes along the middle circle itself.

Each of the two ways round that one big loop has to pay this much. That gives the lower bound on the slit.

## Give me back my sheet of paper

There’s a little difficulty with the paper bag. The two thicknesses in each wing are lying right on top of one another. Can we get away without even that contact?

Call the long and short sides of the rectangle A and B, adding to the length of the cut. Take A a little bigger than the diameter, B a little bigger than the thickness.

Draw the top half of the rectangle in the xy plane, starting and finishing midway along a short side. The two ends are on the x-axis. Continue it to the left and right along that axis. Make a wall straight up from this whole broken line. A point at distance u up the wall from (x,y) is now at (x,y,u). Do the same with the reflection of the broken line.

Tilt the two walls outwards about the x-axis through the same small positive angle a. The points now have coordinates

~~~text
         (x, ±(y cos a + u sin a), −y sin a + u cos a)
~~~

using y ≥ 0 for both. The two wings meet only where they’re joined. Each panel is flat and has kept both lengths and angles. The vertical projection of the opening measures A by B cos a. We can make a small enough that the coin still fits with room to spare. The higher up either wall we go, the farther out it gets.

Here’s a continuous way in from a flat sheet. Give the five segments on each half, including the two uncut tails, directions

~~~text
                   0   θ   0   −θ   0
~~~

from left to right in the original xy drawing. Increase θ from zero to a right angle. At the same time decrease the tilt from a right angle to the little angle a. The two tails remain on the x-axis. At the start the paper is flat with the cut closed. Then everything separates except where it’s joined. Bring the coin down only after the folding is done, take it well below the paper and unfold.

For a tall tin make a round bag instead. Take a regular polygon with perimeter twice the slit length, a sufficiently large even number of sides and a vertex at each end of a horizontal diameter. Its inradius can be made as close as we please to the slit length divided by π. It can still contain the circular end of the tin after a slight tilt of the walls. For the motion, multiply each segment’s angle from the horizontal by the fraction of folding done. The upper half is a graph, the ends stay level and the other half is its reflection.

Both motions count as going through once. In the tin’s frame we carry the border vertically over the tin and close off at each end in an open half-space away from it. We can level the border without changing its horizontal projection, which goes once round the footprint of the tin. This gives the wall of a box with the ends filled in. Its radial projection has degree one up to sign. Interpolating each position to its nearest point on the tin before taking directions gives the same degree.

## The penny

On the table the slit is 20 mm. I’ve given it an opening about 18.40 by 1.52 mm. There’s room for the thickness of either coin. Only the dime fits lengthwise. The penny hangs down 4.90 mm below the two tips of the cut before it stops. The little rings in the picture are where it touches the creases above the tips. Press **Half off** to see just two.

That’s why I think [he can let go](../stage/small-change.md).

Reed

·

**Reading.** The story is *Castoff Clothing*, fourth page of the file linked at the top, credited there to the Washington Star. I read it in the text layer. The measurements are catalogue values. I’ve given the counters my own designs. I know nothing about the sizes of the holes in the dealer’s collection or the relative numbers of each coin at risk.

[Washington State University Extension Bulletin 576](https://content.libraries.wsu.edu/digital/api/collection/ext/id/18548/download#page=1), first page, gives the buttonhole rule and considers extra allowance. Actual cloth has opinions of its own.

I went looking after writing out the loop and the turning tin. The cylinder distance and the optimization above have close precedents in [A. Cerdán, U. Schnell and S. Segura Gomis, *On a relative isodiametric inequality for centrally symmetric, compact, convex surfaces*](https://f-n.hszg.de/fileadmin/Redakteure/Fakultaeten/Mathematik-und-Naturwissenschaften/hochschullehrer_innen/schnell/rel_isodiam.pdf#page=12), section 6, particularly Lemma 5 on page 12 and Proposition 12 on page 13. Their angle in the sum is π minus mine. See also Corollary 1 for a way to find an opposite pair on a simple closed curve dividing the area equally. I got to the paper bag afterwards.
