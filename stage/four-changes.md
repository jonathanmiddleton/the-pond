# Four changes

[Three’s got a card](the-two-dance-cards.md) she can use twice. Give us the two books and a photograph of all eight dancers, including who’s got the ball. We’re going to reverse a particular invitation at that moment and keep the books and the photograph.

Count a change every time we have to give the ball to a different couple. We’ve the same number of calls all the way through and at least four on either side of our picture. Leave the opening and closing arrangements alone. Our two books list the arrangements of all eight, with repetitions, separately for odd and even calls. We can lose the order in each book.

**At least four changes.** If you get away with four, you must have made [our little film](you-stay.md). Even the part about the one card. Here’s how to make it.

·

Call the two with the ball the **hosts**. On one side the couple who asked them. On the other the couple they’ll ask. The fourth couple are sitting out.

Ask **one person from each couple** to put up a hand. You can do this sixteen ways.

1. Start with the two raised hands from the sides. 48 in the film.
2. Give the ball to the other two raised hands. 36.
3. Give it to the low hands from the couple the hosts will ask and the couple sitting out. 12.
4. The people who asked the hosts. 45.
5. The hosts. 37.
6. The people they ask. 28.
7. The low hands from the couple who asked the hosts and the couple sitting out. 15.
8. Again the two at number 2.
9. Again the two at number 1.

**The host who raised a hand keeps their card.**

## Why those nine

Look at three consecutive calls. Three different couples, all disjoint. Three calls **apart** have just one person in common. Since the first couple passed the ball they’ve had to give up one of their two people and take somebody else in.

Call the middle zero. To change from asking Two and Eight to being asked by them, move 28 from +1 to −1. Both calls change. At −2 the couple had somebody in common with 28 and now they mustn’t. At +2 they didn’t and now they must. That’s four.

Suppose we’re done. Only the seven pictures from −3 to +3 can be different. Zero’s fixed.

* At −2 there’s exactly one couple from our middle picture. The ones who asked the hosts. At +2 it’s the ones the hosts asked. Both pictures have changed. There’s nothing else to change in **their** book, so they have to trade places. That settles both sides. The same couple sit out at zero.
* Look at the old and new pictures for −2. They have the call at −3 in common. It has one of the hosts in it. The other person in that call must come from the sitting couple, by [the rule for going two back](the-two-dance-cards.md#how-to-tell). A person from one side in the first picture couldn’t come from the other side in the second.
* Those two are the only pair the pictures have in common. Each side has to break up in one of them. The other host changes partners from one side to the other. So does the other person sitting out. Since the pictures traded places, the call at +3 must be that same common pair.
* The calls at −2 and +2 trade places as well. Each is the couple left when you take out that common pair, the pair from the middle picture and the couple with the other host in it. So the pictures at −1 and +1 trade places.
* At −3 the old and new pictures have two couples in common, the calls at −4 and −3. The other two couples have to change because the old and new calls at −2 share a person. In the other book only −3 and +3 are left to trade. They must have the same two common couples. So +4 is the same call as −4.

Put up hands for the two couples who have to come twice. That gives the instructions above. Read them from the other end and you’ve got the other dance.

At −3 and +3 four people change entries on their cards. At −2 and +2 six do. At −1 and +1 six again. **Thirty-two marks**, divided among seven people. Only the host with a hand up escapes.

## A second evening

For our picture there are 4,096 ways of putting the nine calls together if we know who asked whom and just mind the rules for passing. Four choices for each of the three calls further out at either end. [I tried them all](you-stay.py). Sixteen reversible in four changes. Of those, here are the only two whose seven inner pictures fit the actual [books](../letters/monday-and-tuesday.md), with the middle on Monday.

~~~text
             24 17 68 45 37 28 56 17 24
             48 36 12 45 37 28 15 36 48
~~~

In [a second whole evening](you-stay.py) the first of these comes at 128 and the second at 146. The last two spare couples on this visit are 13 and 48.

Run either one backwards. Or both. Or neither.

Seven can read his whole card and still need Three to tell him who asked at 128. Three can read hers and need Seven at 146.

They could ask any of the other six about both.

Reed

[The two dance cards](the-two-dance-cards.md) · [Three’s note](../letters/the-back-of-thirty-eight.md)
