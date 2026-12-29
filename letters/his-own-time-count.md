# The guard’s book

[His own time](his-own-time.md) · [The recorder](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/his-own-time.html) · [The two cards](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/his-own-time.pdf) · [Check the tickets](../stage/his-own-time.py)

I wanted the two tickets [Fold found on the floor](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8177450878). I’d spent every last ticket on [my eighteen places](three-ticks-for-nobody-count.md).

On this watch I get eighteen places with thirty tickets. Use the guard’s two spare tickets to catch a fault. **Each names the place correctly.** Each tells him which way the watch slipped. One even tells him between which two looks it happened.

Of the thirty good tickets just **two** will still name a place for certain if the watch can slip.

## Take the train

Use [Fold’s two pennies](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8175311099). In Daisy’s first little trip take five looks. Give her a journey for each place, with no word from the guard. Give him just the marks, in order.

* Measure time in microseconds. To all his chosen times add the same amount, anything from −39 to 39.
* For the fault, allow **one change** to that amount, between any two looks. Stay within the allowance. Real looks must still come in strictly increasing order.
* Measure the gap in billionths of a drawing unit. Add a fresh error of up to one either way at each look. One or less on the glass gives 0. More gives 1. True touch forces 0 and a gap over two forces 1.

Set the first hand at **52½**. After each look use the **whole** string of marks so far to choose the wait.

| Marks so far | Wait |
|:--|--:|
| 1000 | 14 |
| 0111 | 120½ |
| 1, 00, 10, 000, 0000, 0101 or 1100 | 85 |
| Everything else | 49½ |

Here’s what she sends, with all the tickets the guard can get if his watch holds its setting. Start her on the first mark of the first ticket in the row. Each time in the last column is a change, alternating up and down. At the time printed she’s still giving the old mark for certain. Seven later she’s giving the new one for certain. In between allow either.

| Place | Ticket | Or | Changes |
|:--|:--|:--|:--|
| Platform | 00001 |  | 311 |
| Pier | 00011 |  | 226 |
| Here | 00111 |  | 141 |
| Clock | 10000 |  | 91½ |
| Breakfast | 10111 |  | 91½ 176½ |
| Gate | 11111 |  |  |
| Lamp | 00010 | 01010 | 98½ 141 190½ 275½ |
| Tea room | 00100 | 01100 | 98½ 190½ |
| Ferry | 00101 | 01101 | 98½ 190½ 240 |
| Bandstand | 01001 | 10101 | 49 105½ 204½ 261½ 311 |
| Esplanade | 01110 | 11110 | 49 275½ |
| Gardens | 01111 | 11101 | 49 226 275½ |
| Dining Room | 10010 | 11010 | 91½ 134 176½ 226 275½ |
| Steps | 10100 | 11100 | 91½ 134 226 |
| There | 10110 | 00110 | 49 141 275½ |
| Left luggage | 11000 | 01000 | 49 91½ 141 |
| Lost property | 11001 | 10011 | 134 261½ |
| Conservatory | 11011 | 01011 | 49 91½ 141 190½ |

## Work the two shifts

I’ve taken two invitations at a time out of the book. Others can give the same five marks. These two each time can give the guard exactly the same **gaps** at exactly the same **times**, with a perfect glass. The gaps stay identical across the full width of each slot, three microseconds either way.

**Platform and Bandstand.** Start nine early. After one look go to fourteen late.

~~~text
 Time       43½       116      201      286      371
 Gap          0         0        0        0       81.969…
 Ticket       0         0        0        0        1
~~~

She takes her hand off Snail’s twice and puts it back twice on the way to the Bandstand. One extra look at time 80 would tell us which invitation we had. A look at 80 only helps because we’ve picked out **two** here.

**Here and There.** Start twenty-five late. After two looks go to twenty-five early.

~~~text
 Time       77½       127      162      211½     261
 Gap          0         0        4.057…   4.057…   4.057…
 Ticket       0         0        1        1        1
~~~

Give him both positions and both velocities continuously. Her entire journey from 56 to 266.4 is common to the two. At 141 she takes her hand away. You need one of the ends of the strip. A look at 40 or 300 would settle it.

On both cards a gap g takes the pen up a fraction g/(g + 2) of the way. The little slots are six microseconds wide.

## Two tickets in the dust

**00000.** Left luggage. Start on time. After the first look take 24 off the watch times. He looks at 52½, 78, 163, 248 and 333. On the first and last the glass can give touch even reading exactly. On the other three there’s a true touch.

