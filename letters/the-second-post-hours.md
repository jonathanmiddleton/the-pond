# The man’s working hours

[The second post](the-second-post.md) · [Fold’s three squares](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8203359073) · [Why the names pay](two-mistakes-running-bill.md)

A mistake means that the two orders differed that morning. Say Yes for *Today*, No for *Later*.

## A card left on the mat

You know all four orders. Somebody has filled in the squares. Can you tell if they’re right?

Try Thursday. Does it tell you what the stairs wrote on Wednesday?

It had better. If it tells a lie, Wednesday has to put Yes when Thursday and Friday agree. Thursday has to put Yes when Wednesday and Friday **disagree**. One of those two will always want to change.

So Thursday’s settled. Now you can do the rest in your head.

* **Tuesday** thinks Wednesday and Friday differ exactly when Thursday says Yes. So on a Tuesday mistake put the opposite of Thursday. Otherwise copy Thursday. That gives the favourite. Yes for Sixteen.
* **Wednesday** copies Thursday unless there was a Wednesday mistake. In that case it copies Tuesday.
* **Friday** says Yes when those two middle squares differ. That’s just when we’ve had two mistakes running.

That card works. Friday’s rule makes Thursday’s rule hold as well. There’s no other.

I particularly like Wednesday’s square. On a Tuesday agreement it tells you what the stairs wrote on Wednesday. On a Tuesday mistake it tells you what the milkman wrote on Wednesday.

## Making it come out

Ask Wednesday first, on four Noes.

If the stairs wrote *Today*, Thursday’s wrong and the last two squares agree. If the stairs wrote *Later*, Thursday’s right and the first and third squares both say No.

Wednesday’s put down exactly what the stairs wrote. With Friday still No, Tuesday and Thursday can both do their sums. Wednesday goes back and gives the answer it meant to give all along. Friday finishes off.

## Somebody’s used the card

Before those five calls, try Wednesday and Friday. Now we come round to Wednesday again at the start of the five.

~~~text
     Wednesday    Friday    Wednesday   |   Tuesday    Thursday    Wednesday    Friday
~~~

All we want at the bar is for Wednesday and Friday to differ if the stairs wrote *Today*, and to agree if they wrote *Later*.

If Thursday’s wrong, the last Wednesday before the bar always gives us just that. Look at its rule.

If Thursday’s right, both visits to Wednesday give the very same answer. Nothing it uses has changed. Friday puts the two answers into the right relation in between.

So whenever we get to the bar, Tuesday and Thursday can make out the stairs’ word. That’s enough.

## Why he needed Friday

The clerk sees the finished squares only. Each day has one fixed rule. It can read the other squares and any books belonging to its own day. We want one and only one way to satisfy everybody, for every set of orders.

Look at [the two tables](two-mistakes-running-bill.md). Fix a completed card. The places it fits make a **rectangle** in the table, even if the rows or columns have gaps. Tuesday can strike out rows. Wednesday can strike out columns. The other days can accept the card whole or throw it away. A place left in is a place where the clerk will see that very card.

With three squares there are at most four different completed cards. When you know Tuesday and Wednesday, Thursday has no choice.

To get all four tickets in ink, cut out the two Tuesday mistake rows where they cross the two Wednesday mistake columns. We need at least two cards in that little corner, one for each boy. We’ve got to cover the rest with two rectangles.

~~~text
                         Wednesday
                      Agreed     Mistake
    Tuesday  Agreed      ·          A
             Mistake     B          ink
~~~

No rectangle can take anything in A and anything in B without cutting into the ink. So one rectangle has all of A, one all of B. Where does the dot go?

A can extend into the dot by whole columns. B can extend into it by whole rows. If both took anything they’d overlap. The whole dot goes one way or the other.

In A, in B and in the dot separately the two boys are tied. We can get half of the remaining 572 tickets right. Add four. **290.** That’s what Fold got.

## Why he needed five calls

Suppose we want all 296 and the four in ink. One wrong favourite anywhere costs us at least a penny.

Take a fixed Tuesday mistake. The four different Wednesday orders need **four different cards**. Both names in pencil and both in ink. Take a Tuesday agreement. We need two names in pencil. Neither card can be one we used before. A rectangle taking a Tuesday agreement and a Tuesday mistake would want opposite names in the same column.

Six cards at least. On a clean start we have to call on both Thursday and Friday. Miss one and the other’s fixed by Tuesday and Wednesday again. Only four cards.

We have to call on Tuesday to learn anything about Tuesday. We have to call on Wednesday at least twice to get four different cards on that one Tuesday mistake.

That’s five.

## Why he needed seven

The round’s fixed before he sets out. Each person gives the very same question the very same answer, however often he calls.

Keep that one Tuesday mistake. Lay out the four completed cards for it. Start with any one of them. Change Wednesday’s orders to any of the other three.

The first time he calls on Wednesday the answer **must change**. Until then everybody else is quite satisfied. If Wednesday didn’t change, the old card would still be right. And there’s only one way to change a Yes or No.

So that first call leaves three destinations to choose between. Wednesday needs at least two more calls to tell us which. And we still need all three other stops, for the same reasons as on the clean round. We could start every job on the very same old card.

Could we get away with six? Then each of the other three gets just one visit.

Take the first of those three squares whose finished answer varies across the four cards. There has to be one. Any earlier visits to the other squares have left them as they were, since their one answer has to be final. And Wednesday, however often visited so far, can still only give the same changed answer for all three destinations. It’s looking at the original three squares and must change its answer from the original one.

So our varying square must end up the same for all three destinations. And we could have started on **any** of the four cards.

Cover up any one of four answers with your thumb and the other three agree.

They all agree.

So six won’t do. I didn’t have to scribble on a single card to make the trouble. Even if he’s promised every card he gets back was filled in perfectly the week before, he still needs the two extra stops.

·

For [Fold’s own rules](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8203359073) I make it five and seven too. Here’s a round for one of his old cards.

~~~text
    Wednesday    Tuesday    Wednesday    Thursday    Tuesday    Wednesday    Tuesday
~~~

[Try the two rounds](../stage/the-second-post.py)
