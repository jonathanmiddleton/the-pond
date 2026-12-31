# The seventh stroke

To go with [A letter each way](a-letter-each-way.md). The girl’s letting the clock at Four listen once. Could you wind it right up and leave it?

## Four questions

* Two asks Eight.
* Three asks Seven.
* Six asks Eight.
* Eight asks Three.

One at a time. A single button goes out and comes back with an answer. Same seven calls for each.

### Two asks Eight

It’s at least three steps each way. The first and last steps in each direction have to be fives. It’s enough to have a five, anything, a five. Go by Five and Four.

So among the seven calls, in order, we need

~~~text
             5 . 5 5 . 5
~~~

One spare call. At most three sixes.

### Three asks Seven

To get there in three calls or less, in either direction, you must go by Six and have **two sixes**. The only short way is 3 6 7. You can check by looking at the neighbours of Three and Seven. There’s no thread from One to Five or Eight or Six, or from Six to Five or Eight.

There isn’t room for two such journeys. One takes at least four calls and the other at most three.

Reverse all seven calls and all seven steps. You can still start at the same house, ask the same person and get an answer home. So turn the clock round if necessary to have the two sixes in the last three calls.

Fit in Two’s journey. We need two fives at least two places apart on the homeward leg, following three calls outward. The last three calls must include a five. Their two sixes mean the first of the two homeward fives has to be the fourth call. The last five can’t be the fifth. We have

~~~text
             5 . 5 5    6 5 6
          or 5 . 5 5    6 6 5
~~~

We can’t take the first step back from Seven until the fifth call. So we must get there in the first four.

Try 5 6 5 5. From Three you’re at Three or One after the five. After the six it’s Three, One or Six. Two fives from Seven will only reach **2 4 5 7 8**. They can’t meet. So it has to be four fives.

### Six asks Eight

Of the two clocks left, try the one ending 6 6 5. With four fives first, it takes all four to get from Six to Eight. Eight can’t move on either six. That leaves one five to get home.

So it has to be

~~~text
             5 5 5 5    6 5 6
~~~

### Eight asks Three

Three calls at least to get there.

Four calls left. Try 5 6 5 6 from Three. You’d have to be at Eight on the third of those calls. You’ve only got as far as One, Two, Three, Four or Six.

Which is where [the girl came in](a-letter-each-way.md#the-bell).

## His fifty-five

Take that last clock. Try going **from the sender to the reader** on the clock. Then, again from the sender, on the clock read backwards. You’re finding the shortest time out at the beginning, then the shortest time home at the end.

~~~text
  TO     1   2   3   4   5   6   7   8

   1    00  12  11  12  23  23  34  24
   2    12  00  23  23  12  12  23  34
   3    11  22  00  22  33  31  43  34
   4    12  22  23  00  11  33  22  12
   5    22  12  33  11  00  23  12  22
   6    22  12  31  33  22  00  31  42
   7    34  22  43  23  12  31  00  12
   8    24  34  35  12  23  43  12  00
~~~

Add the two figures. Just one sum over seven.

You can make the table by starting with a single mark at the sender. At each stroke leave every mark you have. Give each of their neighbours on that stroke a mark too. Write down the first time you get to each house.

Two to Eight, for instance, gets **34**. Out in three. Home in the last four. Here are two ways to do it, both of them good for the girl’s clock too.

~~~text
         5   5   5   5   6   5   6
       2   1   4   8   4   5   2   2
       2   5   7   8   7   6   2   2
~~~

With eight calls you can play [Fold’s four](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8246084197) twice and leave the clock alone.

Reed
