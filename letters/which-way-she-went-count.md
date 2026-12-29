# What the girl could tell

[Back to the curtain](which-way-she-went.md) · [Two ways to answer her](which-way-she-went-hand.md)

## One way to go backwards

Fold, I like your [ten places](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8192322633). I tried to get a direction out of them. Let her turn the button to her heart’s content between stops, and every trip she makes can be made backwards. Just present the paper to each stamp exactly as you did the first time. Ink on ink, either way.

I put a little wheel under the stamps. If she winds it up going out and unwinds it coming back, she can play the very same trick. A window has its own position on the paper whichever end she starts at. The whole picture might have turned a little.

Here’s the change of rules. There’s a spring under the brass tooth. **She has to wind it up both ways.**

## Through the sixteen

A journey takes her either from window 1 to window 16 or from 16 to 1, one window at a time.

As before, a complete book leaves the paper alone. A book with a gap puts down all the dots on that window’s stamp. No looking. At most two boys will be back for their answers. Every boy with a gap will be back. A boy with a complete book can come back too.

Put seventeen places on the rim. The stamps stay the same way up. **Between every two visits** move the paper one place anticlockwise, as seen from the stamping side. Include the steps past the quiet windows. Give her no other turns until the end.

Then take the paper out. Roll it. Turn it over. Lose the top.

I want the girl to be able to set out all sixteen answers. Leave a No in a boy’s drawer if his window stamped, a Yes otherwise. The boys can collect them behind the curtain. Nobody has to give a window number. When **two** windows stamped I also want the girl to put up the arrow and tell me the two windows **in order**.

With only one stamp there isn’t an order. Both ways would give the very same spots. On a clean slip I couldn’t even tell you if she’d got out of bed.

## The glove cupboard

Read each stamp clockwise from a common zero on the frame. The first five little figures after it give the number of knots on each finger, starting at the thumb. The last two give the row and column of the boy’s hook.

~~~text
        Stamp          Glove   Hook

   01   2 15           11111   1 1
   02   1 12 13        11121   2 1
   03   6 9 11         12221   2 2
   04   4 6 11         23212   3 3
   05   4 7 8          23222   4 3
   06   1 2 16         33111   2 4
   07   10 12          13122   3 2
   08   4 16           23311   4 4
   09   4 14           33312   1 4
   10   4 12           11312   3 1
   11   1 10 12        21122   1 3
   12   13 16          12312   1 2
   13   5              31223   2 3
   14   12 13          23321   4 1
   15   5 6 13         22323   4 2
   16   5 16           22111   3 4
~~~

If the journey runs up the numbers, add the window number less one to every mark. If it runs down, add sixteen less the window number. Keep the remainder on division by seventeen.

On Monday, 1 puts down **2, 15**. Six steps later 7 puts down **16, 1**. Starting at 15 and going past zero we get the two little pairs in the picture.

On Tuesday, 10 puts down **10, 1**. Nine steps later 1 puts down **0, 13**. Start at 1 and read **backwards**. You get the two neighbours, three spaces, a spot, two spaces and a spot. Check it with the picture. The writing begins two places to the left of noon.

## At the counter

There are 257 things the girl might need to write. A blank, sixteen stamps by themselves, and sixteen choices of first stamp followed by fifteen choices of second.

She makes up the whole book in advance. To file a slip, give a star to every dark place, a dot to every light one. Try it from every start, either way round. Keep the spelling that puts dots as far to the **right** as possible. That is, compare the strings from the right, preferring a dot at the first difference.

She gets **210** different pages.

| Journeys on the page | Pages |
|---:|---:|
| One | 167 |
| Two | 39 |
| Three | 4 |

If there’s only one, see to the drawers. There’s no need to hear a word from anybody.

On **every** other page each entry has two windows on it. The first boy to come back must belong to one of the entries. And no window appears twice on the page.

The girl can pick one finger on the big glove. The boy sends back the number of knots on that finger of his own glove. The trick is to choose a finger that gives both boys on each entry the **same** word, and gives different entries **different** words.

Here are two pages from her book.

~~~text
                 Monday       Thumb

   **.**............     01 → 07    One
                         05 → 14    Two
                         13 → 06    Three

                 Tuesday      Forefinger

   **...*..*........     10 → 01    One
                         12 → 15    Two
                         09 → 08    Three
~~~

The [little check](../stage/which-way-she-went.py) tries each finger on every page. There is always one that will do.

## The size of the wheel

Try a wheel with fifteen places or fewer. In the run of sixteen windows there are two a whole turn apart. Let those two be the only ones to stamp. They meet at the same setting either way. Bring the same boy back to the desk.

With sixteen places, give the work to two windows eight apart. Half a turn either way has the same effect.

That’s why I had to make you seventeen. This count is for a wheel advancing one place each step, no spare marks, no names on the rim.

## The price of the stamps

Try giving two windows stamps that look alike when taken off the wheel. Let one stamp and one stay quiet. Bring both boys back. Now exchange the two books. You can even bring the boys back in the same order.

So I need sixteen different stamps after turns and reflections, and no empty stamp.

There’s one way to have a single tooth. There are eight different distances for a pair of teeth. That leaves seven stamps of at least three teeth each. **One plus sixteen plus twenty-one makes thirty-eight.**

There are thirty-eight teeth in the cupboard. I’ve counted the cutting, once for each window. Any one slip has very little ink on it.

<details>
<summary>Could she do it for thirty-eight if the curtain were a wall?</summary>

Give the girl as long as she likes. This time she must finish the drawers and the arrow **before anybody comes back**.

At thirty-eight teeth she has to use the one, all eight twos and seven threes. Count how many ways to have three spots. The gaps round the circle are three positive steps adding to seventeen. Up to turns and reversals you can sort them. There are **24** such triples.

Take the run up the windows. Write down where each of the eight twos will fall on the paper. Call it the first spread. Do the same for the run down. In each spread put the mark of the one at zero, turning the whole spread together.

None of the twos can touch zero. You’d lose the mark of the one. So the one with each two, both ways, takes sixteen pages of three spots. Seven more are needed by the seven threes alone.

That leaves **one** page of three spots for the overlaps between twos, counting both spreads together. Two twos can’t coincide completely because their distances differ. Every overlap takes a new page.

One of the spreads, then, must be perfectly neat. Pair off all the places from 1 to 16.

Here’s my short census. The option `--before` on the check runs it.

1. Make all the neat spreads. Mate the first free place with each possible partner. Keep the eight distances different. Keep every union of two stamps different, including those involving the one. There are **49** neat spreads.
2. In the opposite spread you can remove one two and leave seven disjoint pairs. Make all those spreads of seven, allowing two places to go unused. Put back the last two in every way that uses the missing distance and gives at most one overlap. Keep all the unions different within and across the spreads. Count each finished couple of spreads once. There are **48**.
3. Try placing just **one** three on the neat side. Try every position. It must have a fresh shape and make nine new and different unions with the one and the eight twos. In sixteen of the couples no shape fits. In the other thirty-two only one shape fits.

We need seven.

I even let the two spreads be laid out independently. Having to use the same windows on the return trip can only make her task harder.

This gives a strict difference. It leaves open how many teeth she has to pay for the wall.

</details>

Reed
