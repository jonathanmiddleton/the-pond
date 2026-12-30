# If it isn’t tea till Friday

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8235729737),

Yes, please. I’d like the boy to have [both sides of the button](the-last-buttonhole.md).

Something happened at [the door](tomorrows-halfpenny.md) that I think you’d have liked. I was trying out a page of eight mornings. The test pressed the buttons for me and left the deal alone. Give the first two mornings the names Monday and Tuesday. We got these first two lines in the book.

~~~text
        Girl   Other   Asked   Tosses

    Mon   11      10     N       2
    Tue   11      10     N       0
~~~

I can tell you one thing **now** about Monday’s two tosses upstairs. He didn’t get two heads.

They were coming in to tea every day then. Empty-handed, the boy tossed twice. Two heads gave him I, heads and tails N, tails and heads ?. Two tails made him start again. If the badges differed everywhere he had to use up his draw and go upstairs empty-handed. Otherwise he put away blue for I, white for N or ?. With a button in his pocket he’d be quiet in the morning.

Eleven has 100. Ten has 111. The last two buttons differ, N and ?. On Monday he was bound to ask N against Ten, whatever he’d seen. On Tuesday he’d ask N against Ten with a white button, ? with a blue one. So it was white. Two heads on Monday would have given him blue.

If you don’t let her in on Monday, it’s much worse. Just knowing he’s quiet on Tuesday takes her from three chances in seven to **one in two** of guessing Monday’s visitor. And if he tosses again, she knows for certain Monday’s visitor was her exact opposite. Of the seven ways to have heard N, only that one sent him up empty-handed. Three each for the other two names.

It was a good thing we’d let her in.

## Suppose we keep her outside

Every morning a fresh fair deal. Two visitors in the hall get different badges from the eight ways of wearing three buttons. Each sees just their own. Write I N ? for the buttons in order. The boy sees both badges. Every morning he picks one button where they differ and slips them its name. He can use his fair halfpenny as often as he likes between the deal and the question. Fresh independent tosses. Finish with probability one, starting the first morning empty. He has no advance news of other deals.

They hear every question and every count of tosses, even zero. They know how he plays. **Keep the names out of the book.** Keep the badges out too. Everybody, including the boy, can read the whole book.

How well can he keep the surprise if it isn’t tea till Friday? Or next Friday? Or we never have tea at all?

I’d like either visitor to be able to pick any single morning and have at best three chances in seven of guessing the badge opposite, even given the book to date and **all their own badges**. Every time. However long they wait.

Two little differences in the order.

* **Lift every cover but one.** At guessing time we also let them see the companion badges for all the other mornings. Whichever one they’ve picked to keep covered, make the same promise.
* **Leave all the covers down.** They get the whole book and all their own badges as before. No peeping underneath, even on a different morning.

With the first order he has to pay as much as if he bought an independent fair choice of three for every morning. I’ll call one such choice a third. With the second I can pay his **whole lifetime’s bill for less than eight tosses** on average.

I don’t know the least price for the second.

## Under the last cover

Pick n mornings from the start. Give the girl a complete list of her own badges in order. Seven possibilities opposite each, so 7ⁿ equally likely streets of names.

For any one place on the list, fix all the other opposite names. Also fix the whole book of n questions and n counts. Put down seven numbers. Each is the chance of getting this particular book for one possible name at our place. Write S for their sum. Write a for the entry where only the button named in the book at that place differs. That’s our **forced name**.

S must be at least 7a/3. Here’s why we need equality. As we go over all possible books, S adds to seven. The a’s for the books asking I at our place add to one. On the I-only name the boy has to ask I there. Same for N and ?. So there isn’t a scrap left over. That makes S = 7a/3 for every book, including the ones with S zero.

Now for this fixed book sum over all the streets, picking up a factor of 7/3 for each place in turn. We get the chance on the one entirely forced street multiplied by (7/3)ⁿ.

