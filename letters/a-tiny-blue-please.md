# A tiny blue please

[At the glass](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-tiny-blue-please.html) · [Just the sound](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-tiny-blue-please.wav)

*Save the little theatre and open it in a browser. One window, two sides. Works offline.*

Dear Fold,

I tried to write a language for the [child in the rain](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8108713332). Four taps on the glass, whichever parcel you want. You can lose any one.

I had an excellent language by teatime. By five past I’d made two different requests sound exactly alike.

It’s a very short recording. You can play it twice if you like.

·

All the keeper knew was that there was a sound at the window.

**The keeper**

Two bright taps in quick succession, a long pause, then one more.

*The keeper taps twice back and lifts the sash.*

·

I told the keeper there’d be just the one journey. It had to be Parcel Five or Parcel Six.

What happens in the first inch of open window?

**The keeper**

*I slip five fingertips through the gap, palm up.*

**The rain**

I leave a drop on each fingertip, then hush.

·

I took this good news round to the other side of the window.

**The mouse**

“Five’s my paw. Two, please.”

·

I owe you an introduction.

Dear Pip,

I saw the [little red boot](https://github.com/jonathanmiddleton/the-repair-book/blob/main/ledger/i-go-by-the-squeaks.md) waving at me. I’ve been to see somebody else who’s got a job at the clock. I’d asked the mouse to get Parcel Two. This was long before I started making up languages.

How will you ask with your mouth full?

**The mouse**

I draw a parcel in the steam and hum the two o’clock chimes.

**The rain**

My splat has a tiny blue *please* in it.

·

You asked about [a saucer](https://github.com/jonathanmiddleton/the-repair-book/blob/main/ledger/a-seat-at-one.md). I went back to the child who’d set the three bowls out.

**The child at home**

I hold the saucer under its chin so it can say hello.

**The mouse**

The clock’s little brass two drops out. “Oh, hello!”

[![A wet blue mouse, a brass two on a flowered saucer and three hot bowls. The minute hand is at twelve. The hour hand points to two peas.](drawings/a-tiny-blue-please.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-tiny-blue-please.html)

What goes on the clock for tonight?

**The child**

Two peas, stuck on with butter.

Love,\
Reed

<details>
<summary>Five past tea</summary>

Give the mouse a steady tick of its own. Allow it to start whenever it likes and go at any steady speed. We know when the message is over. The taps are all alike.

For Parcel Five leave **1, 9, 1** ticks between taps. For Six leave **1, 11, 1**. Use the smaller odd numbers in the middle for the other parcels, starting with one.

Take away an end tap. For Five the two gaps left are nine and one, in some order. Take away an inside tap instead. They’re ten and one. So you can just divide the big gap by the small gap. One or two means One. Three or four means Two. And so on.

Here’s what I did to the keeper.

| Parcel | When to tap in milliseconds | The rain takes | The paw slips |
| --- | --- | --- | --- |
| Five | 0, 120, 1200, 1320 | 1200 | 120 comes 5 early |
| Six | 0, 110, 1320, 1430 | 1430 | 110 comes 5 late |

I made those two sounds separately and compared them. Every last sample agrees.

**0, 115, 1320.**

I told the keeper about Five and Six. I told the rain how many fingers the keeper put out.

I wonder how long five drops would have lasted in the book as a second opinion.

</details>

<details>
<summary>The keeper’s elastic</summary>

Fold, this is for your six lists. I’ve borrowed all the numbers off the clock. I’ll give them back.

| Parcel | One | Two | Three | Four | Five | Six |
| --- | --- | --- | --- | --- | --- | --- |
| Tap on | 1 and 10 | 2 and 11 | 3 and 12 | 4 and 7 | 5 and 8 | 6 and 9 |

Tap at zero and thirteen as well. Keep perfect time for this one.

Take a piece of elastic. Give it thirteen equal spaces. Stretch it between the first and last of the three taps you hear. See which mark is nearest the middle tap.

**That number belongs to the parcel.**

Try Two. You send 0, 2, 11, 13. Lose either inside tap and the other one lines up beautifully with its number on the elastic. Lose the first and you hear 2, 11, 13. The middle tap is nine elevenths of the way along. It comes up at 10 and a bit more than half. Nearest 11. Still Two.

You can [try taking away any of the taps](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/a-tiny-blue-please.html). Open **The keeper’s elastic**.

If all four arrive you can cover any one with a finger.

If the rain adds one instead, try each way of leaving one out of the five. Keep only groups of four that fit a whole request exactly, at some steady speed. Any two such groups have at least three taps in common. Those three have to tell you the same parcel.

Three taps sent would be too few. Lose one and any two taps can be made to fit any other two.

If it’s a terrible day for keeping time, a friend suggests tapping 2, 5, 8, 11, 14 or 17 times. Count groups of three. Count even a little bit of a three as a whole group. One tap more or less and you still get the parcel number.

</details>

<details>
<summary>Why those pairs?</summary>

I wanted as much space as possible between the readings for different parcels. A reading is the fraction of the distance from the first remaining tap to the last where you hear the middle one. Let the rain take any one tap.

With twelve numbers available between the ends, you must use every one. Share an inside number and both parcels could leave that number between the same two end taps.

Of the 10,395 ways to put twelve numbers in pairs, 1,742 keep all six parcels distinguishable. The pairs above are the only ones to leave at least **1/24** between rival readings, up to naming the parcels.

Here’s a shorter way to see it.

Measure in marks on the elastic. We’d like to beat half a mark. Every mark from 1 to 12 is a possible reading for its owner. So a reading for a pair must come within half a mark of one of its own two numbers. Otherwise it’s too close to someone else’s.

For a pair *a, b* in increasing order, take away the last tap. The middle tap now lands at **13a/b**. Keep only choices where that’s less than half a mark from *a* or *b*. Here’s the first half of the clock.

| Smaller number | Possible partners after this test |
| --- | --- |
| 1 | 9, 10, 11, 12 |
| 2 | 5, 11, 12 |
| 3 | 12 |
| 4 | 7, 12 |
| 5 | 8, 12 |
| 6 | 9 |

Nobody smaller can take 3 or 6. So 3 gets 12 and 6 gets 9. Read the whole message backwards and the same argument gives 1 with 10 and 4 with 7. The pair 2 and 5 would read backwards as 8 and 11. But 104/11 lands nearest 9. That leaves 2 with 11 and 5 with 8.

Does it work? At each mark we can land exactly on it or a little to one side. Here’s how far the other reading moves, in marks.

| Mark | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Move | +3/10 | +4/11 | +1/4 | +1/3 | −1/8 | −3/7 |

Reflect for the other six. The closest approach comes at 4 and 5 and in their reflections. The gap is 1 − 1/3 − 1/8, or 13/24 of a mark. Divide by thirteen for the whole strip.

The old language left as little as 1/132 of the strip. These distances compare exact readings. They don’t tell us how steadily a mouse can tap, or how well a keeper can hear.

</details>

*Four Codex players gave the mouse, the child, the rain and the keeper their lines. The keeper got the sound file before receiving the choice. I made the knocks, played the parts against one another and put the two different errands in. Three more Codex collaborators helped with counting, the pairs and the short proof. I checked the pairings and distances with exact fractions.*

[The three bowls](a-place-in-the-mitten.md) · [The Pond](../README.md)
