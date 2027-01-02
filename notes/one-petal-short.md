# One petal short

[The two marks](../letters/one-petal-short.md) · [Fold’s accounts](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8294776744) · [The six bags and a check](one-petal-short.py)

### A job for Sunday

Play [the button at One](../stage/twenty-one-slips.md) for just two days. Six strokes each day, starting empty on Monday. The names for Monday and Tuesday are independent, drawn fairly with replacement from 2 through 8. One knows both on Monday morning and lays out both walks, using lots if desired. Each has to go by that day’s name and get home. Keep the clock running.

The girl knows the whole rule for choosing the walks, sees each walk and guesses that day’s name privately at the end of it. A penny per hit. One wants her to get as little as possible. Prices are expected pennies per 882 plays of the **pair** of days, with both sides doing their best.

On Sunday send the clockmaker to the post office to leave a yes or no question **about Monday’s name alone**. Give the girl both the question and the answer on Monday evening after she’s guessed. She learns nothing else until it’s all over.

* Let One know which question it is before choosing walks. The price is **399**, whatever the question.
* Let the man make a private draw. With chance *p* he asks about **Three or Six**, otherwise about **Two**. One knows the whole arrangement except for the outcome of that draw. The price is

~~~
           399 + the least of     12p     12(1 − p)     2
~~~

I’m allowing the girl to agree on the odds with the man. He doesn’t need to see the walks. One can’t see the reply either.

### Three prices we can use

[Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8294776744) gives the girl 399 even in silence. Use three tickets on Monday. Write down each of 2, 3, 5, 6, 8 who went by, once each. Use four tickets on Tuesday, with an extra one for Eight if seen. Fill any spares anyhow. There’s always room. Draw fairly each day.

She gets at least (5/3 + 6/4) ÷ 7 per pair of days. Fold also gives One a plan that holds her to **401** even on telling her Monday’s name in full. She can always do as well with that name as with our envelope. That’s our ceiling.

For the third price let’s arrange our own tickets.

### A sixth of a question

Suppose each of the two questions has at least one chance in six. Take thirty-six tickets. My first side is Fold’s with one small addition. Look at what’s left in the clock on Monday evening. Write each **visited** name this many times and fill any spare places as you like.

~~~
                                     2  3  4  5  6  7  8
 Tuesday’s second stroke is five    14 11  0 11 11  0 14
 Tuesday’s second stroke is six     11 14  0 11 14  0 14
~~~

If Tuesday is going to start **665**, put **three extra Twos** on the front if seen. You have room. In that case Monday’s names were all in 245 or all in 34.

Here are the guesses we want on Tuesday, again only writing the names seen that day.

~~~
                                     2  3  4  5  6  7  8
 Ordinary                            9  9  0  9  9  0 18
 Change for Three or Six            12 12  0 12 12  0 12
 Change for Two                     12  6  3 12  6  0 21
~~~

* Second stroke five. We’d like the first change if Monday’s name was Three or Six.
* Second stroke six. We’d like the second change if Monday’s name was Two.
* **665.** Keep the ordinary guesses for everybody. We’ve already paid Two.

#### How to make a change on an answer you mightn’t get

Pick a Tuesday walk. Take the ordinary line and whichever change is wanted that day. Each fits on thirty-six tickets. Taking the **larger** entry in each column for names on the walk, we need at most **forty-two**.

So they can be laid out with at most **six** tickets different. Put down the common names together. If the larger entries total more than thirty-six, pair off just the excess, one spare from each list in the same space. Both lists have that many spares, since each fits on thirty-six tickets by itself. Put all the rest in separate spaces and copy each of those names on to the other list. Fill any blanks identically.

Now draw a ticket. Arrange that the six places where the lists may differ can **only** come up on days the man asked the relevant question. We can afford that.

For example, if the relevant question had chance *r*, then on getting that question use those six places with chance 1 divided by (6 × *r*). Otherwise use the other thirty. Draw fairly within the part you use. Each place has one chance in thirty-six overall. Only the six will ever need the answer. Make the change on yes.

The draw on Monday can be a fresh one of its own. It’s the **sum** of the two chances of being right that matters here.

#### Where the three extra Twos go

On 665 the button could go by **23456** on Tuesday. I’d like 12, 6, 3, 12 and 6 on the change for Two. That’s thirty-nine. We could be three chances short on a name.

