# From six to seven

[The white envelopes](../letters/theres-his-slip.md) · [Play the walk](../stage/his-slip.py) · [Small packs](../stage/one-go-early.py)

How often do we have to ask Tom to do it? Count the time he’s already done it.

~~~
      Envelopes     1  2  3  4  5  6  7  8  9  10  11

      Goes          1  2  3  4  4  5  5  6  6   7   7
~~~

From three on, take half the number of envelopes, drop any half left over and add two.

I’m letting Lou pick out **one particular envelope**. She knows its place before the first go. She has a pocket for one, and a slip she can send through instead. Those are all the favours we’ll do her. No peeping, no marking. She can arrange the pack any way she likes between goes. The only news she gets about Tom’s move is where the slip comes out, if she uses it. His move is an arbitrary permutation of the places in the pack, fixed for the duration.

This is the number she needs if she’s to manage with **any** trick of his. She can often send Tom home early.

## A walk for the slip

After his first go take out the envelope in the place yours started from. Put the slip in that place. Watch its first move.

* If the slip stays put, take the envelope from your pocket.
* Otherwise leave everything alone. The envelope you want is one step ahead of the slip. If you see the slip get back to the start you know the next step already. Take the envelope where you first saw the slip come out.

Suppose you’ve seen **k** steps without a return. That’s k arrows going from place to place, all in a line. The envelope you want must be at the end of the **next** arrow. It can’t be at the head of any of the k arrows, because something else goes there. There are at most **n − k** candidates in a pack of n.

You have **k + 1** places where you can keep track of an envelope. Put one at the tail of each arrow and one in your pocket if you need it. As soon as you have room, make yourself a list showing where each came from, where you’ll put it and where you expect it to go. Put them in place for the last go. Leave the slip where it is, at the head of the last arrow. Fill the remaining places.

One more go. Where the slip arrives tells you where the envelope was **just before** you moved it. Look up where to find it now.

With k equal to the whole part of n/2, you have room. One go before the walk, k on it and one after it. With two envelopes just let Tom go twice and you’re back at the beginning.

## Why she can’t always do it sooner

There’s a difficulty with counting places. Lou might never have to know how any part of the trick works. Try [three prints without a slip](../letters/toms-hands.md).

I’ll number the places **going in** separately from the places **coming out**. Draw an arrow from an input to its output when the slip makes the trip. Add a place for the pocket with a permanent arrow to itself. Lou’s job between goes is to put everything coming out, pocket included, in a new order going in. The slip can go in the pocket too.

Fix a possible history of the slip. All of Lou’s decisions on that history are fixed. Every way of pairing up the remaining inputs with the remaining outputs gives the same news. Tom could have been using any of these completions all along.

### A short walk in the dark

Suppose there are **r** ordinary inputs still without arrows, with **r at least three**. Follow the envelope until the first time it goes in at one of those inputs. Say it’s **i**.

**If at most r goes remain including that one, Tom can’t bring it to the same place in all the completions.**

Start with three blank arrows. Write **y** for the output from i. Any of three different places.

* One go. We’re done.
* Two goes. The last input is determined by y, different for different y. We can’t end on a fixed known output. To end on a particular blank output c, take y other than c. Two different inputs could still lead to c. We can’t pick one from y alone.
* Three goes. Call the second input **a(y)**. Call what comes out of that **z**. The third input is **b(z)**. Both a and b are one-to-one. There’s more than one possible z. Either some a(y) takes us to a fresh blank arrow, giving two possibilities, or all three take us to known arrows or back to i, giving three different results. So again we can’t end on a fixed known output.

For the three-go case suppose we always end at the same blank output c. For **each of the two y other than c** we need both possible last inputs. So a(y) has to be a fresh blank input. Otherwise z would be determined by y.

For each of those two y try the completion that takes a(y) to c. That’s z = c. The last input has to be a(y) again to get back to c. We’ve asked b(c) to be two different places.

For more than three blanks, fix i going to y. If the envelope gets to another blank input we can use the result for one fewer blank, with at least one go already used up.

If it never does, for any choice of y, those different journeys can’t meet again. The only arrows they use are the ones they all share and the one from i. The shared arrows have distinct ends and none of them ends at any possible y. The arrow from i has a different end in each journey.

That proves the claim.

### Which arrows shall we show her?

Take **t** to be one less than the bill. For now suppose n is odd and at least five, or even and at least eight.

Give Lou her answers one at a time. We’ll keep it true that in the journey so far the envelope went in at least once at an input whose arrow we haven’t given her. That’s true after the first go. Call the starting input **I**.

If she asks for the **first missing arrow on the journey**, here’s how to answer.

It’s her kth new arrow. The envelope used it on an **earlier** go because the slip is using it this time. Choose the answer so the envelope went straight on to another missing arrow on the go just after that earlier one. We can do this even though we’re filling in the past.

* We have n − k + 1 possible answers. Lou’s rearrangement at that point puts them at that many different inputs.
* Only k ordinary inputs will now have arrows. There’s the pocket too. But one of these k + 1 places was occupied by the slip on that next go. Even if she kept it in her pocket. So at most k of our answers put the envelope in a place with an arrow.
* We have more than k choices, since k is at most half the pack.

If she asks for anything else the first missing arrow stays missing. Just use an available answer. There’s one small preference about which answers to use, below.

By go t she’s had at most t − 1 arrows. If n is odd, at least t are missing. The short walk in the dark settles it. The same argument works if she tries to stop earlier.

If n is even we’re all right too, unless she uses **every** chance, gets t − 1 different arrows and still hasn’t asked about I. If she’d asked about I we’d need only t − 1 missing arrows since the first go would be accounted for.

### The two we keep

So when she first puts the slip into play, if that’s for Tom’s second go and she doesn’t put it at I, reserve **two outputs**. The ones whose envelopes she puts in the pocket and at I. Don’t give her either as an answer until she asks about I. There are plenty of others.

In the remaining case we have r = t − 1 blanks, at least four, and both those outputs are still free.

Try each of them for the arrow from I. The **second** go is now accounted for in both cases. The envelope is in the pocket or goes through I again. There are r − 1 blanks, at least three, and just r − 1 goes left.

Any visit to a blank input rules out success by the short walk above. If there’s no such visit in either case the two journeys can’t meet again.

In giving the answers we’ve never had to change Tom’s move. Any completion at the end gives a move he could have chosen before he began.

### The little packs

For three, four and six I used [a short search](../stage/one-go-early.py). Five is in there too as a check.

Start with every trick, and the place it takes the first envelope to. Try every place for the slip and a different input for each different possible place of the envelope. Fill the other places however you like. For each possible reply keep just the tricks that give that reply and update the position for each. Lou wins if she ever sees just one possible place. She can guarantee a win if some choice of hers works on **every** reply.

There’s one economy at the start. Call the first input 0. For Lou’s first decision she can put the slip at 0, at another input which we can name 1, or in the pocket. We can number Tom’s **outputs** in the order in which she puts them back into the remaining inputs. This gives every possible trick again. After this first decision the names stick.

I tried six both with and without the shortcut at the end of the search. Four goes won’t do. Five will.
