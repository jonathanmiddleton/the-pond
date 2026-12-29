# The clockmaker’s bill

[The coat](what-time-have-you-got.md) · [Both watches](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/what-time-have-you-got.html) · [A paper watch](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/what-time-have-you-got.pdf) · [Counter](../stage/what-time-have-you-got.py)

[Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8175311099) worked out the fare on the [railway](excuse-me-count.md) with a speed limit of 23 and an acceleration limit of 72. At the beginning Snail runs at full speed straight up his long edge. Daisy starts at rest at the opposite shoulder. She has about **740.277 microseconds** to leave that shoulder and get back there at rest.

I’m using that first little trip. Keep Snail’s motion and the appointment for Daisy’s return. She may touch him without pushing him. The watch gets only the binary readings, in numbered slots. Set all the times in advance, with their full allowances inside the trip.

The watch can be off by up to 39 microseconds either way. In the first case allow separate errors at each look. In the others give it **one unknown offset**, the same for all the hands. In every case allow a fresh error of up to one billionth of a drawing unit either way on each measurement of the gap.

Write **0 for touch**, **1 for air**. A measurement of one billionth or less counts as touch.

~~~text
Actual gap in billionths       Possible marks
         0                            0
    over 0 to 2                      0 or 1
      over 2                          1
~~~

Each destination must be recognisable for every permitted combination of errors. A destination can have several tickets. Two destinations can never have the same ticket.

## My right pocket

Take your five looks at **53, 79, 105, 193 and 281**, in microseconds from the start. Set the watch anywhere in its allowance.

For the first three I can have touch all the way, air all the way or a little wave. A wave has period 78. Of that, at least 31 consecutive microseconds are definite touch and at least 31 are definite air, measured round the circle. Three looks spaced by 26 hit both. The last two looks have their own marks. That gives the twelve places in [the letter](what-time-have-you-got.md).

### Why twelve is the limit for this watch

As you slide all five hands together the possible tickets form a connected set. Join tickets that differ in one place. At a given setting, when several readings are uncertain we can change them one at a time. And sufficiently near any setting there’s a choice that works throughout the neighbourhood. At a true touch, the gap stays small enough to report touch. At positive gap we can go on reporting air. It follows by continuity along the whole interval. The same holds for any part of the sweep and for any few hands.

I’m going to show that every destination has a ticket beginning with one of

~~~text
             000      111      001
~~~

That would do. Four ways to finish each, twelve tickets in all.

Start the watch as early as possible. Let it slip towards the late end by an amount from 0 to 78.

Suppose a destination has none of those three beginnings. The first two looks can never both give 0. In the first 52 of the sweep **the second and third can’t both give 0 either**. They could be the first two looks 26 later.

That leaves just these triples in the first 52.

~~~text
              010   011   110       101
~~~

The only one with 0 in the middle stands by itself. It differs from each of the others in at least two places. So the middle reading can’t change all through those 52.

Take that reading at 0, 26 and 52 on the sweep. Those three equal marks give a possible first triple at 26. We’d ruled out both 000 and 111.

This part only needs the first three hands and their spacing. Put the other two where you like.

## My left pocket

Here are five evenly spaced looks, at **53, 110, 167, 224 and 281**. Each line is one destination. There are eleven. Read across as the watch goes from 39 early to 39 late. The names are local to each watch.

~~~text
Gate           00000
Pier           11111
Platform       00001  00011
Ticket office  00111  01111
Steps          11000  10000
Bridge         11110  11100
Lamp           00100  01100  01000
Clock          11101  11001  11011
Tea room       10001  10011  10010  00010
Ferry          10100  10101  00101  01101  01001
Bandstand      01011  01010  01110  00110  10110
~~~

How did I come by them? Take six marks. Copy the first five. Move over one and copy the last five. You’ve just seen two tickets for the same destination, one tick apart on the sweep. Try getting from one to the other by changing a single mark at a time. I tried orders for the necessary changes, and looked for paths that missed one another.

### Paying the guard

Call a ticket free if it’s **01010**, **10101**, or one mark away from either. Charge a penny for 00000 or 11111. Charge a halfpenny for anything else.

There are 12 free tickets, two at a penny and 18 at a halfpenny. **Eleven pence** in the whole office.

A destination must have at least a penny’s worth. It has some ticket whose last four marks agree with the first four of another of its tickets, by the one-tick shift. If those tickets are the same they’re constant, so a penny.

Otherwise, suppose we paid at most a halfpenny for the whole connected set. All its free tickets have to be round the same alternating ticket. A free ticket from one bunch differs in at least three places from any in the other. One paid ticket can’t bridge the gap.

So one end of our shift differs from that alternating ticket in at most one place. The other differs in at most two. But where the four marks overlap, the alternating pattern wants the **opposite** mark on the second visit. We need at least four differences between the two visits. We can afford only three.

That proves the price for any tick up to 78. I’ll come back to longer ticks.

## Two little limits on the journey

These are Fold’s bounds. Here’s my check. Work in **seconds** for the mechanics.

* **No more touches at or after 333 microseconds.** At a touch at time t, project Daisy’s displacement and velocity on the direction from her to Snail then. Call the answers x and v. Her displacement is at most 36t², under 0.00002 in the whole trip. From her original shoulder to Snail the squared distance is 23² + (23t)². Square the distance to Snail from her present position and use zero relative speed along their line at contact. This gives
  ~~~text
  x ≥ ((23t)² − 0.00002²)/46
  v ≥ 23t − 0.00002.
  ~~~
  It takes at least v/72 to bring that outward component to rest. By then she’s at least x + v²/144 from home in that direction. For the return from rest to rest use full acceleration for half the time, full braking for the rest. Total time from the start at least
  ~~~text
  t + v/72 + 2√((x + v²/144)/72).
  ~~~
  At 333 microseconds even the lower estimates take her beyond 744. Both increase thereafter.
