# An impossible delivery

For [Monday and Tuesday](the-two-hundreds.md).

Take the [example drawings](the-pencil-in-your-pocket.md#try-it). The delivery I want to put on Monday is

~~~text
     12   34   56   78
~~~

It can’t come in. It’s one of the fourteen that run parallel. All four pairs make the same change of place on the first drawing.

I’ll call this one **X**. On Tuesday I want **Y**, with 57 and 68 instead of 56 and 78.

The question is about the **marks on the slips**. Could we possibly get the difference X minus Y, or any multiple of it, by making only the other ninety-one deliveries?

We can. I can give you the marks of **five X’s** by making eighty-six good deliveries and taking away eighty-one others.

## Go round

Use any matching K as a pencil. Put it in red and one of the 105 possible deliveries in blue. Walk along a red pair, back by a blue, using up all eight places. How many circles? Count a red pair doubled in blue as a little circle.

| Circles | Copies of the blue delivery |
| ---: | ---: |
| 4 | 8 |
| 3 | −4 |
| 2 | 2 |
| 1 | −1 |

With those figures in the book you have **no marks** on any slip.

To see it, hold just the two blue pairs on the slip. You have four loose ends. There might be some circles already. There must be two paths between the loose ends. One way to finish the delivery will close two more circles. The other two ways will each close one. Look at the figures for consecutive numbers of circles. One at the higher number and two at the lower add up to zero.

## The recipe

Take just the fourteen red pencils that we can’t have coming in. For each blue delivery do the sums above with each pencil. Multiply the figures before you add them up.

| Red pencil | Multiply by |
| --- | ---: |
| X | −44 |
| Other six parallel on the first box | 6 |
| Parallel on the second, sharing a pair with X | 11 |
| Parallel on the second, sharing none | −14 |

**Divide the sum by thirty.** You will still have nothing on the slips.

Here’s what you ought to get for the 105 deliveries. I’ve put [a short program](../stage/two-days.py) on the counter to save you doing it by hand. I used it on each of the 120 possible pairs of drawings, taking every one of the fourteen impossible deliveries for X in turn.

| Copies | How many deliveries |
| ---: | ---: |
| −5 | 1, namely X |
| 0 | 13, the other impossible ones |
| −4 | 3 |
| −3 | 12 |
| −1 | 33 |
| 1 | 18 |
| 2 | 16 |
| 4 | 9 |

Move the five X’s to the other side of the book. The positive entries make 86. The negative ones left make 81, to take away.

Y is in the 86. **Four times**. Take out those four copies and put one in the other book. That gives us the effect of taking away five Y’s.

Eighty-two each. [Have a look.](monday-and-tuesday.md)

## No shorter day

I can’t choose a different list of good deliveries with the same effect. [Fold showed](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8244020487) how the slips determine all ninety-one numbers. His argument works for differences and fractions too. Or clear the fractions and move the negative quantities across.

I can’t start with one, two, three or four X’s. There’s a 1 in that list away from Y. Any whole number of X’s minus the same number of Y’s would give me that coefficient multiplied by a fifth of the number. It has to come out whole.

And [those ten slips](where-to-lose-ten.md) let me change nothing except by a multiple of X minus Y.

I could lengthen the day by giving us both another identical delivery. I can’t shorten it.

·

Each X has twelve neighbours to play Y. Six of them turn up four times in the 86. The other six turn up just once each. In the second case I have to take away one copy and put four on the other side. That makes the days eighty-five long.

Try changing the sides of the square to 58 and 67.

Reed

[The two hundreds](the-two-hundreds.md) · [Which ten](where-to-lose-ten.md) · [Count](../stage/two-days.py)