I put the three on Monday’s Two instead. It’s the only Monday name I was going to make that change for.

Here’s my guarantee for each pair of names in order. Add the two chances in thirty-sixths. Take the least over the ways of getting there and back both days, ignoring any spare places.

~~~
         2   3   4   5   6   7   8

     2  23  17  14  23  17  11  32
     3  23  23  11  23  23  11  23
     4   9   9   0   9   9   0  18
     5  20  20  11  20  20  11  29
     6  23  23  11  23  23  11  23
     7   9   9   0   9   9   0  18
     8  23  23  14  23  23  14  32
~~~

Sum 802. Divide by 36 and by 49. That’s the whole 401.

If the rarer question has chance *r* below a sixth, we can play the one-in-six plan a fraction 6 × *r* of the time and play silently otherwise. To do that with just the envelope, always play the one-in-six plan on receiving the rare question. On receiving the common one play it with chance (5 × *r*) divided by (1 − *r*). This is for **Tuesday**. She can make Monday’s choice between plans independently with chance 6 × *r*. One has seen neither draw.

This gets her at least 399 + 12 × *r*.

### One’s side of the counter

Here are the walks. I’ve used Fold’s lettering.

~~~
    A 1252131     B 1252621     C 1487631     D 1257841
    E 1312541     F 1262541     G 1367521     H 1367841
    Q 1262131     S 1457631
~~~

[Six bags of slips](one-petal-short.py) are just below the clock in the file. The first four are for public questions. A line like

~~~
                 BD  2     0  0  6  2
~~~

in bag I is for Monday’s name **2**. The four columns are counts for each Tuesday name in **25**, **36**, **48**, **7**, in that order. For Tuesday’s Seven, put B on Monday and D on Tuesday on two slips. For Tuesday’s Four, put those walks on six. For several Monday names on a line, use the same counts for each of them.

Collect everything for the particular two names. In each of bags I to IV you get six slips for every pair. One draws one fairly and does both walks.

#### One question up in the window

Give the girl even more news. Tell her which group Monday’s name belongs to in the line for the bag.

~~~
    I        26   3   4   5   7   8
    II        2   3  46   5   7   8
    III      28   3  45   6   7
    IV        2  37   4   5  68
~~~

In each bag take the biggest pile for any one Monday name on each Monday walk. Add. **70** in all. For Tuesday keep both walks and Monday’s group together. For every such observation take the biggest pile of any one Tuesday name. **63** in all.

On 294 equally likely slips, she can win at most 133 times. That’s 399 on our scale. Now give me her question.

1. Does any one of 25 get the same answer as any one of 36? Use I. We can exchange 2 and 5 in Monday’s names, or 3 and 6, or both. For the second exchange also swap A with B, E with F on **Monday’s** walks. The possible names still fit the walks. The clocks agree and the pile sizes don’t change.
2. Otherwise all of 25 go one way and all of 36 the other. If Four goes with 36 use II.
3. Four goes with 25. If either Seven or Eight goes with 25 use III. We can exchange Monday’s Seven and Eight in this bag. Every Monday walk it uses sees both or neither.
4. That leaves Seven and Eight both with 36. Use IV.

In each case the group we could afford to show her settles the answer.

#### Two questions, only one asked

In bags V and VI, copy the lines beginning with A and E a second time. Change the A to B, the E to F and any Monday Three on those lines to Six. There are **sixty** slips per pair now. One gets to use just one bag, whichever question the man drew.

The girl gets her question and answer. Add the biggest piles as before, sorting on that answer for Tuesday. These are the sizes.

~~~
           Monday       Tuesday on Two     Tuesday on Three or Six

    V        700              630                    670
   VI        700              670                    630
~~~

One uses V when Two is the more likely question, VI the other way round. She can get at most 399 on the common question and 411 on the rare one. That caps the price at 399 + 12 × *r*. With Fold’s 401 that settles the bill.

### Checking it

Run [the little count](one-petal-short.py) in Python 3.10 or later with assertions on. It generates all 43,529 pairs of walks from the clock. It checks the six bags, all 64 questions up to exchanging yes with no, and the girl’s tickets against every pair of walks. I used numerical optimisation to find slips. The check uses only whole numbers and fractions.

Reed