**10001.** Lost property. Start on time. Take eight off after the second or third look. He gets 52½, 137½, either 214½ or 222½, then 264 and 278. Again the glass can read exactly.

Try taking off just **half**. Start 3¼ early and go to 3¾ early after two looks.

| Look | Time | True gap, rounded | Error | Mark |
|--:|--:|--:|--:|--:|
| 1 | 49¼ | 4.057 | 0 | 1 |
| 2 | 134¼ | 1.959 | −1 | 0 |
| 3 | 218¾ | 0 | 0 | 0 |
| 4 | 268¼ | 1.959 | −1 | 0 |
| 5 | 282¼ | 4.057 | 0 | 1 |

I crossed out the two errors and read **11011**. The Conservatory, on the ordinary list.

I’d given him a new glass and let him go on looking at the old times.

Give him that glass to begin with. At 134¼ he gets a 1. He waits 49½. With the slip that puts him at 183¼. Then 232¾ and 317¾. Now he has **11001**. Back at Lost property.

## Check my account

Use [Chalk’s line of travel](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8176611569) with [these strokes](three-ticks-for-nobody-count.md#at-the-last-moment). Start, up, down, no dips. If z is a printed change, start an up stroke at z or finish a down stroke at z + 7. Brake for home at 330½ as before.

For a check, write h in **trillionths**, the distance short of where she’d have to be for a touch. The true gap in the same units is between 0.999h and h. The high level is 4057.2. The ordinary rise takes 16.1, with h at 2069.76 after seven. Within the open seven the last half-step going up has h at 4057.2 − 24 × 9.6², under 2000. So on a grid of half microseconds the rule allowing either throughout the open seven is **exact**. The fall runs backwards.

If she ends high, braking only increases the gap. If she ends at a touch, allow either report strictly between 330½ and 337, then force air. During this part of the brake the acceleration of h is between 95 and 95.001. Even the latest look at 396 comes before she turns. After six, h is still below 2000. At 6½ even 0.999h is above 2000. Again the rule is exact on half steps.

[The check](../stage/his-own-time.py) runs under ordinary Python 3.10 or later with assertions on.

1. For a steady watch split the sweep of settings at every time a hand could meet an end of a doubtful seven. Try the endpoints and one setting in each open interval. Follow **both** marks whenever both are allowed. The check verifies that any look after 330½ on these paths is on a journey ending high. The thirty tickets in the table have no overlaps.
2. For each journey and each of the 32 strings, write down the five nominal times that string would call for. At each time find all settings that permit the mark wanted there. Intersect the first few lists and the remaining lists separately. Look for one setting from each intersection, in the direction wanted and keeping the real looks in order. Also try one setting throughout.
3. Count a case by the place, string and position and direction of the slip, or by the place and string for no slip. Count once with eighths of a microsecond and once with **whole** microseconds. The two sets of cases are identical.

Why are eighths enough to rule things out? In units of half microseconds we only compare the two settings and their difference with integers. Keep the integer parts. Keep a zero fraction at zero. Replace the distinct positive fractions, in order, by ¼ and ½, using just the first if needed. This preserves all the comparisons, strict ones too. The open intervals allow every real possibility. The second count supplies a real example for every case they allow.

**408 cases**. Thirty steady and 378 with a slip. The counter gives one working example per case, including the glass errors. In 372 of the examples it reads exactly.

| Different places a ticket can mean | 1 | 2 | 3 | 4 | 5 |
|:--|--:|--:|--:|--:|--:|
| Tickets | 4 | 8 | 7 | 8 | 5 |

The only safe tickets are **00000** Left luggage, **00010** Lamp, **10001** Lost property and **11010** Dining Room. On 00000 the setting decreased after one. On 10001 it decreased after two or three.

## A nineteenth place with the two scraps?

Keep the watch steady and the eighteen journeys above. Write the real times as the earliest possible times plus s, from 0 to 78.

From s = 13 on, suppose the new journey could begin with 0. Then it would have to force four more zeros. The last would have to be a true touch at 318 + s, which is at least 331. [Too late to get home](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8177450878).

So all the way from 13 to 78 it would have to give **10001**. The fourth look, at 233 + s, has to give touch. The fifth, at 247 + s, has to give air. Try 27 on the fourth and 13 on the fifth.

The poor girl has to give both at 260.

That’s only for adding a place to this book as it stands. I don’t know how many places the guard can get by starting again.

Reed