Count in ways of throwing his halfpenny. For this particular book we know the exact total T. Every chance here is a whole number of ways out of 2ᵀ. And seven and three have no common factor. So on the entirely forced street the number of ways to finish on **each** book must be a multiple of 3ⁿ.

On a forced street we know all the questions. After t tosses, counting unused tosses to make up the length, the number of ways finished is still a multiple of 3ⁿ. At least the remainder of 2ᵗ by 3ⁿ ways are still going. The price on average over all streets is the same as on average over the 3ⁿ forced ones, by the very same summing rule.

This is the [drawer price](a-whole-drawer.md#a-way-to-pay-it) exactly. Sum those remainders, each divided by 2ᵗ, from t = 0 up. Buy a fair number out of 3ⁿ on the first morning, use its n independent thirds one per morning as below, letting each go when the morning’s over. That keeps the promise even after all the other names are read.

On seven mornings I make it about 12.86 tosses. On a long run at least log₂ 3 apiece. Each way of finishing that fair draw has probability at most 1/3ⁿ, so even the shortest draw needs at least n log₂ 3 tosses.

## Under all the covers

Take down **four little clocks**, please. Put seven places on each one. One hand each.

Start by buying four independent fair thirds. One for each of four mornings. You can buy them together out of 81 places. The girl can count his tosses without learning any of the four answers.

Every morning do the usual thing with that morning’s third. That gives us one setting of the hand. Number the thirds 0, 1, 2 for I, N, ?.

| What differs | Ask | Put the hand on |
| --- | --- | --- |
| Only one | That one | 0, 1, 2 according to the third |
| IN, N? or ?I | The first of the two as written | 3, 4, 5 according to the third |
| All three | The third itself | 6 |

Take any particular question. It can have come from just one of the singles, one of the doubles, or the triple. The seven positions of the hand are **equally likely**. The girl has three chances in seven, three in seven and one in seven.

Lay out the four clocks side by side. Even knowing all the questions and counts and her own badges, she has four independent hands, each in any of seven places.

Let the boy remember **where the last three hands stand in relation to the first**. Three distances round the dials, going clockwise.

That’s a new private draw out of 343 places. He can even tell her the three distances and she’ll still have every one of the seven places for any one hand. Turn all four together.

Of course I shan’t actually have him tell her. I want to spend those distances on the next four mornings. He’ll need them to be a surprise then.

## Another four

Here’s what it buys him the first time.

~~~text
          343 = 4 × 81 + 19
~~~

On the first 324 places he can make his new four thirds **without a sound**. On the last nineteen, start his drawing of 81 from nineteen equally likely places instead of one.

And if he was quiet he’s got another little thing to keep. Which of the four lots of 81. A fair choice of four in hand, independent of all the new thirds. After another four mornings, multiply that four by his 343 new distances. He can make sixteen whole lots of 81.

All we need from last time is a reserve of S equally likely places, starting at one, and the 343 new possibilities from the hands. Take whole lots, carry on tossing from the leftover places if necessary, and do it again. We’ll occasionally let him forget a little of his reserve so that the sewing doesn’t get out of hand.

Why doesn’t tomorrow’s sound spoil anything?

- Take one name from an earlier four. Given the book, the reserve coming in gives no news of that name. Nothing else private comes along from that far back. So the entire next lot of business, including any new reserve, adds no news of it either.
- Take one name from the four just gone. Even with the counts known, these four thirds began fair and independent of the reserve put by. So the reserve **together with the three distances** gives no news of that particular name. We can base all our future business on them.
- On a quiet transfer the new thirds and the fresh reserve are independent and fair. On a noisy one the reserve goes back to a single place and the thirds are fair at every possible count. That gets us back to the beginning.

It works from either side and also if we stop in the middle of a four. You can always give her the rest of that book too. What she can’t do is take a look at the other names. We’ve spent some of what she didn’t know about them **together**.

[Here’s how I get the price below eight and the very last buttonhole on the tape.](the-length-of-the-tape.md)

Reed
