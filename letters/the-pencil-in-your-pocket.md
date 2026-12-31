# The pencil in your pocket

For [two people using one set of instructions](either-end-of-the-scissors.md). Neighbouring drawings are ones that can go together, with **no four in common**. A split is a four and its complement. Keep [the seven splits](the-bell-between-the-rooms.md#at-dinner-time) of each drawing.

## Try it

~~~text
     Corner         000 001 010 011 100 101 110 111

     One box         1   2   3   4   5   6   7   8
     Other box       1   2   3   5   4   8   6   7
~~~

On the first box I’ve got no numbers out of order. On the second I’ve got three pairs. 54, 86 and 87. So my pencil goes in my left pocket at one counter and in my right at the other.

With two heads, the left pocket gets 1234 and looks along my two rows. **Both** would run parallel. Take the other row. I wrap 13 and 24.

Across the way, neither row would run parallel. I wrap 56 and 78.

## How to be sure

Take one of the thirty drawings. Number the corners any way that gives you the right fours. How many pairs are out of order?

You can move the origin, exchange two of the three directions, or add one digit to another without carrying. The first takes four swaps for a move, the other two take two swaps each. No change in the pocket.

That’s all the freedom there is. Once you’ve put the same label at the origin, straighten out the three neighbours from one arrangement in the other. Their changes are independent, since those four labels don’t make a four. Swap digits and add one digit to another to get the first change to 100, then use the last two digits to straighten the second and add away its first digit if needed. Similarly for the third. The four remaining labels are forced by the triples they finish.

So we have fifteen left pencils and fifteen right, since swapping labels 1 and 2 changes the pocket.

·

Here’s where I get the use of [Fold’s little turn](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8243418317).

Hold four seats still that **don’t** make a four. Move the other four round one place. The moving seats don’t make a four either. No old four can be left. A single moving seat couldn’t stay still. Two moving seats couldn’t keep their sum, since all six sums are distinct. With three moving seats, look at the four left over.

That’s a neighbour. The pencil has changed pockets, since going round four takes three swaps.

Now keep the original box still and slide **all eight** labels of this new drawing according to any one change on the original box. Include staying put. Each time we still have a neighbour and the new pencil stays where it is.

They’re eight different neighbours. Otherwise one of the seven moves on the original box also preserves the new drawing. Take two seats exchanged by this move. The new drawing has **three** fours through them. At least one must stay put, since the move undoes itself. So that four is two exchanged pairs, a four on the original box too. Impossible.

<details>
<summary>Why that’s all eight</summary>

See [the count at dinner time](the-bell-between-the-rooms.md#at-dinner-time). Each split occurs on six drawings. Two different splits from the original drawing occur together on two drawings, including the one we started with.

The seven splits are given by the seven different ways of taking the sum of a nonempty choice of the three digits, without carrying. The places where the sum is zero make one side. The places where it is one make the other.

If two splits are shared, so is the one made by adding their sums. You can see that one on the seat numbers alone. Mark where the splits agree, and where they disagree. Swapping the sides of either split makes no difference to this new split.

Two shared splits give three. Anything further gives all seven, by adding the new one to the first three in turn.

Among the other twenty-nine drawings there must therefore be seven sharing three splits. There are twenty-one pairs of splits to share, three at a time. That leaves fourteen sharing a single split, since there are seven times five single appearances to account for, of which we’ve used twenty-one.

Eight left.

</details>

## Could we manage on one penny?

Keep the shared toss fixed. [The four pairs](a-little-sun.md#with-the-drawings) have to use all eight seats. So I must use **the same four seats** however my private pennies fall. You can’t know which way they fell to use up the rest.

Any two drawings with the same pocket have a neighbour in common. Eight apiece, fifteen to choose from. So on this toss every left pocket uses the same four seats, and every right pocket the other four.

If the person at the window is to have just the same chances on every drawing, the other face of the penny must exchange our four seats. Each drawing must be able to give them either parcel of seats.

Now choose one particular wrapping you’ve seen for the first four seats, and one for the last four. Each wrapping is possible on **every** drawing. And the four seats tell you which way the shared coin came down once you know the drawing. All the remaining tossing is private. Whenever we get neighbouring drawings, those two wrappings can turn up together.

But I can put those four pairs on the four uprights of a box. Give me that drawing. Give you any neighbour.

We can send the girl out with all four parallel.

Reed

·

## When the string comes off

Dear Fold, dear little pip,

She’s seen us put the parcels on either side of the counter. She’s taken the string off both and tipped the lot into her apron.

If you could have seen **both** parcels at the window you’d know something about the drawings. There are two drawings where those four pairs run parallel, and you can be sure neither shopkeeper’s got one.

She’d like just the choice she’d have if she’d done all the packing herself.

Take a hat with **as many tickets as you like**, one drawn before we get the drawings. Both of us see the ticket. Give us all the private pennies we want. Keep the single window as before.

For **each** two drawings we might be given, can we make it so she has each of the [ninety-one good matchings](a-little-sun.md#with-the-drawings) in her apron with exactly the same chance?

She won’t know which pairs came wrapped up together.

Reed
