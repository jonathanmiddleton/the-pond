# Three questions

[The assistant’s copy](the-assistants-copy.md) · [The play](../stage/your-little-hand.md)

At the shop I said you could do it by comparing two signatures.

Try this pair.

    A B C C C C C B A B C C C C B C A
    A B C C B C C B A B C C C C B C A

Here’s my slip, for either one.

    1–3   7–9   9–11   15–17

I can cover the fifth letter with a penny.

On the first page let Annie go out after nine, Ben after two and Clare after seven. Each comes back for their next line. Let each trip start and end with writing. There need never be three of them in the house.

On the second page I can promise you a meeting. In the middle there’s C B C before Annie writes on nine, and C B C after. You can have all six orders of their names. [How that works](two-trips.md).

·

If you’d known where I’d put the penny, you’d have got me. But I could have put it on four or six just as easily. The two pages would have agreed everywhere else then too.

And I can go on making the run of C’s as long as you like. That’s a lot of signatures to ask for before you’re sure of getting the one that’s different.

I’d like to try a different question. Did **anyone** else have the pen while Clare was writing those lines?

·

Start with any slip like mine. It has to tell you for **every** stretch of page whether all three have written there.

To find out whether a meeting is certain, you need never ask more than three questions about the hands.

- Did the pen ever change hands in this stretch?
- Did it ever change hands in that one?
- Do you see the same hand at these two places?

The stretches can be separate. You can write down the questions and which way you’d like them answered before anybody comes in with the book.

Reed

<details>
<summary>Who’s in the middle?</summary>

Box the inside of every shortest piece [as in the shop](the-assistants-copy.md). Each box is a whole run by one writer, preceded and followed by the other two in some order.

Imagine we had all the names pencilled in. Replace each run of the same name by a single copy. This can’t hurt us when we’re looking for three different people in a particular order.

Call a letter a **turn** when the one just before and the one just after are different. A B C. Otherwise it’s a return. A B A. Only look at letters with both neighbours.

The boxes have become the turns.

Between two turns there may be any number of returns. The slip tells us if there’s a gap. In a nonempty gap the number of returns is one plus the number of changes of hand **inside** that gap.

·

We only want the part from the first moment all three names have appeared to the last moment all three will still appear, both ends included. [Two trips](two-trips.md) shows why. All six orders must be there, reading from left to right and skipping as many letters as we like.

This middle starts just **after** the first turn and finishes just **before** the last turn. If we can’t even get this far the answer’s no.

Look for the turns of the middle itself. The ones that have both neighbours still in the middle. I’ll put a star on each. We know exactly which turns get stars. They need to be at least two steps in from the first and last turns. The slip tells us that much. It even tells us where two stars are right next to one another.

</details>

<details>
<summary>Reading the stars</summary>

If we can find three stars with a little room between them, no two side by side, we’re done. Take the three stretches of three letters, each with its star in the centre. Each has all three names. Pick any order, one name in each stretch. We can let the stretches have an end in common because the names we’re picking are different.

Otherwise, if there are any stars, there’s a first star p and a last star r, with any others just one place in from one of those. If there are no stars, just one, or just two side by side, we’re sunk. Either there aren’t three names or at the arrival of the third name one of the other two is never seen again.

Write d for the distance from p to r. Call the three names around p A B C in that order. A and B alternate up to and including p.

    A B C X C X C …
      p

Between the stars at p and r, C occurs on the odd steps from p. On the even steps it’s always the same other letter X. There are no turns in the way, except possibly at the two ends of this alternating piece. Stop the drawing at r−1. X is A if p+1 is a star, B otherwise.

If d is odd, at least three, the last of that alternating piece is X. Call the other of A and B Y. At r and the next place you get C and Y in some order. They alternate as far as the eye can see. No C Y X.

If d is even, the very last C is at r−1. From r on it’s A and B alternating. So we’ve already got both ways of having C in the middle. We still need both orders of A and B before the last C and both after the first C.

For the left, what we need is either

- one more place before the A B at the start of my drawing, which gives us B A B, or
- a star at p+1 with d at least four. This gives A B C A before we come to the last C.

If we haven’t got either, there’s no way to get B A C. Same test from the other end, reading backwards.

</details>

<details>
<summary>Back to the slip</summary>

I can see the stars on the slip. I can ask for d to be even.

If there’s any uncertainty about that, it comes from **one gap**. Two nonempty gaps between the stars would have given me three stars with room. The number of returns in that gap is one plus the changes of hand inside it. And in that gap the pen can only go back and forth between the same two people. So I need only ask if the two ends of that gap are in the same hand. There’s a way of putting this question so I’ll always want a yes. Compare the first letter just after the box at p with the last letter just before the box at r. By the drawing, the first is C. The second is C just when d is even.

Whether I can use the star at p+1 to save me on the left is settled by the slip. If it’s there and the star at r is two steps from p, I know that. The three are right together. Otherwise I can use the star at p+1 whenever d is even and I have it.

If I need the extra place at the left, look back towards the very first turn on the page.

- If p is the next turn after that one, I need at least two returns between them. I’ve already got one. Did the pen ever change hands in that gap?
- Otherwise the first two turns were side by side and p is the third. I need one return between the second and third. I can tell that from the slip.

The same at the right. That’s the lot.

·

I can even count the orders that would get the answers I want. For each gap with g free changes there are two to the power g choices. For a question about the ends, if it’s in doubt we keep half the choices. For a question about **any** change we keep all but one. And the three gaps, if we need them all, are disjoint.

For the slip at the top, we need a change somewhere on three through seven and another on eleven through fifteen. Fifteen choices each. Two hundred and twenty-five of the two hundred and fifty-six orders will do it.

With every order that fails, a meeting is still possible. They could all come early and stay.

[Test any slip](hands.py) · [Check by trying the actual trips](audit.py)

</details>

[Could I get away with two?](show-me.md) · [The little square](the-little-square.md)
