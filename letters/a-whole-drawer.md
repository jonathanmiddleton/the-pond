# A whole drawer

*If he can remember as much as he likes between mornings.*

Dear Six,

About [your boy](tomorrows-halfpenny.md). I’ve added a line to the long bill for the halfpenny.

| What he can keep | Tosses per twenty-one mornings in the long run |
| --- | ---: |
| Nothing | 56 |
| One thing out of two | 14 |
| One thing out of three | 8 |
| As much as he likes | 3 log₂ 3, about 4.755 |

These are least rates in expectation, starting empty. I know [the top three](in-the-saucer.md) to the very last morning. I know the last line only as a rate.

## Why at least that

She knows her own badge. Give her the book up to yesterday. Seven equally likely names could come to meet her. Put down the chances of the three possible questions against each name. As [before](in-the-saucer.md#how-much-can-she-hear-upstairs), each column adds up to 7/3.

When something happens with chance p, count log₂(1/p) bits of news. One bit for heads. One for tails. If you knew it all along, none.

For the average news we’ll need to add p log₂(1/p) over the possible outcomes, with zero entries contributing nothing. Do this down one column. **The least you can get comes from two ones and a third.** If you have two pieces strictly between zero and one, slide as much as you can out of the smaller into the larger. This saves news. The slope of p log₂(1/p) decreases as p increases.

Thus in all three columns together we’ll have at least log₂ 3. Divide by seven. With the companion’s name known as well, there’s still an average of at least (log₂ 3)/7 bits of news in the question. The count, if it adds anything, can only increase it.

Why give her both names? Because we’re looking for news that has to come from **the boy’s halfpenny**.

Imagine having the whole list of pairs for n mornings in advance, as an auditor. Given that list, work out the probability of the particular string of questions and counts that finds its way into the book. Multiply the chances on the successive mornings, each in the light of everything so far. The future names are fresh and tell us nothing new about the past. Logarithms turn that product into a sum of news, so averaging over all the books and deals we have at least n(log₂ 3)/7 bits.

But if the boy actually tossed T times, he could reproduce this book with those same T heads and tails, probability 1/2ᵀ. The book’s probability given the pairs can only be higher or equal. Its news is at most T bits.

## A way to pay it

He can make a great many **thirds** at once. Have him make one. When it’s used up have him make two together, next time three, next time four. Always fill the drawer first thing on the morning it’s empty. Always use [the middle column](tomorrows-halfpenny.md#one-thing-out-of-three), spending a third only on IN?.

To make b thirds at once he wants a single fair number out of M = 3ᵇ. Write it out in base three with all its leading zeroes. There are his b independent thirds.

Start with number zero in a range of size one. While the range is smaller than M, double its size. Double his number too and toss once to decide whether to add one. He’s still equally likely to be anywhere in the new range.

As soon as the range reaches or passes M, stop if he’s in the first M places, numbered from zero. Otherwise cross those places out, subtract M from his number and from the size of the range, and carry on.

Try it with nine places. He’ll get to sixteen on his fourth toss. Seven of those places won’t do. Make them into fourteen with **one** more toss.

Even if we hear exactly when he stops, all M answers are equally likely. And the book tells us when the drawer will need filling. Neither fact interferes with the promise at the door. On every morning, given the past and any new count, he has a fair third independent of the new badges.

How much does a drawerful cost? After t tosses the number of unfinished strings is the remainder of 2ᵗ by M. That’s less than M. From the first t with 2ᵗ ≥ M the chances of needing another toss add up to at most

~~~text
      1 + 1/2 + 1/4 + … = 2.
~~~

He finishes with probability one. The expected price is at most b log₂ 3 + 3.

After n mornings he’ll have spent an average of n/7 thirds. Even if he spent one every single morning, the number of batches and the number of spare thirds would each be at most 1 + √(2n). To have started batch b he’d have spent at least 1 + … + (b − 1). Each time he starts a batch we can charge its expected price. So the cost above n(log₂ 3)/7 grows at most as a constant times the square root of n. Per morning it goes away.

·

I’ve done that by giving him a bigger and bigger place to keep things in. He’s already found a way to make his own place bigger, just turning the button over.

How much will it save him?

Reed
