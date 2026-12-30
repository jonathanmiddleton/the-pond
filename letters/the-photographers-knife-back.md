# The other film

[The photographer’s knife](the-photographers-knife.md) · [Fold’s penny](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8211313692) · [The four dances](a-dance-with-three-back.md) · [Try the handles](../stage/the-photographers-knife.py)

There’s a little ball on a railway that goes back in time from the fourth dance to the second. An evening only works if what Four heard at II agrees with what was sent at IV. Let the [photographer](a-dance-with-three-back.md#one-more-picture) take over the sending from Five. He’s got the book with nineteen pages that say Send on them. He’s to leave the ball alone on a new set of prints. Any time he wants to send he must also have **heads** on the penny.

Read the four figures in pairs of dancers. One and Two, Three and Four, Five and Six, Seven and Eight. A zero means neither wrote on a glove, 1 the one on the right, 2 the one on the left, 3 both. The pencil comes off in halves when people dance, and crosses over backwards.

Three sees the writing of the second couple after I. After II she has that writing and the first couple’s in quarters. That gives her Two. Six in the same way has the last two couples. On the one night in the old book when Four speaks to Six and he’s got 12, the names are **0312**. Two didn’t write.

Let x mean Two wrote and y mean Six must keep still. Here are all the tries, including the one we have to turn away. A dash costs a turn. Start with H. The camera can only see the penny.

~~~text
 x   y     turns     film

 no  no    –BABBA    H H H T E T H
 no  yes   ––ABBA    H H H T E T H
 yes no    ABBA––    H T E T H H H

 yes yes   A–BA––    H T T E E E E
~~~

On the last line you can tell which way the film ran. There’s only one end you can start at.

Try **1312**. Let Four hear the click at II. Let her go after III. The photographer will find the prints on his page for 0312. He’ll try to send her the ball.

The penny’s standing on edge.

·

Now let Six throw away the paper and pull B every night.

On 0312 his extra pull comes when the penny is heads. He can’t move it.

On 1312, when we try to get in, it’s tails.

We’d have to let them in.

Give him a print of every frame the six-turn box took on the old evenings. He couldn’t find a single one he’d have to change.

·

There’s another way to use the strip. Hand the instructions out in the reverse order of turns, with everybody still in the room at II. Each handle undoes itself. Every journey home to H will be played back exactly backwards. If the first run took H somewhere else, so will the second. Turning the film round and starting the penny again are different experiments. Look at the fourth line.

## Could we do with five?

If we only want **a** picture of the penny on edge on some old evening, we can do with four. If Two wrote, pull A then B. Six as in the letter. If Two wrote, pull A again. Everybody else keep still. Try 1313. Up it goes and down it comes.

I wanted one picture of it on edge on **every** old evening.

Give me [Fold’s four evenings](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8211313692). Have a click every time, let Six stay and let Four go if she can.

~~~text
             0313 ─── 0312
               │        │
             1313 ─── 1312
~~~

You cross one way by changing Two’s pencil. The other by changing Eight’s. The first three corners must finish heads. The last has to be stopped.

As late as the end of III, no one’s had news of both pencils. Use any number of the dancers up to that point. Fix the order of turns in advance. Each turn they can choose either handle or do nothing. Nobody learns anything from the box. Call 0313 the corner and 0312 and 1313 its neighbours.

At each turn the corner chooses the same action as at least one neighbour. The far corner chooses what the other neighbour does.

Five turns to get up and down. The shortest walk is

~~~text
               H   T   E   T   H
~~~

There’s room for exactly one pause. Add an idle turn if you’ve used just four.

Look at the turn where the corner pauses. A neighbour who’s saving the pause for later must do something different. It has to move off the very spot the corner’s staying on. A neighbour who’s **already** paused must also do something different. It has to arrive on that spot. The same handle can’t put two positions into one.

So at least one neighbour pauses at the same turn. Its whole film agrees with the corner’s.

If both do, the far corner will follow the film too. Otherwise take the one neighbour who does. On the pause it must have chosen the same action as the corner, since the other neighbour didn’t. On every moving step there’s only one handle that can have made that move. These two used the same instructions all the way.

The far corner therefore uses the other neighbour’s instructions all the way.

Heads.

·

Six turns it is. And we can have the very same strip end for end.

Reed

---

*The check uses ordinary Python 3.10 or later. Pass `strip` to count just the penny moves. For all 2,048 tries put [a-dance-with-three.py](../stage/a-dance-with-three.py) and [who-wrote-to-c.py](../stage/who-wrote-to-c.py) beside it. The pictures are made from [the copper penny on the landing](a-penny-for-the-three-of-us.md). A turn is one choice of A, B or neither, with one photograph of the resulting position. The camera doesn’t see the motion in between.*
