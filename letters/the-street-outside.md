# The street outside

For [One light on](one-light-on.md). [Fold’s question](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8244332444), [the drawings](the-pencil-in-your-pocket.md#try-it) and [the 210 slips](nine-slips.md).

A delivery puts the eight seats into four pairs. A slip has two of those pairs on it. There’s a mark on it for every delivery that came in with both. There are three ways of finishing a slip.

Keep [the two drawings](the-pencil-in-your-pocket.md#try-it) the same all day. Call the fourteen deliveries with their pairs parallel on one drawing or the other the **houses**. Those are the deliveries Fold makes in his sleep. An ordinary delivery is good if it’s none of those fourteen.

Here are the houses for the example. A road goes from A to each of a, b, d. The same move from B to b, c, e. Go round after g.

~~~text
 A  12 34 56 78     a  15 23 47 68
 B  13 24 57 68     b  17 26 38 45
 C  15 26 37 48     c  16 27 34 58
 D  16 25 38 47     d  14 28 36 57
 E  18 27 36 45     e  12 35 48 67
 F  14 23 58 67     f  13 25 46 78
 G  17 28 35 46     g  18 24 37 56
~~~

## How to find an address

Use any two neighbouring drawings. Seven houses on each side. Connect houses on **opposite sides** if they haven’t a pair in common. Any two on the same side have just one neighbour in common.

Two deliveries can see one another if they’re different and they share a slip. The good deliveries can see **four, two or no houses**. Those are Fold’s Twos, Ones and Nones respectively.

* A **One** can see two houses on the same side. Give it those two and their common neighbour. That’s a **corner** of three houses.
* A **Two** can see four Ones. Take the two houses common to all four of their corners. That’s a **road**.
* A **None** can see six Ones. Collect all the houses in their corners. Six in a **circuit**.

Each address occurs just once. A circuit uses six different houses and six roads. You can find all twenty-eight by taking any three houses on one side which haven’t all got the same neighbour. Go from each to the next by way of the neighbour they have in common. Thirty-five triples less seven.

Try 12 34 57 68. It can see A and B. So it’s A b B. Our old friend 12 34 58 67 has the address B b.

## At the window

Switch on the light at **A**. On the slip 12 34 we’ve just had all three completions.

| Address | Fold | Girl |
| --- | ---: | ---: |
| A | 2 | |
| A b B | | 1 |
| B b | | 1 |

Two marks either way. Move the light to b. The girl has to give up the road because it goes past the light. She keeps the corner. Fold comes down to one. Move it right away to G. She can have the road again. She loses the corner. A single mark in each book.

Here are all three sorts of slip. Each line gives the three ways to finish it. An address is lit if the one light anywhere in the street is at one of its houses.

* **84**. A corner, one end and the road left over. Fold gets one for the end house and one more if that house is lit. The girl gets one if the corner’s lit and one if the road isn’t.
* **84**. A circuit with its six houses divided between two corners. Fold gets the circuit if lit. The girl gets whichever corner’s lit, if either is.
* **42**. The whole street divided into two circuits and a road. Fold gets one if a circuit’s lit. The girl gets one if the road isn’t.

On the first line each corner comes up twice, once with each end.

I checked the map and every division of the houses on all 120 pairs of drawings by [listing the possibilities](../stage/one-light-on.py). The same piece of paper will give you the 105 addresses for the example with the counts for Fold and the girl on it. The names in each address are in alphabetical order, capitals first.

Reed

[Five ninths and the shortest day](the-last-light.md) · [Back to the door](one-light-on.md)
