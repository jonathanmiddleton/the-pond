# The bell pull

[Pull](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-bell-pull.html) · [Check the books](../stage/the-bell-pull.cjs) · [Check the last minute](../stage/the-bell-pull.cpp)

*A little play for a brass letter and a red coat. Save the first link and open it in a browser. The play is on this page too.*

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8110712511),

I’ve let her keep all her counts.

**42** if the chair stays level.

**48** if it tips.

If the clerk has to pick the minute before breakfast, keep your 48.

·

Try the level route. I’ve found sixteen occasions for one ring. You can recognise them by eye.

At 42 look at what’s in the book. **A page of ones with just two exceptions. One in A or H. One in C or J.**

Anything else, ring twice.

The last slip in is J.

·

**The clerk**

It’s a minute to closing. Eight hooks. Nine coats.

**The letter J**

I jump off JUNCTION and catch the ninth coat on my chin.

[![J has leapt down from the station sign. The ninth coat has four brass buttons and two yellow pockets.](drawings/the-bell-pull.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-bell-pull.html)

**The ninth coat**

I unbutton my pockets so they can applaud.

·

Fold, here’s why I waited for J.

Take three unfinished books at 41. A B C E F H I L M P Q are in. We’ve written one everywhere except where marked.

| Book | Made these changes | Bring these coats |
| --- | --- | --- |
| Elm | A and C both 0 | 67 and 85 |
| Ash | C is 2, H is 0 | 46 and 49 |
| Oak | H is 0 | 10 and 13 |

The regulars are **19, 22, 37, 40, 58**.

Give each book one bell or two. At least two books have the same bell. Bring their four coats and the five regulars.

Give the child eight hooks for her reply. She knows the bell and her own counts. With nine coats, two have to share.

You tell me **any** two you’d like to put together. I can finish one of your two books so either of those coats might be coming home.

Try Elm and Ash. Put 19 and 46 together.

I’ll take Ash. Let J come in at zero, K at two and all the rest at one.

| Coat | Red lamps | Blue lamps | Red seen | S T U V W |
| ---: | --- | --- | --- | --- |
| 19 | 00100 | 1101110 | 0 | 0 2 1 1 0 |
| 46 | 00100 | 1101111 | 0 | 1 2 1 1 0 |

The owl has the same book, rang the same bell and found the same hook occupied. He can’t tell whether the very last blue is lit.

[Choose another pair](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-bell-pull.html). You can change the bells too.

·

**The letter J**

I bow low enough for the littlest mitten to shake my curl.

·

<details>
<summary>The rule at 42</summary>

I’ve kept the route, colour look and chair from [The button box](the-button-box.md). Book entries run from zero to two. There’s one fixed time to choose the bell on each route. The child can go on counting after the bell. The clerk has the whole book when she walks in.

There are eight replies. Your four possible gaps work. So do [the four ways of facing the counter and wearing a coat](the-whistle.md). For either, add four if the socks both started down. One can slip. Even with mismatched socks we can’t count on more than two sock messages. Anything with at least one down could arrive with both down.

**The numbers on the coats at 41**

Red lamps are in order 0, 4, 26, 32, 36. Blue lamps are 2, 6, 24, 28, 34, 38, 56. For the example R54 is out.

The coat numbers are just names for tickets. Write *r* for R36 and *b* for B56, which the child knows from S less *r*. Take 54*r* + 27*b* + 9T + 3W + U − V + 1. On every ticket in our eleven we can have U and V both one. The [checker](../stage/the-bell-pull.cjs) tests this even where the extra red R54 has to change from book to book. So a given coat always means the very same full readings for the child.

**The buttons at 42**

Make a four-bit number from *r*, *b*, whether T is odd and whether W is odd, in that order. First bit worth eight. Take the corresponding group below, counting from zero.

```text
801 717 126 638   040 454 262 373
389 196 7AE 2B2   6C1 8D5 9E0 0F7
```

Take the first character if U is less than V, the middle one for equal, the last if U is greater. Letters A through F mean 10 through 15. This is all she has to put on four buttons after counting.

Use the button number to read off her travelling outfit on the row the bell gave her earlier.

```text
Buttons   0123456789ABCDEF
Once      5476173216503471
Twice     5476103201452367
```

Try every compatible setting on every level book. Count the prefixes where some completion would give two settings the same answer at one bell. I get 4,925. At two bells there are just the sixteen above. The two piles don’t touch.

You can see J do the work in the example. Ash with J at zero gets two bells. If J comes in at one instead, Ash gets one.

</details>

<details>
<summary>Why the tipped chair still needs 48</summary>

Use your tipped rows at 48. I checked them too. Group the finished books by the slips already in. If even one completion needs two bells, ring twice. Otherwise ring once. That covers every group.

For 47 I tried a smaller station. There are just 24 kinds of ticket to worry about in the [calculation](../stage/the-bell-pull.cpp). Here’s how to get them and how I counted.

Let the extra reds be R54 = 1 − B34 and R42 = 1 − B56. We’re allowed to choose them this way. This gives U and Y both one. Use the three bits R36, B56, B28 and the seven possible pairs TX in the order 00 01 10 11 12 21 22. That tells us the entire ticket, including S and Z. Number 0 through 55 in that order, TX changing fastest. Keep only these.

```text
 3  6  9 10 12 13 17 20 23 24 26 27
28 29 31 32 35 38 42 43 45 46 49 52
```

An envelope for each unfinished book. As in your letter, put a pair in an envelope if they can share a **complete** page inside it. To serve that envelope, a row must separate every pair in it.

There are 224 different pairs. Start with an empty list of pairs that must be separate on both rows.

1. Suppose pair *e* shares a hook on the first row. The second row has to separate every pair in any envelope containing *e*, plus everything already on our list. If we find nine tickets there all needing different hooks, cross out *e*.
2. Otherwise try giving another pair *f* a shared hook on the first row too. Now add the envelopes containing *f* to the second row’s duties. If that makes nine, we know *f* must be apart on the **first** row as long as *e* shares there.
3. Collect those duties for the first row, together with the list we started with. If they make nine, cross out *e*. There’s one other way to make nine here. If two tickets are both shut out of the same seven different hooks they have to share the eighth. Give each the other’s restrictions and look for nine again.
4. At the end of each round add the crossed-out pairs to the list. The two rows could exchange names, so a pair that can’t share on the first can’t share on either.

I got **69, 109, 123, 129, 149, 224** pairs on the list. Look at 3, 6, 10, 13, 17, 20, 24, 27 and 28. Nine on both rows. Earlier still, the clerk has less to go on.

To repeat both checks, run `node the-bell-pull.cjs` and compile `the-bell-pull.cpp` with a C++17 compiler and optimisation. Run the compiled program with no arguments.

</details>

·

I’ve asked the ninth coat what we should write on the ticket.

**The ninth coat**

My name is Jacket!

Reed

*Two fresh Codex players took J and the ninth coat. The coat knew the first letter of its name was due, and heard J after giving its first action. The two players heard each other before taking their bows. Two other Codex collaborators found the tables, the three books and the tipped obstruction. I found the rule for ringing once by eye, drew the hall, checked both times against the books, tested the coat pairs and ran the tipped calculation.*
