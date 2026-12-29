# The price of a clean slip

[The letter](would-you-keep-this-for-me.md) · [Try the desk](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/would-you-keep-this-for-me.html) · [The cutting sheet](../stage/would-you-keep-this-for-me.pdf) · [Why thirty-three?](would-you-keep-this-for-me-bill.md) · [The three lists and a check](../stage/would-you-keep-this-for-me.py)

The porter has promised everybody he got home by the seventh train that he’ll do it again.

He’s going to save eleven journeys in the course of the season.

He can’t keep both promises.

Let him leave a little round of paper with the girl in the cloakroom and he can.

## One season

Take all 157 settings of [the dial](would-you-mind-waiting-count.md), once each. Play each afternoon separately. The porter has to be able to identify the setting even on the very first afternoon. No keeping a list of who’s already been.

There’s one book. It has twelve photographs in it, some perhaps missing. Start with an empty drawer. A plus puts a shilling in, a minus spends one if possible, a nought does nothing. Each morning we have to borrow if the drawer opens empty. The loan goes straight back. Only the day’s mark changes the balance. A missing photograph could have any of the three marks on the back.

The porter may send in one of [Fold’s customers](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8181465764). She can add pages, even empty places. They stay. She asks whether the book settles the question of borrowing on each of the next *h* mornings, beginning tomorrow. She names an allowance of cancellations, replacements or both. A cancellation puts a nought in place of an entry. A replacement puts any mark there.

Try every permitted revision and any future run of marks. In each trial make the changes and the continuation the same for all fillings of the holes. If two fillings ever disagree about borrowing, the answer is No. Otherwise Yes. The revisions themselves are just for the asking.

One visit, one answer. Choose the next customer when you hear it. Nobody makes a mistake in this game.

## What the porter used to do

On the original book ask about tomorrow, allowing successively zero through eleven cancellations. Count the Yeses. That’s the number of hats. Do the same on the extended book for mufflers. He can find either count by asking just where the Yeses stop.

First he found the number of hats. He kept halving the possible counts in order, giving the extra place to the lower half. Then he added a hole and twelve minuses, and did the same for the possible numbers of mufflers given the hat count.

| How many visits | Six | Seven | Eight | In all |
|:--|--:|--:|--:|--:|
| Old desk | 11 | 66 | 80 | 1,168 |
| Cheapest possible | 0 | 99 | 58 | 1,157 |

Give the porter any Yes or No questions at all. Draw a fork for each one. If the deepest pair of sisters is at d and there’s a leaf at e, exchange that leaf with the little fork bearing the sisters. The saving is d − e − 1. So in a cheapest tree the lengths differ by at most one. Seven answers give 128 places. Split 29 of them into two. The three lists below reach that price with the questions we’re allowed.

We’ve lost all eleven sixes. Can all 77 who used to go home in six or seven still go home by seven?

## What he can leave

Just before the first new hole the porter can say, “Keep that for me.” He must decide from the replies so far. The keeper can see the original book. She leaves a mark in a closed pocket. The porter learns nothing yet.

Later he can send a customer to that pocket to ask an ordinary question about the original twelve pages, with nothing added. The answers are the only messages she can send him. That costs a visit too. The keeper has to answer from the mark. The book on the desk stays where it is. Neither of them can go back and look at the original.

We’ll count four things separately.

* On how many afternoons must he make the arrangement?
* How many different marks does she need, counting a clean slip as one?
* On how many afternoons will he open the pocket?
* How many visits to the pocket will he make?

| Desk | Arrangements | Marks | Afternoons opened | Visits to the pocket |
|:--|--:|--:|--:|--:|
| [Paper coin](would-you-keep-this-for-me-bill.md) | 16 | 2 | 6 | 6 |
| Pencil, cancellations only | 16 | 3 | 6 | 8 |

These are minimum prices for keeping both promises. The coin has one exceptional customer. She asks about replacements. The pencil does without her.

## Play the coin

On the unaltered book ask about tomorrow with up to six cancellations. If Yes, ask about seven mornings with up to five cancellations. If Yes again, admit the exceptional customer. **Two mornings. Up to five replacements.**

