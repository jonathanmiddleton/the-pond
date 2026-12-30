# What the penny buys

[Which two first?](which-two-first.md) · [Five for the bell](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8204010353) · [Count the strips](../stage/which-two-first.py)

The clerk C has the address. Each of three assistants A, B, D is responsible for one of the three lights in the windows. Four pennies, one each. Heads for a light. Everybody called on a bell looks at the **other three pennies** and then the people called all set their pennies down together.

Make the total number of heads even. Exception for C. Make it odd if the windows don’t yet show the address.

The girl needs a single strip of calls that works from any of the sixteen ways up, for all eight houses. By the end we must have the right windows and even heads.

## Can they change the rules?

Suppose we could give each person a new little table of what to put for each thing they might see. We want to be able to go home on the finished picture and be sure nobody would change it.

Put up the eight finished pictures. Cover A’s penny with your thumb. Each possible sight under the sun appears once. What’s covered up is just what it takes to make even heads. So A has to play Fold’s way. Same for B and D.

Show the clerk some wrong windows. Put his penny so there are even heads. If he didn’t want to change it we could start that way up and be there till Christmas.

There’s no choice left.

## Can they change the strip?

Here are the cheapest strips for each length. I count named windows. Calling AB and calling BA are the same bell. The girl can call one, two or three at once. The table comes out the same if she can call all four too.

~~~text
     Bells     Fewest calls      Wages     Strips

       11           19            112        30
       12           18            114       240
       13           16            113        72
       14           14            112        18
~~~

No strip shorter than eleven. Fifteen bells at eightpence a bell already cost 120.

At eleven bells the thirty all give the clerk seven calls, and the three windows **three, four and five** calls in some order. At fourteen bells the eighteen all give the clerk seven. Seven more to share. Neither end of the table will let him pay the three windows alike.

At thirteen bells, twelve of the seventy-two give them three calls apiece.

## How I counted

Set out all sixteen pictures of the pennies. Let’s say the letter’s for the house with all the lights out.

For a different address, turn over the penny at each window where you want a light. Turn the clerk’s over as well if that makes an odd number of turns. This preserves the even and odd totals and takes right windows to right windows. We can make the change before a bell or after it and see exactly the same thing. So the one house is enough.

Write down the whole **set** of pictures we might be left with after one bell. For the next bell pick one call and use it on that whole set. Try each possible call that way, keeping the resulting sets separate. Keep going. The prize is the set with the one picture of four tails.

If exactly the same set turns up twice at the same length we need only the cheaper way to get there. Keep all ties. Every continuation works the same way on both of them.

That gives us the table. The [counter](../stage/which-two-first.py) goes back over all the tied strips and actually calls the names, from every start, at every house.

·

When the postmaster finds his penny, two of the three at the windows have to take a cut. The other breaks even. She makes tenpence on the extra bells.
