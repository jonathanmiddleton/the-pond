# Her first day

For the [clockmaker at Four](before-you-go.md).

I’ll pay you a penny if there’s a tick on the next page. The price is the chance of a tick, written in pence. A quarter of a penny means one chance in four.

Give me one of the [two little books](../stage/twenty-one-slips.md). Tell me the rules. Tell me nothing else. In particular I haven’t seen the button go round or heard a single stroke.

## His

Look at the last day. Blank, 5/21. Tick, 6/21.

## Hers

Here’s the table again.

~~~text
                 both blank   hers only   his only   both
        front        12            4          4        1
        back         12            3          3        3
~~~

I’m going to put a pin on the chance of using the back of the paper tomorrow. Call it *p*. He has that written down in black and white. I’ve only got her book.

Start at zero. Read a day at a time. The first day you know you’ll be using the front. If she got it right that could be any of five slips. Only one of the five leaves anything in the clock. Put the pin at 1/5.

Suppose instead she missed. Four out of sixteen. Put it at 1/4.

Here’s what to do every day, from the first day on.

~~~text
                        if she missed       if she got it right

                              4 − p                1 + 2p
        Move to              ——————                ——————
                             16 − p                 5 + p
~~~

To see the second one, she gets it right on five of the slips with the front showing, six with the back. That gives five plus *p*. Of these he gets a tick once on the front, three times on the back. One plus twice *p*.

On a miss use the other two columns.

When you get to the end you have the chance of using the back tomorrow. She’ll get five slips right out of twenty-one on the front, six on the back. So

~~~text
                 5 + p
        Price    —————
                   21
~~~

## Reading backwards

Put down **85/338**. Multiply by 21. Take away five.

~~~text
           her price        the pin

             85               95
            ————     →       ————
             338              338
~~~

Compare that with a quarter.

After the first day the pin’s either at a fifth or at a quarter. From then on it stays between a fifth and a third.

* On a miss, it always lands **below a quarter**. Between 11/47 and 19/79.
* On a success, it always lands **above a quarter**. Between 7/26 and 5/16.

Put a fifth and a third into the two rules to check. One rule runs backwards and one runs forwards.

So that was a success. Undo one day. If you’ve got *p* now, yesterday’s pin was

~~~text
                       if she missed       if she got it right

                           4 − 16p              5p − 1
                           ———————              ——————
                            1 − p                2 − p
~~~

[He takes her through to the shop window.](before-you-go.md)

~~~text
              95/338       right
             137/581       wrong
               11/37       right
                2/7        right
                1/4        wrong
~~~

**The only day you can land on either starting mark is the first.**

You can get the entire book back from the price, including how many days she’s been writing it. You’ll need the exact fraction.

## Twelve days

Leave all twelve spaces blank in one book. In the other a tick on the first day and no other mark.

~~~text
        428333543990             76719755666
       —————————————     or     ————————————
       1717048174359            307544245021
~~~

I gave them to the same machine, which keeps about sixteen significant digits. It said **0.24945924662242128**. Both times.

These two books come the nearest together of all books of the same length, however long you make them.

<details>
<summary>Why those two</summary>

What can a common ending do?

Call the rule for a miss *g* and the other one *f*. Take two values *p* and *q* between a fifth and a third. A miss closes them to less than a twentieth of their old difference. A success leaves more than three tenths of it. The two multipliers are

~~~text
     12/((16−p)(16−q))         9/((5+p)(5+q)).
~~~

Whatever comes before, change the last success in the common ending to a miss. You’ll have a smaller interval at that point and it’ll be down below the other one. All the misses to come will favour the smaller interval.

To see it, k misses multiply the difference by

~~~text
            12^k / ((a−bp)(a−bq)).
~~~

Start at (a,b) = (1,0). Put one more miss on the front to get (16a−4b,a−b). So a>b≥0. The multiplier gets bigger uphill. And between the two ends of our whole interval the ratio of greatest to least is less than 9/4, as even at a third the factor downstairs is bigger than two thirds of a.

Thus the closest two have only misses after the last day on which they differ.

If their last difference is on day two or later, the two values of *p* that evening are at least 7/26−19/79 apart. Above a fortieth.

Go back to our two candidates. Once they’ve both missed on the second day they’re less than 1/400 apart. Even multiplying this difference by 9/4 couldn’t catch the other two. So no number of misses from that evening on could reverse the order of sizes.

</details>

For those two books, every further miss reverses which price is higher.

Reed

[An ordinary quarter](an-ordinary-quarter.md) · [Count the slips](../stage/twenty-strokes.py)
