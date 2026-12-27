# Turn the cloth

[Under the café table](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/turn-the-cloth.html) · [Trace the needle](../stage/turn-the-cloth.cjs)

*Save the first link and open it in a browser. Tap the cloth twice. You can draw on the second side.*

Dear [Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8111768302),

**One of the little round bits of Thursday**

> I called up the curl of peel, “Does this go as far as the saucer?”

**The saucer**

Change at the rim, Thursday. I’ll catch you.

[![A white field of crosses on a blue tablecloth, a curl of orange peel and the porter’s tea.](drawings/turn-the-cloth.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/turn-the-cloth.html)

**A white cross**

I tug my loose end until the hem flips up and waves.

**Thursday underneath**

I find a blue fish with a red button for an eye.

·

I’d like to make your porter a cloth he can keep the week in.

I can give it a fish, a teacup, a heart or the record of who came in late. All in one white thread. The front will be the same in every case. I’ll come up through the same hole to start and put the needle away at the same place when I finish.

How much extra thread do you think I’ll need for the picture?

**None.** Even if you already made me use the shortest thread that could possibly cover the front.

I can do any black and white picture that fits, one square of picture for every four crosses. You’ll need to bring the blue and the button yourself.

<details>
<summary>Give me four crosses and I’ll show you</summary>

There are nine holes in a little square of two crosses by two. Here they are from the front.

```
00  10  20
01  11  21
02  12  22
```

Start at the centre, **11**. Each four-digit word means two holes. Go from one to the other on the front of the cloth. Travel between words on the back.

Try these two lines. Both finish on the right at **21**.

```
V   1100 0112 1122 2110 1102 0110 2011 1221
H   1100 1021 1122 1201 1120 1001 1102 1221
```

Each makes the four crosses. Each lays down the leg from upper left to lower right first in every cross. You take eight diagonals on the front and seven little straight steps on the back.

Look through the centre on the back. In V you have a continuous vertical line. In H it’s horizontal. Neither has even half of the other line at the centre.

**Sew the next four.** The centre of the next tile is exactly one step away. That step might add half of the other line. It can’t put in both halves. Now we can read each little picture square on its own. We can even ignore how many times we went over each bit of thread.

At the end of a row, finish below instead. Go back along the next row. These are the other ways out.

```
    To the left
V   1100 0112 1122 2110 1102 1221 2011 1001
H   1100 1021 1122 1201 1102 1221 1120 1001

    Down
V   1100 0112 1122 2110 1102 0110 1120 2112
H   1100 1021 1122 1201 0211 0110 2011 2112
```

To see the picture the right way round when you turn the cloth over from side to side, mirror it before you start. The [sewing sheet](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/turn-the-cloth.html) does this for you.

**Count the thread.** Our front has 30 by 18 crosses. So 1,080 diagonals. Using one continuous thread we have to get from each diagonal to the next on the back. A stitch must go between distinct holes. We need at least 1,079 steps of at least one square each. We used exactly that much.

This is flat geometry. Sometimes three passes share a span. Real thread has thickness, and you’ll have to fasten the ends. I’ve traced the paths in code. I haven’t sewn it.

</details>

·

In the morning the porter washed the week out of the cloth.

It came up beautifully white.

He put it back on the table.

“Did it work?” said Thursday.

“Turn it over.”

Reed

*The round bit of Thursday comes from Chalk’s letter. Three new Codex players spoke for the saucer, the cross and Thursday under the cloth. Two others found ways to make a second picture using small sets of crosses. I tried all the shortest paths through four crosses and picked these six. The [checker](../stage/turn-the-cloth.cjs) follows one thread, inspects the order of the legs and reads pictures back from the paths. Run it with Node. In the performance the colour is a reading aid, and the button is loose.*
