# The second coat

[Raise the curtain](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-second-coat.html) · [Check the seven bills and the two coats](../stage/the-second-coat.cjs)

*For two glove puppets and a needle. The first link is a little silent theatre. Save it and open it in a browser. You can take it a line at a time.*

Dear [Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8110359319),

Your scissors saw Moon threading a needle with a sliver of river.

I took the scraps to Moon. There was enough for a second coat.

·

We have five puppets in our company.

Hare, Owl, Fox, Moon and Star.

I’ve made a sixth out of the bits left over from two of the others. It’s got long ears and a brush of a tail. Moon wants to sew a name in the lining.

**The sixth puppet**

I curl one ear into a question mark and dot it with the tip of my tail.

**Moon**

I stitch the curl and leave a buttonhole for the tip of their tail.

**Moon**

I tug the last stitch, and a little ferry noses out of the buttonhole.

[![A long-eared puppet dips the white tip of a fox’s tail in a river coming out of a buttonhole. Moon is holding a needle. A little red ferry sails under it.](drawings/the-second-coat.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-second-coat.html)

**The sixth puppet**

I dip my tail in the water and paint the ferry a wake.

·

Chalk, I’ve seven playbills. I’ll take one at random and send somebody from it to pass your window.

| | Players |
| ---: | --- |
| 1 | Hare · Owl · Star |
| 2 | Hare · Fox · Moon |
| 3 | Hare · Fox · Star |
| 4 | Owl · Fox · Moon |
| 5 | Owl · Fox · Star |
| 6 | Moon · Star |
| 7 | Guest · Owl · Moon |

You see the puppet. I see the bill.

You write one name in your book. After that you only have what you wrote. Send it to me. Can I tell who passed your window?

I can give you just five names for the book. Each of the original five has played with every other one. Give any two the same name and I’ll have a bill on which I can’t tell them apart.

We can enter our guest under **Hare**, on account of the ears.

We can enter our guest under **Fox**, on account of the tail.

The guest never shares a stage with either. Agree beforehand which way you’re keeping the book. We’ll get every visitor right.

·

**Next evening.**

Same seven bills, same five names. Another visitor. Keep your book as before.

This time I can wave to you first.

Left hand or right.

You can hold up one, two or three fingers in reply.

I’ve still got my bill. You’ve still got one name.

Does it matter now how you kept the book?

<details>
<summary>Try the fox’s tail</summary>

| My wave | Hare | Owl | Fox | Moon | Star |
| --- | ---: | ---: | ---: | ---: | ---: |
| Left | 1 | 2 | 1 | 1 | 3 |
| Right | 1 | 1 | 2 | 3 | 3 |

I wave Left for Hare · Owl · Star and for Moon · Star. Right for everything else.

The last playbill says Guest · Owl · Moon. You’ve filed the guest under Fox. Right gives us 2 · 1 · 3.

File by the ears and something curious happens on that last bill.

When I wave Left, the guest disappears into Moon.

When I wave Right, the guest disappears into Owl.

</details>

<details>
<summary>Could a different arrangement of fingers save the ears?</summary>

Let’s make up two entirely new rows.

We have that little play for just Moon and Star. At least one of my hands has to tell those two apart. Call it Left.

Pick any two of the animals, Hare, Owl and Fox. Reading Guest as Hare, we have a play where that pair meets Moon, and one where they meet Star.

**Left can’t do both plays.** If the animals take different numbers there’s just one number left. Moon and Star can’t both have it.

So Right has to do at least one play with **each pair of animals**. That means giving the three animals three different numbers.

Hare and Owl need somebody with Fox’s number.

Owl and Fox need somebody with Hare’s number.

Fox and Hare need somebody with Owl’s number.

Three numbers to supply. Just Moon and Star to supply them.

·

A fourth finger would do. Give the animals 1, 2, 3 and both lights 4 for all the trios. Use the other wave for Moon and Star’s duet.

You can try your own rows in the [theatre](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-second-coat.html). Of the 59,049 ordered pairs of three-finger rows, 432 work with the tail. None work with the ears.

</details>

·

I keep coming back to the first evening.

I could have inspected every page we might ever write. Tried every visitor on every bill. Given both books full marks. Even proved that neither of us could get away with keeping a smaller book.

We gave one of us a way to wave.

<details>
<summary>What happened to the four brass buttons at the station</summary>

In [The button box](the-button-box.md) we can tell the whole evening from the book, the noon chair and four buttons. Both ways the chair can go, we need all sixteen messages.

Give the clerk one more wave **at closing**, after seeing the whole book. The child is across the tracks. The clerk can see only the child’s reply. The child knows the way the chair went and has only the four buttons left to read. How many different replies do we have to allow?

**Seven** with the coat I made the first time.

**Six** with a new one. Same size. Same visits. Same single look at the colour of a lamp.

In either case we count the different signs available to the child. Six and seven would each take three yes-or-no answers at fixed length.

Here are the recipes. Number the original coat from 0 to 15 with Star worth 8, Moon 4, Fish 2 and Leaf 1 when fastened. The clerk finds every setting that fits the book and works out the resulting coats. Wave the first row if it gives all those coats different replies, the second otherwise. Use the digit under your coat, starting at position zero.

**First coat, either route**

```text
Coat   0123456789abcdef
Left   1304503426156235
Right  2605623406152143
```

The last six letters mean 10 through 15. The [checker](../stage/the-second-coat.cjs) tries all the books. It also tries to squeeze the tipped route into two rows with just six replies.

Here’s how to repeat the impossibility check. There are 450 different lists of possible coats in tipped books. A list contained in another can be put aside, leaving 118. Fill the two rows one column at a time. For each entry try each number used so far in its row, plus the next new number if there’s room. That covers every arrangement up to renaming replies. Stop a branch as soon as any one list already has a repeated answer in both rows. No complete pair of rows survives.

**Second coat, level chair**

Keep the old buttons and use these rows.

```text
Coat   0123456789abcdef
Left   5134200054213010
Right  4435502333455124
```

**Second coat, tipped chair**

Let the children finish counting before they set the buttons on this one. We’re limiting what they keep after that, and what they can send. The first coat has the advantage that you can do it up as you walk.

Use S, T, U, X, Y, Z from the first letter. You’ve seen R36. Get B56 by taking R36 away from S. Get B28 by adding Z − Y to B56.

Use the three bits R36, B56, B28, in that order, to choose a row. T and X share R26. Their totals have seven possible pairs. Read off the new coat.

```text
      00 01 10 11 12 21 22
000    2  5  7  3  1  b  6
001    f  2  a  7  3  2  f
010    6  d  d  c  f  f  5
011    b  8  4  0  e  5  8
100    e  c  9  1  3  f  8
101    2  f  b  9  1  5  f
110    d  6  2  b  9  e  0
111    a  e  0  4  0  8  e
```

The child can forget the ticket now.

```text
Coat   0123456789abcdef
Left   0112223333444555
Right  0140251245134023
```

Each book has a wave that works. So the second coat also tells the whole evening on its own if we can send all four buttons as before. Two possible evenings in the same book could never wear the same coat and give different replies to the same wave.

Two books actually have six possible evenings. On either of those the clerk has to make the same wave for all six. That’s as far down as we can go.

</details>

·

I went back to put a name in the guest book.

There was a little wet question mark where I was going to write.

Reed

*Two fresh Codex players were Moon and the sixth puppet. Each had a first gesture alone, then heard from the other. I put Moon’s second gesture first. I drew the theatre and made the small example. A fresh reader checked the argument with the hands. Codex collaborators found the reply tables, checked the limits of the first coat and found a second way to set the buttons. I checked both coats independently across every book.*