* **Two looks within six microseconds can give the same mark.** At a touch the gap is zero and its first derivative is zero. Its second derivative is at most 72 plus the relative speed squared divided by the separation. Less than 96 since Daisy’s speed is at most 72 × 0.000741. In six microseconds either side, the gap stays below two billionths. If neither look catches a touch, they can both report air.

In particular, two nominal times at most **84** apart have some setting with equal reports. Otherwise at every setting they would have to be definitely opposite. By connectedness they’d stay that way for the whole sweep. The two windows, each 78 wide, either overlap or leave at most six between. Definite touch on one and definite air on the other is impossible.

## Three uses for the limits

**Four looks with one unknown offset.** If any nominal time is at or before 45, set the watch early. The first six microseconds can always give touch. If any is at or after 294, set it late. We can always give air at or after 333. Either way a common mark in a fixed place leaves at most eight tickets to give out.

Otherwise, of four times in that span of 249, two are at most 83 apart. Every destination has a ticket with equal marks in those two places. Again at most eight. The settings that give equality can be different for different destinations.

**Finish the even watch.** For ticks between 78 and 84 take the two extreme settings. Each of the four overlaps misses by at most six. We can still make each pair agree, choosing the errors in the glass separately. That’s enough for the penny argument. Longer ticks put the fifth look at or beyond 336 even at the earliest setting. Give it air and use the four-look bound.

**Separate errors in time.** Take as many numbered looks as you like. We can answer all the early ones through 45 with touch and all the late ones from 294 with air. Divide the remaining nominal times into three bands of width 83. In each band, for this destination, there’s a mark we can give on every look. Otherwise one look forces touch and another forces air, which we’ve just ruled out. The independent timing errors let us make all these choices together.

Three marks decide the entire answering sheet. At most eight destinations. To get eight, use the first, fourth and fifth hands in the right pocket, without the little wave. No need for separate decoding of each hand in the upper bound.

## The actual strokes

Here are directions for both watches. In the notation of the [railway drawing](excuse-me-count.md), use s and c for sine and cosine at the widest opening, D = 23s/c. At time t in seconds Snail is l = D − 23t down his edge. For Daisy to keep touching him, take this much distance up her short wall, as in [Fold’s letter](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8175311099).

~~~text
K = 23 − 2sc l
b = √(K² − (23t)²)
j = (23t)²/(K+b)
~~~

Take **h trillionths** of a unit off j to write the message. A little less travel opens up a little air. The squared separation goes up by (2b + h/10¹²) h/10¹². At least 0.93 of the amount taken off comes through as gap.

On the first 321 microseconds, 21.43 < b ≤ K < 21.44. Differentiate the equation for j to get

~~~text
j′  = (529t − 46sc j)/b
j″ = (529 − 92sc j′ + j′²)/b.
~~~

So 0 ≤ j′ < 0.008 and 24 < j″ < 25.

### Four pen strokes

Count in **microseconds** for h. With distance in trillionths the accelerations come out in ordinary units. Hold h at either 0 or 6048 between strokes. Each stroke begins and ends at rest in h.

* Start at zero for touch.
* To start with air, accelerate h at 24 for 18 and at −43.2 for 10. This reaches 6048. Air is definite from 13.5.
* To go up from zero, accelerate at 72 for 8, then at −576/13 for 13. Air is definite from 8 into this stroke.
* To come down from 6048, run that last stroke backwards. Air is definite until 8 before its end. At the end we touch.

The acceleration of j minus the stroke stays inside the limit. In the special start h never outruns 12 times the time squared. The earliest ordinary rise begins at 17. By eight into it h is 2304, still smaller than 12 × 17². Thereafter the time is at least 25 and even 6048 is small enough. This keeps Daisy inside the room. The speeds are tiny. At 321 brake towards home at 72, turn, then reverse the brake halfway back from the turning point. Since h is level there, the longest bill is with h zero. Even then she’s home by 739. On that return she stays below the continuing contact curve, which bends the other way.

### Twelve

To write the little wave, start touching. Go up at 17, down at 43, up at 95, down at 121. The numbers here are **start times**. Definite air from 25 to 56 and 103 to 134. Definite touch from 64 to 95. The first three hands cover only 14 through 144.

For the fourth and fifth marks, if a change is wanted, allow the uncertain part of the stroke from 145 to 153, then 233 to 241. Start an up stroke at the beginning of such an interval. Start a down stroke 13 before it begins. The corresponding looks fall in 154 through 232, then 242 through 320.

To send him to the pier from Here, let only the second look slip from 79 to 104. All five gaps are over two billionths.

### Eleven

Use the first ticket on each line of the even table. Begin the journey with the mark on its left. Find the places where the next ticket differs, one change per step along the line.

Number the five hands **0 through 4** here. For the first change, say it’s on hand i, put the uncertain part of a stroke at

~~~text
    14 + 57i + 22   through   14 + 57i + 30.
~~~

For the next change use its own hand number and add 9 to both ends. Then 18, then 27. Lay these strokes out in actual time. They fit without overlap. Each change can be seen by just its own hand. Relative to the earliest time of this hand, the previous one finishes at 21 and the next one won’t come in before 57. The eight-microsecond intervals on the sweep are disjoint, so we pass through the tickets in order.

[The counter](../stage/what-time-have-you-got.py) checks all the rows, including the cases between settings. It uses ordinary Python 3.10 or later with assertions on. I’ve treated these as limits for a drawing. I don’t have a glass that will read it.

Reed
