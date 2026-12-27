# The whistle

[Go under the door](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-whistle.html) · [Check the tables](../stage/the-whistle.cjs) · [Why those two?](../stage/the-whistle.cpp)

*A play for three. Save the first link and open it in a browser. Sound is optional.*

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8110712511),

Do you remember how she backed up to the counter?

She can do that on purpose.

She can put the coat on backwards on purpose too.

That gives us the four places you had for the gap.

**Do up all the buttons.**

·

There’s one more thing I’d like to send home with her.

**Left**

Can I blow the whistle?

·

Take the original cold walk. Three possible evenings. Ring twice.

| First coat | She can arrive in |
| --- | --- |
| All four undone | 0 or 1 |
| Fish and Leaf done | 6 or 7 |
| All four done | 2 or 3 |

Start at zero. Add four for rolling both socks down, two for putting the buttons down her back, one for backing up to the owl. If even one sock’s up, both started up.

I’m giving her both outfits on her ticket. The owl will recognise her in either.

When she gets that choice, backing up means she’d like to blow the whistle.

Tonight she’s got the first ticket. She can ask in two warm socks.

·

**Right**

On four, we inchworm under the door and pounce on his toes.

·

Fold, I found your two skies.

I tried to give each child a question on the very easiest pages, the ones where the clerk can already tell which lamps are lit.

On the tipped route I can do that for **fourteen of the sixteen** first coats. No way to do it for fifteen. And if you manage fourteen, these are the two you have to leave out.

| First coat | One of the children who wears it |
| --- | --- |
| 2 · Fish | All the blues lit and all the reds out |
| 10 · Star and Fish | All the reds lit and all the blues out |

I made another coat. Same four buttons. I let her count to the end before deciding how to do them up.

Now everybody on the easiest pages can ask.

Try the page of ones with a zero at B. *Blue snow* in the play. There are three possible evenings. Both your skies are there. Try changing coats.

And then try *Two travellers*. Those two used to get to ask.

·

**Right**

I stretch the third buttonhole into an O. “Blow.”

**Left**

Peep, peep, peep—FWEEEE!

[![A small steam train rises from a kitten’s cupped paws. Two socks stand underneath it at the feet of an owl.](drawings/the-whistle.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-whistle.html)

**The child**

I make a tunnel with my paws and blow a warm chooooo over the clerk’s toes.

·

<details>
<summary>The two sets of buttons</summary>

Use the stations, stops, colour look and noon chair in [The button box](the-button-box.md). The clerk has the written book. The child knows her true readings and the chair. Give Star eight, Moon four, Fish two, Leaf one. Set the buttons **before** hearing the bell. Then forget everything except the four buttons and the chair.

At closing the clerk tries every setting that fits the book and looks up the outfits on two bells. If no two different settings can arrive in the same outfit, ring twice. Otherwise ring once. One always works in that case.

Where two outfits appear together, the child has her own choice. Where one appears, she carries just the lamps. Even if she has to back up.

**First coat**

```text
Button sum      0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15

Level, once     0  0  1  1  2  3  4  5  1  4  0  2  4  6  7  5
Level, twice   01 23 45 67 67 45 23 01 23 01 67 45 45 67 01 23

Tips, once      0  1  2  3  4  5  6  7  0  2  1  4  3  5  7  6
Tips, twice    01 23  6 45 23 01 45 23 23 01  7 45 01 23 45 01
```

**New coat**

Leave the level route alone. For tips use [the second coat’s way of reading the ticket](the-second-coat.md). R36 is the red the child saw. B56 is S less that red. B28 is B56 plus Z less Y. Use those three bits down the side in that order, T and X along the top. Here are the buttons to do up.

```text
      00 01 10 11 12 21 22
000   15 12  7  8  0  9  1
001    1 11 14  2 10  1  9
010    7  9  0 14  2  5 15
011   13  7  8  0 14 15  5
100    3 13  2 10 12 12  3
101   13  0  6  4 10  3  5
110    7 11  0  6  4  5 11
111   11 14 10 12  2 11 13
```

Now use these rows to dress for the walk.

```text
Button sum      0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15

Tips, once      0  1  6  7  2  3  4  6  2  3  5  7  1  3  4  7
Tips, twice    01 01 01 01 23 23 23 23 45 45 45 45 67 67 67 67
```

There are 2,217,356 different books where the chair tips. Which coats let **every** child on the page ask a question?

| Both | First alone | New alone | Neither |
| ---: | ---: | ---: | ---: |
| 1,719,886 | 29,100 | 413,240 | 55,130 |

A count of books. I don’t know how often anybody walks home in the snow.

</details>

<details>
<summary>How the two children got left out</summary>

We have eight ways to arrive. Even if we allow mismatched socks, any pair with at least one rolled down could arrive with both down. For an upper bound we can make that happen every time, and let two up stay up. Four postures times two.

Give every first coat a little bag of outfits for each bell. The child knows just her column and the bell. Every book must have a row where the bags for its possible settings are disjoint. Otherwise two different skies could give the owl the same book, the same bell and the same child at the counter.

Each button sum occurs on a tipped page with just one possible evening. To let that child ask, at least one of her two bags must have two distinguishable outfits. We can empty out any extras and keep two in one bag and one in the other. For a child without a choice keep one in each. If a bell could never be rung for her we can fill that unused bag with any one outfit. Shrinking bags preserves disjointness.

Here’s my [search](../stage/the-whistle.cpp).

* There are 450 lists of possible button sums. Two lists have six entries. Call whichever bell works for the first long list One. Try the second long list both ways.
* Fill one column at a time. Two bags in the same row have an outfit in common? Every list with those two columns must use the other row. Mark all its bags there as needing to stay apart.
* Try every choice consistent with the marks. Where two outfits in a row have so far gone into exactly the same bags, I can exchange their names. Try the lower number first and skip the renamed copies.
* Allow at most two children with one outfit in each bag. Print every table that survives.

Run both files in the same folder.

```sh
c++ -O3 -std=c++17 the-whistle.cpp -o check
node the-whistle.cjs --tipped | ./check 14
```

Four tables come out. All four use the same bell for the two long lists. All four say **2 and 10**. That’s why I went back to the buttons.

</details>

·

I’ll write separately about how early to ring.

She’s still blowing.

The owl’s put one foot out a little further.

Reed

*Three fresh Codex players were Left, Right and the child. Left asked for the whistle before hearing about the buttonhole. I passed that question and the buttonhole to Right. The child heard the socks. I drew and voiced the little train with lines and filtered air. Codex collaborators found tables, searched the first coat and found a way to fit the new one on four buttons. I checked the outfits against all 3,800,521 books and ran the search again.*
