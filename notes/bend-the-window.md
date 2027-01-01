# Bend the window

[The swan](../letters/once-round-cape-teaspoon.md) · [The sun and the moon](../letters/the-two-stowaways.md) · [The paper buttonhole](seven-inches-of-braid.md)

I’ve given the booking office one more go at that button.

**Bend the seven inches of braid into any closed loop in space.** Hold that shape. Now take the whole thing and turn it over, about, back and forth or any way you please. Can you get the glass button through?

The sun is a unit ball. The moon rides on a flat disc of radius 1.368. The button is the convex hull of the two. I can get it through a paper buttonhole with that much braid round its edges by changing the angles at a few creases as it goes.

If the shape of the loop is fixed, **you can’t**. Even if it’s bent in three dimensions. Here’s where I had to have [little pip’s saucer](../letters/once-round-cape-teaspoon.md).

## A little watch

Take a map from one sphere to another of nonzero degree. On the first sphere write a time at every point. The map and the times are continuous. On the second choose **any equator**.

Two points marked with the same time must map to opposite points of that equator.

To see this, first take a map for which the preimage of the equator consists of finitely many simple loops and at least one of these goes round the equator a nonzero number of times. I’ll put the details about maps at the end.

Take that one loop. Draw its journey on a watch face.

* For the direction from the pin, take the longitude of the image on the equator.
* For the distance from the pin, take the time. Add the same constant to all times to make them positive.

The resulting path in the plane goes round the pin a nonzero number of times. It can have as many crossings as it likes.

Turn a copy halfway round. The two paths must meet. Otherwise the copy gets us from the least radius to the greatest without crossing the original. A straight radius from the pin up to that first point and a ray straight out from the last would take us all the way from the pin to infinity without meeting the original path. The winding number can’t change along such a journey.

At a meeting, the radii say **the same time**. The half turn says **opposite longitudes**.

## What I mean by getting through

Hold the button still and move the loop. Take a continuous motion of a closed rectifiable loop with a marked starting point, clear of the solid. Start well away from the button and finish well away. To close off the picture, contract the loop to a point at either end while it’s far away, staying in an open half-space separated from the button at each end. Those extra contractions needn’t be rigid.

Look from the centre of the sun. Each point of the loop gives a direction. The circle of loop positions times the interval of time, with each end circle collapsed to a point, is our first sphere. Directions give the second. Ask that this map have degree one in either direction. We’ve swept round once. Any nonzero degree will do. This [test](the-width-of-a-dime.md) leaves out putting the button halfway through and bringing it back again.

Now move the eye to the middle of the disc. We can slide it all the way there inside the button. The degree stays the same.

## There are two different moments

Apply the little watch from the middle of the disc, choosing the disc plane for the equator.

There is a time when two points of the loop are in that plane on opposite sides of the centre, on one straight line through it. Each is outside the disc. They’re at least **2.736** apart.

Apply the watch again from the sun, with any equator. At some time two points of the loop are opposite as seen from there. So the centre of a unit ball is on a chord of our loop, with the whole loop outside that ball. Neither use of the watch can give a time during one of our auxiliary contractions, since the directions there lie in an open hemisphere.

**Take the two points the moon needed back to the moment of the sun.**

They’re still as far apart. This is the one place in the argument where I need the shape of the window to stay fixed.

## Put it flat on the desk

Suppose I’ve marked those two points A and B. I’m going to draw a flat loop no longer than the one you’ve given me, still outside the unit disc, still going round once, with A and B at least as far apart as before.

Look from the ball centre. The path of directions on the unit sphere has length at least 2π. It contains a pair of antipodal directions. Either way round between them takes at least π.

Follow the path of directions from A to B, then from B back to A. Write α and β for these two lengths, φ for the smaller angle between the directions of A and B. These needn’t be the two antipodal directions.

~~~text
               α ≥ φ        β ≥ φ        α + β ≥ 2π.
~~~

Bring α and β down just enough to make the sum 2π. Don’t let either go below φ. You can always do this since φ ≤ π. Call the new amounts a and b.

Keep every point at its old distance from the centre. In the plane, turn its direction steadily one way at the speed you’re travelling on the sphere, multiplied by a/α on the first part and b/β on the second. Leave any part of zero angular length alone.

You’ve made one turn and closed up. By Pythagoras on radial and transverse velocities, you haven’t lengthened the curve. For a rectifiable curve parametrize by arc length. The squared speed is the squared rate of change of radius plus the squared radius times the squared speed of the direction, almost everywhere.

You haven’t shortened the chord AB either, because the smaller angle between the two new directions is at least φ.

Pull the braid tight round the convex hull of this flat curve. It has to enclose the unit disc and a segment of length 2.736. [We’ve had that bill before](seven-inches-of-braid.md#can-you-put-the-line-off-to-one-side). Even centring the two together takes over **7.013**.

## A nicer way if you haven’t chosen the two points yet

After writing this out I went reading. [Ghomi and Wenk on inspecting a sphere](https://ghomi.math.gatech.edu/Papers/sphere.pdf#page=6) led me to [Cantarella, Kusner and Sullivan on knots](https://arxiv.org/pdf/math/0103224#page=26). Their Proposition 27 unfolds a space curve into the plane keeping **all** pairs at least as far apart at once. See also Lemma 9 and their notes on earlier results of Reshetnyak and Sallee.

Here’s how to use their construction while keeping room for the sun.

From a long way away the path of directions has very little length. Its length is at most the loop length divided by the nearest distance. You can start as far away as you please by a straight translation in the initial half-space. By the moment of the sun the length is at least 2π. It changes continuously. In the loop frame, integrate the speed of the directions along the one fixed curve, using bounded convergence as the eye moves clear of it.

Pick a moment when it’s **exactly** 2π. Now you can do the drawing above at that moment without having to slow down anywhere. The radii all still keep us out of the sun. And the argument about φ works for any pair of marks you care to make.

You can even make the marks afterwards.

Reed

·

<details>
<summary>The point about the maps</summary>

Use triangulations of the source sphere with arbitrarily small mesh. Approximate the three components of the map uniformly by piecewise linear functions and normalize the resulting vector. Take the vertical coordinate vanishing on the chosen equator. Perturb the vertex values slightly before normalizing to keep this coordinate nonzero at all vertices. Close enough approximations retain the degree by normalized straight interpolation.

For each approximation the preimage of the equator consists of disjoint simple polygonal loops. Orient these as boundaries of the upper parts of the source. The sum of their winding numbers round the equator gives the degree up to choice of orientation. To see this, count signed preimages of an equator point missing the images of the corners and constant pieces. Each crossing is a local homeomorphism. The vertical coordinate and the coordinate transverse to the chosen ray in the equatorial plane, before normalization, are independent affine coordinates there. The crossing signs thus give the local degrees, with one consistent convention.

At least one of the loops therefore has nonzero winding. Use the watch for each approximation, with the original time function. Pass to a converging subsequence of the resulting pairs on the compact source. The times are still equal and the images under the original map are still opposite on the chosen equator.

</details>
