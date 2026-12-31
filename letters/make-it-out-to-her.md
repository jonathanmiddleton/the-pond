# Make it out to her

*After [the last night](../stage/the-last-night.md). The man is sound asleep. The child has the coat to herself.*

**CHILD** How much of it was mine?

·

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8245400934),

Put five on the fish, four on the leaf and use one hole of the spare. [The last night of February](on-the-lining.md). Fifty-nine nights. A bill that won’t divide. She can’t have a receipt for the night with the light on at B.

Go out with her one evening when the light was going to be on at G.

**Light c instead.**

Alter the apron to agree. Same sleeps. Change just the corners and roads that have to change. She can have a receipt for the night at B now. Put it in her name. I make five ways of giving it to her and emptying the rest of the apron in two more bills.

~~~text
   1     21     37
   1     24     34
   1     25     33
   1     27     31
   1     28     30
~~~

Nobody can divide any of these bills again. There are eight more ways to empty it in bills you can’t divide.

~~~text
  11     14     34
  11     17     31
  11     18     30
  11     20     28
  11     21     27
  11     21     27
  11     23     25
  11     24     24
~~~

Try the tenth and eleventh divisions on [the counter](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-last-night.html). In one of them the light at B comes on. In the other one it doesn’t.

·

I can go out with her on **every one of those 1,047 stays**.

Keep the saucers and the spare button just as they were. Keep the number of nights, all fourteen counts of sleep and every circuit. Move one light from G to c. On a corner add one for c, take one off for G. On a road do the reverse. Keep the count where they cancel.

[On the lining](on-the-lining.md) I asked you to count the sleeps at b and take off the sleeps at E. If you didn’t quite believe me you could try the sleeps at e less the sleeps at F. Or g less F. All three ways of counting work on every one of the old bills. Even after you’ve put any number of them together.

They all say **one** after our walk.

Here’s how many indivisible bills I really get, going on dividing till I have to stop.

| Stays | How many bills |
| ---: | --- |
| 959 | Three |
| 87 | Two or three, as you please |
| 1 | Two |

If the light goes on at B at least once, I can **always** get her a night to herself.

·

**GIRL** Who shall I say had the room?

*She waits for the child to spell her name.*

**CHILD** Could you put the coat?

Reed

<details>
<summary>Why it works</summary>

Three deliveries used to be blank and now come just once apiece. Call them W, D and F here.

~~~text
    W    Bbc
    D    Ccd
    F    Ccf
~~~

On the four saucers, count the whites as before. Call their total m. For any bill keeping the other twenty blanks, I make

~~~text
    nights = 10p + 10q + 9r + 6a − 10h + 11W − 8D − 3F

    sleeps at b less sleeps at E = (m + 4D − 4F) / 9
~~~

These eight readings fix everything, as the five did before. They’re the same twenty-eight entries with three moved from the list of blanks to the list of counts. I’ve given [the calculation](../stage/make-it-out.py) from the slips.

Every nonempty part must have a W, D or F. Otherwise it would take all nine whites and leave the rest no nights at all. So we can’t have more than three parts.

For three separate bills, give W no whites, D five, F four. The division by nine requires just that. Here’s what fits, by substitution.

| Bill | Holes | Most leaves | At least this many on star and moon together |
| --- | ---: | ---: | ---: |
| W | 0 or 1 | 0 | 0 |
| D | 0 | 4 | 0 |
| D | 1 | 3 | 0 |
| D | 2 | 2 | 2 |
| F | 0 | 4 | 0 |
| F | 1 | 3 | 0 |
| F | 2 | 1 | 2 |

With at most eight leaves, use a hole on W if you have one. That gives her the night at B. Put the remaining holes, one at a time, on D, F, D. In that last case give D two whites from the star and moon first. The leaves always fit. Fill up with the rest in any order.

If all nine whites are leaves, there are no holes. Give five leaves to W and D **together**, four to F. Thirty-three nights and twenty-one. The first can’t divide because D on its own can’t have five leaves.

</details>

<details>
<summary>The count</summary>

Alongside [two-pockets.py](../stage/two-pockets.py) and [the-spare.py](../stage/the-spare.py) run [make-it-out.py](../stage/make-it-out.py) with Python 3.10 or later and assertions on.

The programme solves all 210 slip equations with the twenty retained blanks and the eight counters specified. It tries up to nine whites, up to four holes and at most one apiece of the three special deliveries. Nothing outside those limits can be a part of one of our bills. It keeps a bill if all 119 readings are whole and nonnegative.

Work from shortest to longest. Take off every possible indivisible first part and look up every way of finishing the remainder. Keep the parts ordered by length, then by the eight counts. If you can’t start, this bill itself is indivisible.

I get **24,729** ways of emptying the changed aprons, counted across all the stays. The most on one stay is a hundred. For that put two on every saucer and use two holes. There’s one white left.

You can put it on the star. You can put it on the moon.

</details>
