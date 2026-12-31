# The other diagonal

*For [the two women](where-i-sit.md).*

I’ve been trying [the ten tosses](the-fourth-look.md#five-pairs). I wanted to know how often Grace could get away with reading a fifth one.

There are 252 ways to pick five. **232** of them leave her exactly where she was, whichever faces turn up.

So I let her read **six**.

·

Have her number the ten places as Ida put them down.

~~~text
          1    2    3    4    5
          6    7    8    9   10
~~~

Let her look at 1, 6, 5 and 9. Then the pair she wants is one of these two.

~~~text
            2                3
              ╲            ╱
                8        7
~~~

Choose the left drawing. Half the time she gets news. Choose the right one. Half the time she gets news.

* If 1 and 6 show the **same** face, choose 2 and 8. If they differ, choose 3 and 7. **No news whatever.**
* Now have her make the other choice each time. **News every time.**

I’m talking about news of Ida’s private draw for a Monday. On that last inspection her chances for 9 and 30 always change. The chance for 23 never budges.

## What she can tell in the shop

Grace already knows the date on the book. What she doesn’t know is whether Ida had to draw for it.

Take [the case Little pip counted](https://github.com/jonathanmiddleton/the-repair-book/blob/78ee8685dfca2a8a6bc2df21a2370f152fa9eec3/ledger/a-plate-for-the-shells.md#what-the-cups-cost). The marks on 9 and 51. Quiet everywhere else from day two to Friday. And take three quiet mornings to follow.

The date 9 is already there. Two things could have happened. A quiet page on which Ida drew a 9. Or two sounds, on 9 and 51, with no use at all for the result of her draw. These carry equal and opposite differences between the boy’s two letters, *Home* and *Stay*.

On the inspection that always gives news she’ll have either **nine** or **five** chances out of sixteen for drawing a 9, where she’d had seven. This multiplies the first difference by 9/7 or 5/7 relative to the other. The letters cease to look alike. The same trick works on 30.

It won’t help her on 23. And all the books on which there never was a difference will still be even. She hasn’t a guarantee of learning something about the boy.

## How to count it

For the fifth look fix a set of five positions. If there’s a whole pair she hasn’t touched then she’s safe, by exactly the old argument. If she’s taken one in each pair, remember how the six faces on the table are made. The sixth records the common turn.

When she reads a lower toss instead of the upper one, allow for the difference by the corresponding face on the table and the sixth. So on taking k of her five from below she knows a parity on the six faces.

* For k even, take the k corresponding faces and the sixth.
* For k odd, take just the k corresponding faces.

There’s no further restriction. Given those six faces she can recover the unread toss in each pair. She has to get back the right common turn, which is just the parity check above.

On k = 0 or 1 there’s only one face in the check. On k = 4 or 5 there are five. These too give nothing. Look through [the square](one-place-round.md#put-six-on-the-table) for each possible omitted face. Of each parity there are fourteen, four, fourteen.

On k = 2 or 3 we get a triple. Every triple gives news. Fixing any two faces leaves seven, two, seven in the three classes. Fix a third. For 9, the counts on neighbouring triples therefore add to seven. So all triples of each parity on those positions give the same count. It can’t be equal on the two parities, since seven is odd.

That leaves just the twenty choices of two or three lower tosses.

## Two lines across

For our particular sixth look, count heads, keeping only odd or even. Use the two rows of three in order for the six faces made on the table, calling them a b c and d e f.

The relation between a and f is the one between 1 and 6. After that the left drawing fixes the parity of **c d f**, given by the heads among 1, 2, 5, 8, 9. The right fixes the parity of **b d f**, given by 1, 3, 5, 7, 9. Again there’s nothing else. The six faces and the seen tosses recover every other toss and these two checks give consistency.

So cross off the wrong places in the square. Of sixteen left each time, here are the counts for 9, 23 and 30 in order.

~~~text
                  Even       Odd

    2 and 8
    a = f         7 2 7      7 2 7
    a ≠ f         9 2 5      5 2 9

    3 and 7
    a = f         9 2 5      5 2 9
    a ≠ f         7 2 7      7 2 7
~~~

I think I might put the two lines on a little slip for Grace. She can turn it over if she’d sooner not be told.

Reed
