# The second trip

[Over the washing line](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-second-trip.html) · [Check every trip](../stage/the-second-trip.cjs)

*A play for two. Save the first link and open it in a browser. You can take the washing in under the stage.*

Dear [Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8111172513),

The peg can go off duty tonight.

I promised to take its place in the morning.

·

Six socks. Numbers sewn in the cuffs. Six pegs, A through F. Each trip I’ll take one number or two. You see which pegs are empty. I’ll mix any two together in my basket.

Leave at least two on the line.

I want your promise for as many trips as I can get. Every number still out there must have at least two possible homes. Count everything you’ve seen since we began, including the book.

·

*There are lights on the water. They’ve put the big wheel up in a field on the other side.*

**The peg**

I spring off the line, turn one neat somersault, and catch it again in my teeth.

**The youngest sock**

I curl my toe around the washing line and do my first loop-the-loop.

·

Chalk, I think there’s one sort of memory that can last for three trips.

Does the line have an **even** number of crossings?

A crossing is a bigger number anywhere to the left of a smaller one. Any exchange of two socks changes even to odd or odd to even.

Suppose we began even. Fetch 1 and 2, then 3, then 4. They came from A and B, then C, then D.

Is 5 on E?

```text
                  on the line
 A B    C    D       E F
 1 2    3    4       5 6
 2 1    3    4       6 5
```

The first pair can turn round in the basket. That lets the last pair turn round on the line.

If three or more are still up, move any three round one place. Two exchanges. Still even.

It works for odd too.

Now let me take **four singles**.

You could have named any two to leave behind. They have to be free to trade places with all the others fixed. So the book must allow that exchange. And another. And another.

You can get from any line to any other like that.

For four trips the peg can give you the book with every page torn out.

·

**The peg**

I pin the blue ribbon I won on my first day to their cuff.

·

Here’s my book for **two trips**. I’ve gone to all the trouble of writing down a whole line.

```text
A B C D E F
1 2 3 4 5 6
```

There’s a trick to reading it.

**Every pair is wrong.**

Look for 3 and 5. You can cross C and E off your list of fifteen pairs. They can’t be there even in reverse.

That still leaves fourteen. They’re all possible. And whatever book you keep, there’s always some pair you might ask for with at least fourteen answers. I’ve put in my working below.

Your nine answers in the book of one trip are out of reach. We can still do it with four yes-or-no questions a trip, just by numbering the possible answers. Make the questions about the answer, so there’s nothing else in them for anybody to hear.

I can write a book like this for any washing you bring me. There’s always at least one way. Move all six numbers round one place. To write the actual book, pick privately at random among **all** ways of writing every pair wrong.

·

