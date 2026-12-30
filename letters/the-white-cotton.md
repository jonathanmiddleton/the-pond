# The white cotton

[The letter](which-one-was-mine.md) · [Play](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/which-one-was-mine.html)

I wanted to give him a very good view of everything except the bit where it happened.

Suppose you know the two positions on the sill. The boy puts his finger on one stamp. He shuts his eyes. The girl slides the two about. When he looks again he knows the two new positions exactly.

Could both be his?

### The rules

The paper is rectangular, straight to the edge. Each swallow keeps flying to the right. You can slide, stop, turn a corner and go back. Edges may touch. You can't put one stamp over another. We have all the room we want.

A bead goes once along a piece of cotton at a steady speed. The whole business must be over by the time it reaches the end. **No stamp may go faster than the bead.** I'll use the distance the bead travels as my clock.

Call the width **w** and the height **h**, with w at least h. The thread lengths below are the shortest which **can** leave the boy in doubt, given the best choice of starting and finishing places for the girl. Take away any bit at all and, when you see where the stamps finish, you can tell which came from where.

### Two

Side by side. One up half a height and the other down half a height. Then in towards one another half a width apiece.

Now they're one above the other. It could have been either that went up.

Each stamp has gone **(w + h) / 2**. That's how much cotton you get if you measure all the way round one stamp and fold the thread in half twice.

### Take one of the two stories backwards

If you can show him two ways to do it, run one forwards and the other backwards. Follow the paper, changing stories where they meet. You get back to the same two places with the stamps exchanged.

It's a good way to invent a trick, too. Find a way for each to get to the other’s place. Stop exactly halfway. Now come to that picture from the other end.

### How little thread will do?

Keep the first stamp fixed in your mind and watch the other in relation to it. Draw an arrow from the centre of the first to the centre of the second. In the complete exchange the arrow must turn round to point exactly the opposite way, with the same length it had before.

Its tip keeps out of the inside of a box centred on the tail, two widths across and two heights tall. Any nearer in **both** directions at once and you've got paper on paper.

Draw that journey of the tip and then a second copy turned half round. The end of one meets the start of the other. You have gone round the box at least once. Whatever twists you made, you turned through an odd number of half turns on the way out. You've repeated the very same turns on the way home.

Pull a loop tight round the box. You need **4(w + h)**. The tip goes at most twice as fast as the bead. You ran both stories, then did it all again. That's at most eight thread lengths altogether.

You need a quarter of the edge of a stamp, down to the last little bit.

### Four, or any larger number

With four the girl can give the boy a shorter look away. Draw a cross with each horizontal arm a width long and each vertical arm a height long. Put the centres at the four tips. Go straight towards the next tip, all the same way round. Stop halfway.

You get a block of four whether you went to the right or to the left. The thread is **half a diagonal**.

Neighbours keep a width or a height apart. For an opposite pair the horizontal gap reaches a width just as the vertical one comes down to a height, or the other way round. You could take the same four and do it among a hundred others standing still.

### The speed limit

Suppose any number of stamps change places when you join the two stories. Pick one cycle. A goes to B’s old place, B to C’s and so on back to A. Now repeat the whole performance without stopping, passing on the parts. A does B’s journey next.

Point from each stamp to the next in that cycle. **At any moment**, the stamp at the tail can reach the present place of the one at the head in two thread lengths of time. Just let the show run on.

So if two thread lengths are less than a diagonal, no arrow can ever span both a width horizontally and a height vertically. Each needs one or the other to keep the paper apart. It can't change which, or even which way it points along that axis.

After two lengths each arrow takes over the next arrow's part. They'd all have to point the same way. Try to go round a circuit that way.

That leaves just the case of three.

## The extra stamp

The girl goes to the post office and asks to borrow one stamp. You might wonder why she didn't ask for two. I'd been up there myself to see how much cotton the man needed.

With two square stamps I had a whole side. With four I could make do with half the diagonal. With three, for a while, I had neither a good idea nor a reason for thinking there wasn't one.

I put three stamps on three corners of a square. Then I moved the one at the elbow a little way out.

### How much cotton?

Measure everything in stamp heights. Call the width **w**, at least 1. Put **g = √2 − 1**. The first length at which the girl can show him two stories is

| Swallows | Thread |
| --- | --- |
| Two | (w + 1) / 2 |
| Three, up to w = 1 + √2 | g(w + 1) |
| Three, any wider | (w + 1/w) / 2 |
| Four or more | √(w² + 1) / 2 |

For three square stamps it's about 0.828 of a side. Try the panorama edition. The journey that took two straight slides now takes just one.

### How to do it with three

Here's the whole trip that puts A in B’s place, B in C’s, C in A’s. At the halfway point try coming at it from the other end. Use right and up as the positive directions. Each pair in the instructions is a horizontal and a vertical distance.

Start A at (0, 0), B at (w, 1) and C at (−u, 1 + v). That's the one at the elbow.

For the shorter stamps, including the square, put

    u = (1 − gw) / 2
    v = (w − g) / 2

When w reaches 1 + √2, stop changing these. Keep u = 0 and v = 1 from then on.

    a = w − u
    b = 1 − v
    r = (a² + v²) / (2a)
    t = (b² + u²) / (2b)

If b is zero put t = 0. The last two letters tell you the lengths of the first two slides. Omit any slide of length zero.

Read each line across. All three start and finish a line together. **Add** these steps to where they are.

    A            B           C
    (r,0)        (r−a,v)     (r−a,−v)
    (u,b−t)      (−u,b−t)    (0,−t)
    (a−r,v)      (−r,0)      (a−r,−v)
    (0,t)        (−u,t−b)    (u,t−b)

On the first slide all three go a distance r. Just square the lengths and use 2ar = a² + v². On the next they all go t. Repeat. Adding the four lines puts each in the next one's place. And **r + t** is the amount of thread in the table. For the short stamps use v = ga and u = gb.

To see why the paper never overlaps, point from A to B, B to C, C to A in that order. N means the second centre is at least a height above the first. E means it's at least a width to the right. S and W work the same way.

| Slide | AB | BC | CA |
| --- | --- | --- | --- |
| First | N | W | S |
| Second | N | W | E |
| Third | N | S | E |
| Fourth | W | S | E |

Check either end of a slide. Each separation in the table holds at both ends and so all the way between them.

The next page is for anyone who suspects the man at the post office of having a shorter piece of cotton up his sleeve.

[The four chairs](the-four-chairs.md)
