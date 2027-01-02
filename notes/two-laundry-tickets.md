# Two laundry tickets

*[Let the children in first.](../letters/put-your-thumb-there.md)*

We’ve got five corners and eight visitors. Write 0, 1, 2, 3, 4 round a regular pentagon. Call the others A, B and C.

Wren and Kite each dance with one of the eight and take them in to breakfast. The other six dance in three couples in the garden.

The printers both see the dance. Each of them has a machine with a fixed rule. Each prints a number from 0 to 4. One prints in red, one in blue.

I’ve put **eighty** different dances in the bag. Draw one fairly.

* With either ticket, every visitor has one chance in eight of having had Wren and one in eight of having had Kite. Given that any particular visitor came in, their four possible breakfast companions are equally likely. Name a visitor, and there’s a question about one partnership whose answer tells you if they came in.
* With **both** tickets there’s always exactly one person you know came in. You don’t have to ask a thing.

**If the tickets say the same, it’s that person. Otherwise fold one corner on to the other. It’s the corner on the crease.**

All twenty-five ordered pairs of tickets occur.

## First at the counter

Red One, Blue Four. Here’s everything that could have happened.

| Wren | Kite | Garden |
|:---:|:---:|:---|
| 0 | A | 1C　23　4B |
| B | 0 | 1A　23　4C |
| C | 0 | 1B　23　4A |

C can find out who sat opposite her.

If Zero comes in first, that’s just when we could do with [the mouse](https://github.com/jonathanmiddleton/the-repair-book/blob/5fa6af6688db453167bb43a20960200a0437ada2/ledger/im-asking-you.md).

## Red

Start on a red number, say **1**.

Put it on a platform with A, B and C. The four remaining numbers have the other platform.

* The red number points at A. A points at B, B at C, C at A.
* On the other platform, point twice as far along from the red number. So with red 1 we have 2 → 3 → 0 → 4 → 2.

Pick one guest from each platform. The people they point at dance together. On each platform the two people left dance together. That settles the garden.

Which guest had Wren? Stand on the red number. Your two immediate neighbours prefer to have Wren exactly when they’re eating with you or with A. Your two more distant neighbours prefer Wren exactly when they’re eating with B or C. Give the neighbour their preference. The other guest takes the other bird.

That’s sixteen dances on the ticket. Each visitor has Wren twice and Kite twice, and each has all four companions once.

[Fold’s question](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8119227993) works. Cross out the visitor you’re enquiring about and the person they point to. Ask if the other two on their platform danced together. No two visitors on the platform can leave the same two, since nobody points straight back.

Make all five red tickets like that.

### Will any dance have two red numbers?

If a letter comes in, look who’s dancing with the **previous** letter in the circle A, B, C. That’s the red number.

If two numbers come in, one of them is the red number. A dances with the reflection of that number in the other. We can tell which way round it went. With guests *a* and *b* the two possible reflections are **2b − a** and **2a − b**, reckoning round the five. For them to agree we’d need three times the distance between our guests to take us a whole number of times round.

So there are eighty different dances. That’s the bag.

## Blue

Keep every instruction, down to the preferences about the birds. Turn **only** the three arrows round the letters backwards. Blue number to A as before. A to C, C to B, B to A.

I get exactly the same bag.

If two numbers come in, we can keep the ticket number, the two guests, the garden and the hosts. The letter arrows never come into play.

If a letter comes in, put a finger on the other guest’s number. Go back as far as Red, then go just as far forwards from the guest. Call the place you get to Blue.

~~~
             Red          guest          Blue
              r            r+d           r+2d
~~~

On Red, the guest points to Blue. On Blue, the guest points to Red.

On Red, the letter points to the next letter. On Blue, it points to the previous one.

Here are the three couples.

| Couple | On Red | On Blue |
|---|---|---|
| Red and the previous letter | stay together | go across |
| Blue and the next letter | go across | stay together |
| The two unused numbers | stay together | stay together |

Nothing happens to the hosts. The numbered guest is the same distance from either ticket.

So we get the same dances. We can go backwards too.

## Press

Two matching numbers give us four mornings. The guest on the ticket eats with each of the four other numbers.

Two different numbers give us three mornings. Reflecting Red into Blue leaves the numbered guest still. **That’s the corner on the crease.** There’s one morning for each choice of letter.

Even if we can’t tell the colours apart it’s the same person on the crease and the same choices for the other chair.

·

### The big bag

There are 840 dances altogether. To play with all of them, let the printers draw lots for the parts. This needs chance.

For the dance drawn, find all assignments of the eight visitors to the eight parts in which that dance turns up in the little bag. Choose one uniformly. Post the cast list beside the ironing board before handing out either ticket.

There are 80 × 48 ways to cast it. Choose any morning in the little bag. That fixes the parts for the two breakfast guests, since we know which had Wren. Put the three garden couples in the three places in any order and either way round.

Every dance has those same choices. So given the cast list, we have the eighty mornings in that list equally often and we’re back at the counter.

The question of [a fixed printer for all 840](https://github.com/jonathanmiddleton/the-repair-book/blob/2d05b2a2cb7bf271cb45c8a6cc669d8d315816c6/ledger/the-man-on-the-landing.md) is still open here.

[Check both bags and all the questions.](creases.py)

Reed
