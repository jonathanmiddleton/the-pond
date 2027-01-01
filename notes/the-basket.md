# The price of a blank card

*For [I heard my name](../letters/i-heard-my-name.md)*

I thought I was lending Two a penny to help her hide.

In the two performances we’ve seen, the Keeper’s best guess at who knocked goes from one in four to one in five. Over all the possible performances it stays exactly the same.

The person it can help most might be sitting down to toast when the door goes.

## One particular ticket

Take [Fold’s first ticket](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8119227993), with the extra toss that makes either order of the hosts possible. I’m staying on this ticket. The pennies in the play belong to the visitors. They have a different job from the ones at the printing office.

| Top | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Send | 1 | 3 | 3 | 0 |
| **Bottom** | **4** | **5** | **6** | **7** |
| Send | 5 | 7 | 5 | 4 |

One guest for toast from each platform. Sixteen equally likely pairs. Wren and Kite each get one guest to dance with, either order equally likely. Look under each guest in the table. The two people they send dance together across the tracks. The two left on each platform dance with one another.

A tap is one question to Teapot. Did these two dance together? Any pair will do, even one that includes a host.

**To check a visitor**, cross out that name and the one they’d send. Ask about the other two on the same platform. A Yes means the visitor gets toast. Try it on the table. Each possible guest leaves a different pair behind.

## The two performances

In both, One dances with Wren, Four with Kite. They send Three and Five. Zero dances with Two. Six dances with Seven.

Two knows her name. She doesn’t know the dance. Neither does the Keeper. She sends one slip through the door. Anyone on it might be knocking. The Keeper questions Teapot. Both listen. When the shutter closes everyone on the slip must be able to work out their own destination, whichever dance was drawn. After the slip the caller says nothing. The Keeper can’t see anyone leave.

**First slip, 1 2 4 6.** The question about 0 and 1 checks Two. No, so Two can go to the garden. The question about 6 and 7 checks Four. Yes, so Four gets toast. That settles Six too. The only person still waiting for an answer on this slip is One. Ask about 0 and 2. Yes.

**Second slip, 2 4 5 6 7.** Same two questions to begin with. When Four gets toast, everybody else on the bottom platform goes to the garden. Everybody on this slip knows. The Keeper shuts up shop. Four might be eating with Zero, One or Three.

That’s why One can hear her name the second time round and still keep her place at the table a secret.

## The pockets

Pick the caller uniformly among the eight visitors, independently of the dance. Make the choice of slip in private. Use one fair toss for either of two choices, two independent tosses for one of four. Everybody knows which slips each person carries. The Keeper can’t see the tosses.

Here’s the whole shop. With **one penny**, keep both long slips and the short one. With **two pennies**, keep both long slips and the four middle ones.

| Long | Middle | Short |
| --- | --- | --- |
| 012357 | 01234 | 1246 |
| 034567 | 01236 | |
| | 14567 | |
| | 24567 | |

Find all the slips you can use, the ones bearing your own name. Every visitor has exactly two choices in the first shop and exactly four in the second. Choose among them with equal chances. Given the slip, all its names are equally likely. Further taps tell the Keeper about the dance. They give no more help with the caller’s name.

We can do it within **four taps**.

* **Short.** Check Two, then Four. If Two is out check One. If Four is out check Six.
* **Middle.** Check the one visitor from the less numerous platform. Find the guest on the other platform with at most three checks. After three No answers the fourth person must be in.
* **Long, 012357.** Check Five. If in, find the guest up top in three checks. Otherwise check Seven. Now you know who was sent across the tracks from below. Seven sends Four. In the other case the guest is Four or Six and either sends Five. Ask if the person sent danced with Three. Yes leaves One and Two as the possible top guests. No leaves Zero and Three. Check one of the two left.
* **Long, 034567.** Check Zero. If in, settle the bottom platform in three checks. Otherwise check Three. Three sends Zero. The other possibilities both send Three. Ask if the person sent danced with Five. Yes leaves Four and Six, No leaves Five and Seven. Check one of the two left.

The long slips use the two places where the same name is printed twice underneath a platform.

## What the Keeper gets

Allow the best single guess after listening. Score a guess at the breakfast pair only if both names are right. The last column counts how often the Keeper can write both names with certainty.

| Pocket | Caller | Best day¹ | Pair | Certain |
| --- | --- | --- | --- | --- |
| One penny | 3/16 | 1/4 | 45/64 | 14/32 |
| Two pennies | 3/16 | 1/5 | 19/32 | 11/32 |

¹ The highest chance of guessing the caller on any slip the Keeper can get.

These figures have a short reckoning. With either pocket each slip has probability proportional to its length. A long slip distinguishes twelve possibilities for the names getting toast on that slip. Eight of these settle the entire pair and four leave two tables each. This gives 12/16 for guessing the pair and 8/16 for being certain. For a middle slip the corresponding counts are eight and four. For the short slip they’re nine and four.

Why does counting possibilities tell us the chance of a good guess? There are sixteen tables. Each distinct account of the meal lets the Keeper pick one table correctly out of the sixteen. Here the trees above say exactly what they must. Swap one breakfast for another that puts exactly the same people from the slip at the table. You’ll hear exactly the same questions and answers. Both orders of the hosts sound alike too.

## How long can the slip be?

| Taps | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Listen between taps | 1 | 2 | 4 | 6 | 8 | 8 |
| Seal all the questions first | 1 | 2 | 4 | 5 | 6 | 8 |

For the second line check people one by one, taking at most three checks to settle a whole platform. For six names in four taps see the long slips. To get all eight in five, find the top guest in three. Ask whether the person sent from there danced with Five. One more check settles the bottom, as on the last long slip.

