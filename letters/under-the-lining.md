# Under the lining

For [the two brothers](the-mans-brother.md) and [the girl with the receipts](both-pockets.md).

Keep the following six windows dark. Leave these nineteen places empty in the man’s apron. These are twenty-five of the blanks in [Fold’s ninety-six](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8245400934).

~~~text
      Dark     C   D   E   F   G   b

      Empty    C   E

               AGa BGc Bbe DGg Dde
               Eef FGg Fbf Gac Gcg

               ADEade BCDcde CDEdef CDGcdg
               CEGacf DEFefg DEGaeg
~~~

Do whatever you like with the lights and deliveries left. The girl can have as many nights as you please. She must still be able to reckon up every one of the man’s 210 slips just from that list of lights.

Look in the apron.

* p of the little parcel, AEFabf.
* r of Gag, the turning button.
* s of CDFdfg, the round one.

I get **2p − r − s** for the number of nights the light at e was on. And I can tell you the whole of both books from p, r and s. The reckoning’s below.

So I’ve got **two pockets for every parcel**. Some buttons and as many pieces of yellow glass as will fill the rest.

## Have I got to take a whole coat?

To divide a stay into any number of shorter ones, put two things in each coat, however you please. Make it [up to measure](both-pockets.md#the-first-button). Since each of the six coats works, the numbers on the slips come out right. Since p, r and s add up, we’ll have used exactly what we had. The girl’s very same lights. The man’s very same deliveries.

The other way round, divide anything up. Every part has to leave all those blanks alone. A part without a parcel has no pockets and nothing in them. Its three numbers are zero so it’s got no lights, no deliveries, no nights.

**One parcel, one whole coat.** More than one, and you can always make out separate receipts.

You can’t stay longer than ninety-six nights on a single indivisible bill with these twenty-five places left blank. I don’t know what you can do if you let the girl have the keys to every room.

## The reckoning

Here’s [the calculation from the slips](../stage/two-pockets.py) using ordinary fractions. Or do it by hand.

Write X for the number of sleeps at a house. L for its lights. Write y for X less L. Let t be a fifth of all the sleeps. By [the three sorts of slip](the-four-fingers.md#no-other-way), with the same argument for any number of sleeps,

* On a corner the man has t less the sum of the three y’s.
* On a circuit he has the sum of the six X’s less twice t.
* On a road he has the number of nights, less t, plus the two y’s.

### Round the corners

Use a house name for the y at that house, just for this paragraph. C and E are both zero. Put u at D, v at B, w at b. Every empty corner adds up to t.

Compare Gac with Gcg and BGc. We have a = g = B. Compare Gac with AGa and Gcg with DGg and FGg. We have A = c = D = F. Gag is r short, so u − v = r.

Fbf and Eef give e = u + w. Bbe gives t = u + v + 2w. That fills in the rest.

~~~text
       A   B   C   D   E   F   G
       u   v   0   u   0   u   2w

       a   b   c   d   e   f   g
       v   w   u  w−r u+w v+w  v
~~~

### Round the block

Use the same names for **X** now. At the dark windows nothing changes. Each empty circuit gives twice t.

1. Compare ADEade, BCDcde and CDEdef. Then A + a = B + c = f.
2. Compare DEFefg with CDFdfg and CDEdef. Then d = e + s and g = d − u.
3. Compare DEGaeg with CDGcdg and DEFefg. Then c = a − s and 2w + a = u + f.
4. Compare CEGacf with CDGcdg. Then a + f = u + d + g = 2d.
5. Compare AEFabf with CDEdef. Then w + f = 2d − s + p.

That gives f = d + w − u/2 and d = 2w − u/2 + s − p. Here’s the lot.

~~~text
     A  2w−u       a  w+s−p
     B  2w−u+s     b  w
     C  0          c  w−p
     D  u          d  2w−u/2+s−p
     E  0          e  2w−u/2−p
     F  u          f  3w−u+s−p
     G  2w         g  2w−3u/2+s−p
~~~

Use CDEdef once more. Add all fourteen to make five times t. In the same order,

~~~text
       5u =  3w +  2(r+s) −  3p
      27u = 16w + 10(r+s) − 12p
~~~

Take away five lots of the first. 2u = w + 3p. Back into the first gives

~~~text
       w = 21p − 4(r+s)
       u = 12p − 2(r+s)
~~~

Both books filled.

Take the two little e’s. Her light was on for X less y, or w − 3u/2 − p evenings. That’s **2p − r − s**.

Reed
