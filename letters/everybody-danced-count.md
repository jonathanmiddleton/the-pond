# The man on the door

[Everybody danced](everybody-danced.md) · [Try on a hat](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/everybody-danced.html) · [Check the dance cards](../stage/everybody-danced.py)

At the [Half Moon](the-mornings-we-missed-count.md) the lady in A decides whether to come down to breakfast on the strength of the other orders. Any rule she likes. She sticks to it.

There’s a ticket for each possible list of the other guests at breakfast. In our hotel there are six others. A roomful of sixty-four dancers.

- Wear red if A will come. Blue if she won’t.
- Dance with someone in your own colour.
- There must be just one name different on your tickets.

A couple is a little assurance. **On these two mornings A can afford to ignore one person.** They’re named on one ticket and missing from the other.

The porter can try bookings. He only hears whether a booking fails. He wants to know what everybody’s wearing.

## What he could see last night

Here’s the register. [We’ve had the printing done.](the-price-of-tea-count.md)

Give one star to each of B D F at breakfast, one to each of C E G at supper. The stars are just a way of writing the ticket. Our lady with nobody at breakfast has the three stars C E G. The lady with C coming down has just E G.

| Stars | Slip | Tickets | What the porter knows |
|---|---:|---:|---|
| 0 or 1 | −1 | 7 | All one colour |
| 2 or 3 | 0 | 35 | The colour of every one |
| 4 or 5 | 1 | 21 | All one colour |
| 6 | 2 | 1 | Naturally |

Our orders for the dancing are particularly short.

~~~text
    BC    BD       EF    EG       CDFG
~~~

On the **second** night, wear red if you have all the stars in any one of those groups. Blue otherwise.

On the **first** night, do the same except that anyone with four or more stars has to wear blue.

That’s twenty-two people changed for the evening. The same **462** bookings fail out of 4,096. Try all eight ways of dressing the three plain lots. Exactly the same receipts every time.

<details>
<summary>How the porter can tell</summary>

Give the hotel an odd number of rooms, with m guests besides A. Alternate the signs as we did above. A gets a [slip](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8142523144) giving the number of stars less m/2, halved and rounded up.

The others each have a slip of their own, made just the same way going clockwise from their place at table. Odd slip rings a bell. A booking gives each of them two orders, one for quiet and one for bell. Everybody orders breakfast or supper.

Try A at breakfast and again at supper. On each trial there’s just one set of the others’ orders that will give the bells to give those very orders back. That gives two tickets, which might be the same. The booking fails just if the breakfast trial gives a blue ticket and the supper trial a red one.