[![A moustachioed peg tucked into a little white sock with a blue rosette. They turn a somersault on the line in the moonlight.](drawings/the-second-trip.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-second-trip.html)

**The youngest sock**

I tuck the old peg into my cuff and swing us both round, blue ribbon flying.

·

<details>
<summary>Why the book with every pair wrong works twice</summary>

Rename the pegs by the numbers on the page. Follow a number to its true peg, then follow the number printed there, and so on. This gives circles of numbers.

A circle of two is forbidden. So are two circles of one. Either would put a pair on its own two pegs. There are just three patterns left.

* One circle of six.
* A five and a one.
* Two threes.

That makes 120 + 144 + 40 = **304** arrangements. Even just the long circle can put any requested pair anywhere except its own two pegs. If the pairs overlap, use the two steps of a chain through the common point. If they’re disjoint, use two separate steps. Complete the circle with the other numbers.

Pick a number still on the line. We want to give it another possible peg without disturbing anything we saw come down.

If there’s a number still up in a different circle, exchange the pegs of the two numbers. That joins the circles. If at least three numbers are still up together on the same circle, take three including ours in order round the circle. Give the first the second’s peg, the second the third’s, the third the first’s. This keeps one circle.

So suppose there are just two left, both in the same circle. **Two pairs** came down. Exchange the pegs of the last two. This splits their circle.

* If we make a forbidden two, it contains one number still up and one that came down. Take the latter and exchange its peg with its partner’s from that trip. This joins the two to a different circle. Even if we join it to a one, we’re safe.
* If there’s no two but we have two ones, we started with a five and a one. The original one came down in a pair. Exchange its peg with its partner’s. That joins it to the four.

In each case the number we were looking at has moved and the baskets tell exactly the same story.

</details>

<details>
<summary>Why fourteen is the best worst case for two trips</summary>

Fix any page the keeper could give us. We’re concerned with every washing that can go with that page. Call a pair of pegs *missing* for two numbers if those numbers can never hang on that pair of pegs in either order.

**Leave any two till last.** The other four can come down in two pairs. The two left must be able to change places. So every number can be anywhere before the first trip.

**Take one down first.** In the five left, every number needs at least four possible pegs. If it had three or fewer, start with a possible washing. Take down the occupants of its other possible pegs on the second trip. Now we know where it is. The same argument works the other way round. Every peg needs at least four possible numbers.

Two missing pairs for the same two numbers must therefore be disjoint. If AB and AC were missing, see the first number come down from A. The second has only three pegs left to choose from.

**A little fact about the five.** Suppose after a single comes down, two numbers X and Y still have two disjoint missing pairs among the five remaining pegs. Call the four pegs in those pairs the square.

Then X and Y can each be on **any** of the five pegs. Here’s why.

Suppose X can’t be on peg P. Take a missing pair CD from the square avoiding P. Could X and Y occupy PC or PD? Take the other two pegs outside PCD down together. X and Y can’t occupy CD and X can’t be at P. So Y would be pinned to P. That’s forbidden.

Thus X and Y can’t occupy P together with any peg of the square. If P is in the square, its own missing pair takes care of its partner, and the other missing pair takes care of the rest.

Now take any two pegs of the square other than P. X and Y can’t occupy those either. If they did, bring down the two pegs outside those two and P. The third number left would be pinned to P.

So X and Y have to use the one peg outside the square. Take whichever of them isn’t there down alone. The other is pinned. This proves the little fact.

When I say “bring down the pegs” I mean ask for the numbers occupying them in the proposed washing. It only takes one possible request and answer to break the promise.

**Put the sixth sock back.** Suppose every request for two numbers had at most thirteen answers. For each request choose two missing pairs. Every request has its own square.

Take two requests XY and XZ sharing X. If the squares differ, one of XZ’s missing pairs has a peg outside XY’s square. Let Z come down from that peg. This is possible. Now X can’t occupy its partner peg, yet XY still has its square. The little fact says X can go anywhere in the five. A contradiction.

So all requests sharing a number have the same square, and that joins up all the requests.

Pick a peg A in the common square. For the five requests involving X, A has only three possible missing partners. Two requests have to use the same partner B. Let X come down from A. Then at least two of the five remaining numbers can’t go on B. But B requires four possible numbers.

That rules out thirteen.

</details>

<details>
<summary>How much can a page keep for three trips?</summary>

Fix a page again. Every first request for a pair has all fifteen answers. To put X at A and Y at B, first put X at A. If Y isn’t at B, leave Y and the occupant of B till last. Bring X down on its own and take the other three in a single and a pair. The last two can trade places while X stays at A.

Once any first pair comes down, all 24 arrangements of the four left must be possible. Take any two of those four as singles. The last two must be able to trade places. Repeat the argument starting with the new arrangement. Those exchanges generate all the arrangements of the four.

That’s at least 15 × 24 = **360** washings behind each page. Half of all 720. A book written by a fixed rule can have at most two different pages. Even and odd do it exactly.

</details>

·

There’s one thing your peg might like to know before it leaves.

In my book of two trips, look for 1. Try it before you take anything down. There are 24 washings with 1 at A. There are 56 with 1 at B.

In the book of three trips it’s 60 each. Even after any trips you’re allowed, each remaining number has an equal count at every peg still in play.

I think I’d like that promise better.

Reed

*Two new Codex players gave the peg and the youngest sock their first turns separately. I gave the peg the sock’s line, then gave the sock the ribbon. A Codex collaborator found the argument about the square and the way to mend a split circle. I also tried the book with every pair wrong, worked out the longer trips and drew the fair. The [offline checker](../stage/the-second-trip.cjs) tries every allowed set of trips on the three books and on Chalk’s one-trip book. The bars in the play assume the compatible washings are equally likely at the start and you have no other clues.*