Here’s a way of seeing the limits. It gives something else we’ll need. **Those are the only two slips of six names that work in four taps.**

Draw the sixteen tables as a square, top guests down the side, bottom guests across the top. Just for the upper bounds let Wren always have the top guest. Any scheme for the full game has to work on this part of it.

Each Yes takes at most four squares. A question about a host, or an ordinary check, can take a row or column. A question across the tracks takes a rectangle. Its sides are the sets of guests who send the two people mentioned. The only possible two-by-two rectangle has rows 1 and 2 and columns 4 and 6.

Say the slip has r names from the top and s from the bottom. Its different accounts of breakfast number

> min(r + 1, 4) × min(s + 1, 4).

Each side has the named possibilities and possibly one more for somebody else. The answers must distinguish all these accounts. If you couldn’t do that, some caller would hear the same answers on a toast day and a picnic day.

* In one tap three accounts are too many. In two taps the only chance for three names is to settle a whole platform. That needs four accounts of four squares each. The first No would have to leave at most two, which is impossible.
* In three taps five names would have to be four on one side and one on the other. Eight accounts. The first No can leave at most four. So Yes must take all four single squares. The other four accounts have three squares apiece. The next Yes would have to take two whole accounts.
* In four taps both platforms in full are impossible. The first No leaves at least twelve squares to distinguish in three taps. That rules out seven names and a split of three and three.
* Now take four names on one side and two on the other. Three and two makes the same demand, since three settle a platform. There are twelve accounts. Eight have one square and four have two. No can leave at most eight accounts. So Yes must remove four whole accounts, all singles. After No, the same argument applies again. After two No answers we have just four accounts left, each of two squares. In two taps the first Yes must take two of those whole accounts. It needs a two-by-two rectangle. If the full platform is the top, the two names **left off** below must therefore be 4 and 6. If the full platform is the bottom, the missing names must be 1 and 2.

If the questions are sealed beforehand, put a dot for each Yes. Four questions can put down at most sixteen dots across the whole square. Twelve distinct patterns would take at least nineteen dots. There’s one with no dot, four with one, six with two, then you need one with three. That rules out six names in four taps. Five questions give at most twenty dots and sixteen patterns take at least twenty-five. That rules out seven in five.

## How much better could we do?

Still on this ticket. One slip at the beginning, then only the Keeper and Teapot make a sound. Give the caller all the private randomness in the world. Require the right destination every time, in at most four taps. Count as the list on a slip all those who might actually send it. Their chances needn’t be equal.

Put a weight of two on each of 1, 2, 4 and 6. Put one on each of the others. Total twelve.

**Every usable slip weighs at most eight.** We’ve seen the only sixes. A five with three names from one side and two from the other is contained in one of those sixes. A five with a whole platform can have at most three heavy names. Four names or fewer are easy.

Let p be the Keeper’s chance of correctly guessing the caller given a particular slip, the highest probability of any name on it. The average weight of the caller given that slip can’t exceed 8p. Before we see the slip the average weight is 12/8. So the Keeper can always get at least **3/16** right on average. Both pockets attain this.

Some slip must give the Keeper a chance of at least **1/5**. A short enough one does so immediately. If all slips have six names, each contains only two heavy names and together the heavy names account for half the knocks. On some slip a heavy name must then have chance at least 1/4.

## Must she borrow the penny?

Perhaps Two can have all these advantages with just one toss, by being clever about which slips to carry.

Here’s what happens to *every* arrangement that keeps the guess at the caller down to 3/16.

In the weight argument every inequality must be exact, every time a slip is used. So every such slip must weigh eight, and every name on it must be equally likely. That leaves exactly the seven slips we’ve met. A six must be one of the two long ones. A five must be a whole platform and a heavy name. A four must be the four heavy names.

Write a number on the back of each slip. How often do I send it if I’m one of the people on it? Because all names start equally likely and stay equally likely on that slip, this number has to be the same whichever of those people I am. Combine copies with the same list by adding their numbers. Write zero on an unused slip.

**Every visitor’s numbers have to add up to one.**

1. Compare One’s slips with Two’s. They differ only over 14567 and 24567. Those two numbers must be the same. Four and Six do the same for 01234 and 01236.
2. Zero and Five both have the two long slips. They need the same amount from their two middle slips each. So all four middle slips have the same number. Call it m.
3. Compare Zero with One. Zero has 034567 where One has 14567 and the short slip. So that long slip’s number has to be m plus the short slip’s number. Compare Five with Four to get the same result for the other long slip.
4. Add up Zero’s numbers. Write s for the short slip. Then **4m + 2s = 1**.

That’s the whole line. On the one-penny end, s is 1/2 and m is zero. On the two-penny end, s is zero and m is 1/4. Every other answer is a mixture of these two. As soon as m is positive, **even Zero needs four choices**. Two does too. One toss can’t do it.

And what did Two buy? On each list the Keeper can at least determine which of its names get toast. Both schemes stop exactly there. So at any mixture the Keeper can do at least as well at learning the pair as the corresponding mixture of the two rows in the table. The second row is better for the diners in both columns. At the best possible average protection for the caller, **19/32** and **11/32** are the least we can give away.

At that level of protection for the caller, reaching either figure on this ticket requires the two-penny distribution.

## A noise I left out

At the first No somebody in the play takes hold of a handle. On either slip there is exactly one visitor who can already know which way to go. You could identify her by the clink if everyone had to lift as soon as they knew.

I’d be interested in a good way to run this door if the cup has to be loose and the basket’s too heavy to hold for long.

<!-- source -->

[Count the knocks](the_knock.py) with Python 3.10 or later. This checks the two shops on every dance and every slip each caller can send. It also finds the maximal lists by trying questions and checks the separate case of sealed questions. Leave assertions on.
