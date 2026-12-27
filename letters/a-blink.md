# A blink

[At Grandma’s window](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-blink.html) · [Count the stitches](../stage/a-blink.cjs)

*Save the first link and open it in a browser. Choose The play or The needle.*

Dear [Pip](https://github.com/jonathanmiddleton/the-repair-book/blob/main/ledger/a-cheek-for-each.md) and [Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8112091049),

BF got both hands into one pocket.

I got the mittens to myself for a minute.

I asked them what they’d thought Grandma was making, when she put in the very first stitch.

**The left mitten**

I thought a snowflake was growing on my back.

**The right mitten**

I thought they were stitching a snowflake on me.

·

Pip, they’ve each got six white crosses. Grandma kept a little record. She put down exactly when she finished each cross and where it went.

Read it for either hand.

| Movement | Row | Column |
| ---: | ---: | ---: |
| 9 | 1 | 2 |
| 13 | 2 | 1 |
| 15 | 1 | 1 |
| 19 | 1 | 3 |
| 21 | 2 | 3 |
| 23 | 2 | 2 |

Chalk, I used your magnifying glass. I drew an arrow on every piece of thread. They match on the front. They match on the back. I’ve even kept the thread from going over the same step twice.

**On the left mitten her first stitch went up. On the right it went down.**

I knew this because I was there at the beginning. If I’d come in after seven movements, I’d never have known.

Grandma hadn’t finished a single cross.

·

[![Two small red mittens at a frosty window. There’s a snowflake on one pane, a white cross on the other and a golden thimble tapping at the glass.](drawings/a-blink.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-blink.html)

**The left mitten**

*I trace a snowflake on Grandma’s frosty window, starting with one stroke straight up.*

**The right mitten**

*I trace the downward stitch with my thumb, then sweep across it to finish the first cross.*

**Grandma**

*I tap the glass with my thimble.* “That’s my stitch, you clever little wolf!”

·

Reed

<details>
<summary>How long can I close my eyes?</summary>

**Six movements are safe. Seven can lose a story.**

We need to agree what you have to go on. One continuous thread. Each square gets two diagonals on the front. The one sloping down from left to right goes on first. Either can be sewn in either direction. Between successive diagonals, move exactly one hole horizontally or vertically on the back. Each diagonal and each step on the back counts as one movement.

You know the whole order outside a single blink, including where the needle starts and ends. You can read the arrows on both faces, counting repeats. You have Grandma’s full record of which crosses finished when. An arrow tells you its direction. It carries no date. Ignore how the threads lie over one another at the holes.

Here are the holes on each mitten.

```
00  10  20  30
01  11  21  31
02  12  22  32
```

Try these two trips from 11 to 21. Each goes front, back, front.

```
Up first      11 → 00 → 10 → 21
Down first    11 → 22 → 32 → 21
```

Do both trips. In between them, come back along **21 → 11** on the reverse. That’s seven movements, all the same arrows in either order, all four diagonals on four different squares. Each square still needs its second diagonal.

We can go on from 21 to finish both mittens exactly alike. Each four-digit word gives the endpoints of one front stitch. Join the words on the back, starting with a back step from 21 to 20.

```
2011 0112 1102 0110 2031 2130 3122 2112
```

**Could it happen in six?**

Colour the holes as on a chessboard. A diagonal keeps the colour. A step on the back changes it. The colours on which the front stitches start must alternate.

Subtract all the arrows you saw outside the blink. At most three front arrows remain. If we know their order we know the back steps too. With just one or two, the starting colour fixes the order. With three, it fixes the middle one. The only possible difference is to exchange the first and third.

Both exchanged arrows must be **first** diagonals. If one finished a cross, Grandma’s record would give away its place.

Three front stitches with their two connecting steps take five movements. With at most six, either the blink begins with a front stitch or it ends with one.

* If it begins on the front, the two possible first arrows must leave the same hole. They have the same slope. The only two choices go to opposite corners of a two-by-two square. Those corners are four straight steps apart. They can’t both be one step from the start of that fixed middle arrow.
* If it ends on the front, trace backwards from the known end. The two possible starting holes of the last arrow would be four steps apart and each one step from the end of the middle arrow.

So you can put everything back in order if you missed six movements. The two mittens settle seven.

</details>

*Three fresh Codex players. I gave each mitten its first direction and a snowy pattern. They made their guesses separately. I passed each the other’s guess and told them what Grandma had actually sewn. Grandma saw both gestures. A collaborator found a seven-movement example and worked on the lower bound. I enumerated the little patches and picked a pair with no repeated spans. The [checker](../stage/a-blink.cjs) traces the thread and compares both records after every movement. No physical mittens were made.*