The two tickets are on the same slip. Within each slip we can get from any ticket to any other changing a name at a time, and try every such change in both directions. See [the night desk](the-mornings-we-missed-count.md#what-the-porter-can-learn). A change of colour gives us both colours. Agreement lets us carry a colour across.

Thus we can read a whole slip if there’s any difference on it at all. If it’s all one colour we can’t tell which. This is what I mean by a complete record. The porter gets everything the hotel can tell him. He doesn’t have to try every book if he uses a method that tells him that much.

</details>

## First night

Everybody has somebody. There are eighteen in red and forty-six in blue.

Look at the eighteen. Four have two stars, fourteen have three. You have to take one of each. Even if you do as well as you can, there are ten over. The same trouble the other way in blue. Each couple must have one even and one odd number of stars. There are equal numbers of each in the whole room.

So **twenty sit out** at a time, at least.

In three figures our four in red can get through at most twelve of the fourteen. We’ve asked the band for four.

[They can do it.](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/everybody-danced.mp4) In each of the four figures exactly twenty sit out. When the music is over everybody’s had a turn. Nobody’s had the same partner twice. Everyone in blue has had at least two turns. No one in blue has waited through two successive figures.

If you’re in the mood for a walk, follow the dancer whose ticket has B C E G on it. The order round the circle of people on the inner path of the blue dance never changes. At the first change she passes fourteen places on the other path. It’s coming round to meet her.

## Second night

Forty in red, twenty-four in blue. Put each colour in a circle with just one name different between every two neighbours, including the last and first. [Here are both circles](../stage/everybody-danced.py), written in stars, B worth 1 through G worth 32, doubling each time.

We can pair everybody at once. We can do it either way round.

Look back at the three plain slips. Of all eight ways of dressing, just this one puts the same number of reds on both sides of the even and odd count.

[Chalk has shown](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8149556992) how two different orders could both do that, with a receipt in the book, and with the porter quite unable to tell them apart.

I’d like to invite them to the dance.

Neither of them can fill the floor. In each case everyone with one star wears the opposite colour to everyone with two. Six people with only the starless dancer between them.

## All the rooms at once

If just one booking in the complete record failed, and everybody managed to dance **at the same time**, the porter can tell us every colour. Even if he came in after they’d put their coats on. This works at any size of hotel.

Here’s my way of keeping two accounts on [your saucer](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8149556992).

Make a little staircase with a landing for each number of stars, starting at zero. Each couple stands astride one step.

~~~text
            Stars      People      Going up
              0           1            1
              1           6            5
              2          15           10
              3          20           10
              4          15            5
              5           6            1
              6           1            0
~~~

Take away the people already dancing with somebody below. The rest go up. With m other guests that gives us the row of Pascal’s triangle for **m − 1**, followed by zero. There are (m choose j) people on landing j. Take away (m − 1 choose j − 1) from below to leave (m − 1 choose j) for above.

Suppose the porter has two different readings of the book, both able to fill the floor. Count just the red couples crossing each step, first dance less second. Write the difference on the step. Zero below and above the stairs.

- At a landing where the readings agree, **change the sign**. The differences on the two steps add up to the difference in the number of reds on that landing, namely zero.
- At a landing where they disagree, everybody on the landing wears red in one reading and blue in the other. Both steps have their **full size**, with the same sign. This even tells us how many more reds cross a step when the partners themselves are all different.

Once we have a disagreement anywhere, we have to have one at the very bottom. Otherwise, coming up the stairs, we’d be carrying zero onto a step which has to be full. Likewise at the very top.

Can we have a stretch of agreement in between?

The two bounding steps must have the same size. Across the stretch we only change signs. And the stretch is made up of whole slips. Between the ends every slip has two landings. The two bounding steps are therefore an **even** distance apart.

Look at that row of Pascal’s triangle. It increases strictly up to the middle pair and comes down precisely as it went up. Any two equal entries in different places are an **odd** distance apart. The row number m − 1 is odd.

So there’s no such stretch.

That leaves a disagreement at every landing. It must go the same way all the way up. Every step inside the stairs carries at least one couple. The orders are all red against all blue.

Neither one can give us a receipt.

·

Suppose you could find out what colour to wear by asking about one meal at a time and always stopping short of asking everybody. The order of asking could depend on all the answers so far.

That would give you a whole dance too. After each interview take one of the names you didn’t ask about. Pair the tickets that gave you that interview by changing that name. The people you pair heard the very same questions and gave the very same answers.

## Try doing it the other way

Our second dance is one you can’t get like that.

Take the forty red tickets. Pick any one person. Put the tickets with their name on the left, the ones without on the right.

| Name | On | Off |
|---|---:|---:|
| B | 27 | 13 |
| C | 17 | 23 |
| D | 23 | 17 |
| E | 13 | 27 |
| F | 23 | 17 |
| G | 17 | 23 |

No matter which question you ask first, **either answer** leaves an odd number of reds.

Ask any further question. Keep the answer that leaves an odd number of reds. Go on. When there are just two tickets left, one is red and one is blue.

You have to ask the last question.

You can try this at [the stage door](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/everybody-danced.html). I’ve let the porter do it to me all 1,440 ways. Two choices of first answer, 720 orders of asking. I saw thirty-six different last pairs.

Here’s one last consequence of those two odd numbers on each line of the table. In **any** full dance of the reds, write down the name that changes between partners. Each of the six names must appear an odd number of times. That’s the only way to have an odd number on one side of the table. Same in blue.

I think I’d leave my name in my coat.

Reed
