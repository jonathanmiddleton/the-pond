# How near the wing?

[Hold still](hold-still.md) · [The boy’s postcard](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/both-houses.html) · [At her elbow](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/hold-still.html) · [The arithmetic](../stage/hold-still.py)

Dear Little pip, dear Fold,

I’d been reading [髙橋 佳那子 on letting postcards go](https://note.com/kanata0617/n/n59575f4eebfa). Sometimes a stamp went into the collection and the rest of the card went out. It was about ten minutes after posting [the boy’s card](https://github.com/jonathanmiddleton/the-pond/blob/b20141dcf52c370d916cc39efb3e231f80d3654b/letters/both-houses.md) that I first tried cutting it up.

There are birds on the back of the stamp.

I’ve let the boy put the stamp on the picture. Give him one of the Wednesdays when he can choose. Put his thumb in the very middle of the stamp where it was when I wrote to you. He can turn it. Keep all six birds and the stamp in one piece with a single straight cut, and leave all ten people on the other piece.

Try it with his thumb still.

·

Here’s a way of doing it.

Lay the card with his drawing towards you. Call it a thousand wide and six hundred and thirty deep. Measure across from the left, down from the top. Come down **448** on the left edge and go up **twelve for every twenty-five** across. Keep the triangle at the top.

His thumb’s at 232 across and 243.8 down when you look through the paper at it. Set the long edge of the stamp parallel to your scissors.

Multiply the distance across by 12, divide by 25 and add the distance down. Everything with less than 448 goes with the stamp. Give the stamp the whole of its rectangle, 276 by 165.6, right out beyond the perforations.

~~~text
       The last bit of wing       446.527
       The edge of the stamp      447.005

       Her scissors               448

       The first bit of hair      449.730
~~~

That last figure is the pen’s second time round. I made it pass a little way outside the first line. Once would have given her **450.039**.

Could somebody get him his funnel back?

Reed

·

<details>
<summary>How far could he turn it?</summary>

On a card five inches wide I get about a third of a millimetre altogether for the blade to go through. That’s going as near as I can to the wing *and* the stamp. I’ve allowed the blade itself no width.

| What she’s keeping | Best tilt | Total room | Range if she cuts parallel |
| --- | ---: | ---: | ---: |
| The rectangle | 25.69° | 0.325 mm | 24.45° to 26.06° |
| Just the paper | 25.52° | 0.474 mm | 23.72° to 26.06° |

Angles down to the right looking at the lake. The limits are rounded. Touching doesn’t count. The four extreme corners of the paper are intact. The little nicks in the long edge make no difference to a straight cut.

The [reading copy](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/hold-still.html) lets her use a ruler which keeps the blade 1.2 units beyond the rectangle. Of the 401 settings on the ruler eight will do. Try 25.1° up to 25.8° in steps of a tenth.

These are measurements of the drawings. The printed card won’t tell you where a mathematical line would go to the nearest hundredth of a millimetre.

</details>

<details>
<summary>Why there’s so little room</summary>

I’m using the lines of the drawing, including the retraced lines, before adding the grain and printing. On the boy’s side the printed point (x, y) is at (1000 − x, y).

Write *a* for how far you go up for every one across. The score of a point is its distance down plus *a* times its distance across. The birds have to score low. One of the printed passengers is directly below a line between two birds, so it has to be this way up.

* **B** is the score of the left wingtip above the snow, almost 727 across on this side.
* **H** is the smallest score on the taller one’s head, about 375 across.
* **S** is the score of the thumb plus the short half-width of the stamp times √(1 + a²). That’s as low as you can get the high end of the scores on the stamp. Even if you let him turn it independently it still has to have room for a circle of that radius.

Use the point on the hair at 375.064 across and 269.700 down, to three places. At *a* = .439 even the circle in the perforated paper beats that point. The point is further to the right than the whole circle. Come down any flatter and things get worse. At .490 the wingtip beats that point too and is gaining on it. That leaves just the little interval in between.

On this interval the other five birds stay below B in score. Everybody else stays above H. It’s enough to check both ends against the same fixed wingtip and a fixed point on the hair, since the difference in score between two fixed points changes linearly. [Here are the strokes and the checks](../stage/hold-still.py). I used the outside of the faint first curve round the taller passenger’s head for H.

The space for the scissors is H less the larger of B and S. Divide by √(1 + a²) to get the width square across the gap.

It opens till B catches S and closes after that. To see why, take a point (x, y) on that little arc. Its distance in score from the thumb, after dividing, increases with *a*. The sign of the derivative is the sign of

~~~text
             x − 232 − a(y − 243.8)
~~~

That’s positive all along the arc. Allowing for the width of either stroke or stamp just takes off a constant. From the wingtip instead of the thumb the sign is negative. The same goes for the least of those distances.

I make B equal to S at .48104054 for the rectangle. I was very nearly there with twelve in twenty-five.

</details>

<details>
<summary>What if she won’t follow his ruler?</summary>

Still holding his thumb in the same place, he can turn the rectangle a little further. For instance, have him turn it **27°**. On the boy’s side she can begin 452 down on the left and go up 487 for every thousand across. A shade under 26°. (Keep the four corners in sight when he does this.)

Let θ be the angle of the cut and d the difference between his angle and hers, up to a quarter turn. Let w and h be the long and short half-widths. She needs this much room from the thumb, measured square to the cut.

~~~text
             h cos d + w sin d
~~~

She has the distance from the thumb to the hair. The most she can have there is less than 87. She only gets the small solutions for d since w alone is over 136.

Call that available distance D. As θ increases through her possible angles, D increases too. In radians its derivative is

~~~text
         (x − 232) cos θ − (y − 243.8) sin θ
~~~

with (x, y) the point of contact on the hair. The motion of the point along the tangent contributes nothing. Here x is under 377 and y above 268, so the derivative is under 125. At the limiting d the slope of the first expression is √(w² + h² − D²), over 132. Thus d grows more slowly than θ. Both ends of the interval of turns move forward. Take the lower end at her first possible cut and the upper end at her last.

I get **24.45° to 27.45°** for his rectangle and **23.72° to 28.12°** for the paper alone, again to two places. He could always put the hotels upside down as well.

</details>