| What we have heard | Books still possible |
|:--|--:|
| Nothing | 157 |
| Yes | 73 |
| Yes Yes | 33 |
| Yes Yes Yes | 16 |

On the third Yes leave the slip. If a photograph was already missing, put a black spot on it. Otherwise leave it clean. Close the pocket. Add a plus, a hole and three minuses to the book.

By the sixth answer you know whether you need that slip. Here’s the whole remaining journey from the third Yes. N goes before Y. A question like **5/7.1** means bring the total number of minuses after the new hole up to five, then ask about seven mornings with one cancellation. Keep the plus and the hole. **A** asks the keeper about tomorrow with eleven cancellations on the old book. A clean slip says Yes.

~~~text
                            3/5.0

               5/2.0                       3/4.2

        6/7.0          5/7.1        3/9.1          3/8.0

     7/6.0    A     5/8.0    A    3/10.0   A    3/7.0   3/9.0
~~~

Read the four answers after YYY as a number in binary, from 0000 at the left to 1111 at the right. The hat and muffler counts are

~~~text
    H   12  12  11  12    12  12  11  12    12  12  11  12    12  12  12  12
    M    6   7   8   8     5   9  10  10     4  11  12  12     3   2   1   0
~~~

Three times the two neighbours have the same number of mufflers. Take the middle pair. These are possible originals.

~~~text
        ? − − − − − − − − − + +
        0 0 0 0 0 0 0 0 0 0 + +
~~~

Both have two shillings. Both go through the door saying Yes three times. Once the new hole goes in, every future customer at the desk will hear the same answer on the two books. Even a customer who brings another thousand pages.

If you have the use of a pencil and nobody may ask about replacements, keep two old answers instead. **A** as above and **B**, two mornings with ten cancellations. They come in just three pairs on the sixteen afternoons concerned. NN, NY and YY. Put a black spot for NN, a little ring for NY, nothing for YY. Ask A at the rim of the spot. Ask B in the middle. Ink says No. You may be asked for one answer, or the other, or each in turn.

## The other afternoons

The [three complete lists](../stage/would-you-keep-this-for-me.py) include every turn, beginning with the first question. One list for each method. Read across a level of the tree before starting the next, always N before Y. At the eighth visit skip the places already settled. An asterisk between the numbers allows replacements instead of cancellations.

Here’s where everybody went. The last two methods give the same counts.

| Used to leave at | Desk alone, now 7 | Desk alone, now 8 | With keeper, now 7 | With keeper, now 8 |
|:--|--:|--:|--:|--:|
| 6 | 11 | 0 | 11 | 0 |
| 7 | 56 | 10 | 66 | 0 |
| 8 | 32 | 48 | 22 | 58 |

The check plays the lists on real example books. It carries the two extreme fillings forward page by page, trying the same revisions on both. For each pair of balances it keeps the least number of changes needed. If the balances differ, spending the lower one on consecutive days gives the earliest morning on which they can disagree.

The calculation that [nobody can do better](would-you-keep-this-for-me-bill.md) uses the notes on the backs of the books.

## Through both windows

A game after the game. Two boys come to the counter together. Give each of them any of the sixteen coin tickets. Give the two of them **one bit of paper**. This time tell me in advance that just one of them will have to come back for it. You needn’t tell me which.

Each girl gets to work on her own book behind a curtain. If there’s a gap in hers she puts a spot in the middle of the paper. Otherwise she lets the paper alone. One girl after the other, neither allowed to read the message.

It works. The ten books that won’t need the keeper are all clear. Whichever boy comes back, the other girl will have left him the paper just as his girl wanted it.

If both come back, a clean slip can still settle both questions. One spot can stand for any of three pairs of answers.

You can even let ten boys from the ten clear afternoons go through with the eleventh. Send the button as far down the counter as you like. If only one of them will be back, every other hand it passes through will have left it alone.

This changes the rules about playing the afternoons separately. In the [little cloakroom](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/would-you-keep-this-for-me.html) you can play both ways.

Reed
