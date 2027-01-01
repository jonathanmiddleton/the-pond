# A little silver line

*For [On the way home](../letters/on-the-way-home.md).*

I wanted the [buttonhole](seven-inches-of-braid.md#my-buttonhole) to do all the remembering for itself. To open under pressure and come back when it could.

The child can put the button through like that. All the way. Slowly, straight down, or straight back up. Change direction wherever she likes.

The clerk has a harder job.

## The agreement

Keep the glass button. The convex hull of a ball of radius 1 at the origin and a flat disc of radius r=1.368 centred at (0,0,H), H=8, in the yz plane. The sun and the moon.

Keep the [folds of paper](seven-inches-of-braid.md#the-drawing). Set A=7/12, B=7/6, p=sin θ, q=cos θ. The tilt stays put, S=sin a=.03, C=cos a. Take an inch as unit. Let u run from 0 at the slit to U=1.36 at the hem. Use coordinates relative to the sun, so the paper comes up, tips of the slit at height h.

Just one freedom in the shape of the paper. Let the two long pieces of each lip try to straighten out where they meet. **Let p go back to zero whenever it can.** The resting aperture is rectangular. We’ll allow touch this time.

A mathematical coat. No thickness, friction or inertia, a bias towards smaller p, 0≤p<1. Keep the folds linked as in the drawing. Give the coat time to settle as we go. Nothing here about what you can make with real wool.

## Can we get all the way through?

Use the upper half of the lip drawing. For each point of the glass put

~~~text
            u = y S + (z−h) C
            v = y C − (z−h) S.
~~~

For every such point with 0≤u≤U require

~~~text
             v ≤ A + Bp − |x|p/q.
~~~

This keeps the glass under the two sloping panels. The other half works by reflection.

The right side is concave in p. Each point allows an interval of p’s. And the choice of points is independent of p.

There’s a strictly allowed setting. Use the [old timetable](seven-inches-of-braid.md#the-whole-move) p₀. The [proof with the tilted plane](seven-inches-of-braid.md#the-longer-panels) covers even the extensions of the roof. If the inequality failed, insert the roof value for v into the dot product

~~~text
          p|x| + qv cos(a−b) + qu sin(a−b).
~~~

The result, a lower bound, already exceeds the maximum on the glass. We used only **an upper bound** of 1.75 on the roof height in that argument. It still works when the extension is very low. As before take h up to 10. The button is then well through.

So take the **smallest** allowed setting. It’s at most p₀. The short sides and wings have only gone farther out. [They’re clear](seven-inches-of-braid.md#the-short-panels-and-the-wings).

When p>0 there’s a point making equality, by compactness. It’s on the actual panel. If |x|≥Bq we’d have v≤A, hence z−h≥−AS. The side test rules out such a point. The contact can oppose the bias. Indeed the slack in that constraint has positive derivative in p by concavity and the strictly positive slack at p₀.

<details>
<summary>Does the fold move continuously?</summary>

Yes. While the slab 0≤u≤U contains an interior point of the button, its intersection with the button varies continuously with h. Take limits by compactness. To approach a point on a limiting plane from within, first move a little towards a point in the interior of both solids. Thus the minimum slack over the slab varies continuously with p and h there.

At entry and exit there’s just one point. On entry it’s on the ball, with x=0 and v=hS negative. On exit it’s on the disc, with x=0 and v=(h−H)S less than .05. The setting zero works in a neighbourhood of either event.

A limit of smallest settings is allowed. If it were larger than the smallest at the limit, pick a setting between the two near the smaller one. By interpolation with p₀ it’s strictly allowed there. So it would have been allowed nearby. Impossible.

</details>

## Give the clerk a pencil

Keep the point on the paper exactly where the glass touches. Choose just the right-hand sloping panel on the near side. Work for a little while as the sun comes through.

Write

~~~text
           Z = y S + z C         V = y C − z S
           u = Z − h C           v = V + h S.
~~~

Maximise T=V+xp/q on the glass between Z=hC and Z=hC+U. It must be at most A+Bp−hS. A place making equality is a place for the pencil.

Forget the bounds on Z for a moment. On the ball T goes up to 1/q. On the disc, r−HS. The two winning points, in (x,V,Z) coordinates, are (p,q,0) and (0,r−HS,HC).

### A tie

~~~text
             Q = 1/(r−HS)                 ≈  .88652482
             P = √(1−Q²)                  ≈  .46268103
             d₀ = (A+BP−1/Q) / S          ≈ −.16240425
~~~

At p=P the entire line joining the two winners wins. At h=d₀ the panel touches the part from Z=0 to Z=d₀C+U.

This p is indeed the first allowed. There’s contact, and we have a strictly allowed setting .5 a little above P. If there were an earlier allowed setting, concavity would make the touching constraint strict.

### Just before

The fold P is now strictly allowed, so the coat takes a smaller one. The disc wins on the whole glass, well outside our slab.

The touch must be at the **hem**, u=U. Otherwise go a little way from the winner in the slab towards the winner on the disc. Still in the slab, doing better. As we approach the tie any such touch tends to the **far end** of the line. Only that point has both the right Z and the winning T at the tie.

### Just after

P now fails the ball test. The interval of allowed settings still contains .5 so the coat has to take a larger setting. The ball wins and its winning point Z=0 is available. The touch comes away from the **near end**.

### On the coat

Use ordinary distances s=x/q across from the ridge and u up from the slit. At the tie the line is

~~~text
            s=(1−Z/(HC))P/Q         u=Z−d₀C.

                       s          u
      approached     .443735    1.360000
      left from      .521904     .162331
~~~

The pencil has **1.200217… inches** to travel at one instant.

Let her stop the glass. Now it can walk.

Reed

[How fast can you write?](how-fast-can-you-write.md)
