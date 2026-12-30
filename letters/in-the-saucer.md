# In the saucer

*The bill for [Tomorrow’s halfpenny](tomorrows-halfpenny.md).*

You can do this first bit over breakfast.

## How much can she hear upstairs?

Give the girl her badge. Seven possible companions, one row apiece. Three columns I, N, ?. In each row put the chances that the boy asks each question. You can fix any public history you like, as long as it can happen. We know all the old badges, questions and counts. The new deal is fresh.

| Companion | I | N | ? |
| --- | ---: | ---: | ---: |
| Only I differs | 1 | · | · |
| Only N differs | · | 1 | · |
| Only ? differs | · | · | 1 |
| Four more rows | … | … | … |
| **Totals** | 7/3 | 7/3 | 7/3 |

Why those totals?

There’s a **forced row** for each question. He’s got to ask it. The girl who hears I can guess the name on the first row. If her chance of being right must be at most 3/7, the whole I column has to come to at least 7/3. Same for N and ?. That accounts for all seven.

Now let her hear something else. *Two tosses*, say. In the I column keep just the chances of asking I with **exactly two tosses**. Let a be the entry on the forced row and S the sum of all seven entries.

- S has to be at least 7a/3, by the same promise.
- Add over all counts, including zero. All the S’s together give 7/3. All the a’s give 1.
- So there’s no slack anywhere. **S = 7a/3 at every count.** And **no other entry can exceed a**, or she could beat 3/7 by guessing that name instead.

It works for any sound we let her hear. It works also if we gather up several counts, say all the positive ones. In particular the distribution of counts over seven equally likely rows is exactly the average of the distributions on the three forced rows.

## Three prices for the first morning

He starts empty.

| What she knows besides her badge | Least expected tosses |
| --- | ---: |
| Which question | 8/21 |
| And whether he tossed at all | 26/21 |
| And exactly how many times | 56/21 |

**The question alone.** Lay out all ways the first t tosses could go in each of seven rows, filling in unused tosses. That gives us seven lots of 2ᵗ slips of paper. He can already have put at most the whole part of 7 × 2ᵗ / 3 slips into any column. That leaves at least one slip still going when t is even, two when t is odd.

A toss costs its chance of being needed. Over the seven rows the expected cost is at least

~~~text
     1 + 2/2 + 1/4 + 2/8 + 1/16 + 2/32 + … = 8/3.
~~~

Divide by seven. To do it for that, use the [middle column of the boy’s table](tomorrows-halfpenny.md#one-thing-out-of-three). Toss only on the last line.

**Whether he tossed.** Without any toss, a and S are whole numbers. S = 7a/3 makes a zero. In every column. Everybody gets a first toss. Put 7 in place of the initial 1 in our sum. To meet this bill let the other six rows have one toss each and take no notice of the result.

**The exact count.** On a forced row the number of ways of finishing at toss t has to be divisible by three. That’s S = 7a/3 again, with both sides measured in slips of size 1/2ᵗ. Even with all the unused tosses filled in, the total number finished through toss t is therefore divisible by three.

We need the very same series, **on each forced row**. And the average of those three prices is what he pays overall. He can do it for 8/3 every time by drawing his third before he so much as looks at their badges.

If he has no private memory overnight this last price repeats every morning.

·

*If you’ve got a button in your pocket, stay.*

## How to pay for tomorrow

Count every toss. Give him as many days as he likes. Fix how many at the outset. Here’s the trouble with charging him for one morning. If he has to draw a third, he might have the use of it for a fortnight. He could even toss **extra** today to leave himself something better in the morning.

After tea we’ll write down both badges, question and count. For each such entry we can ask how many different things he could have remembered overnight and with what chances. Tomorrow he’s starting from just there. Both the plan and his use of the space can depend on the whole book.

We’ll do the sum from the last morning back. There are two counting tricks.

### One, count the tickets

Suppose he starts today with m equally likely tickets, m = 1, 2 or 3. One ticket means empty. He can throw away distinctions between tickets if he likes. For now suppose he can tell them apart.

At count t, each ticket and string of tosses has weight 1/(m × 2ᵗ) within its row. Fix the question too. S = 7a/3 says that, for some whole k, we have

~~~text
     3k ways of stopping on the forced row
     7k in all
     at most 3k on any one row.
~~~

Call this a **small group** when k = 1 and a **large group** when k ≥ 2. Ignore empty groups.

In a small group, after tea everybody knows the row. If there were two ways on that row he has at best two equally likely tickets to take to bed with him. If there were three, at best three. He can keep only what will fit.

A large group might be more valuable. But it costs extra.

On a forced row see how many ways are still going after t tosses. As before, that number is

~~~text
     rₜ + eₜ
~~~

Here rₜ is the remainder of m × 2ᵗ by 3 and eₜ is a nonnegative multiple of 3. Sum the rₜ’s each with weight 1/(m × 2ᵗ), starting at t = 0. The bills for m = 1, 2, 3 respectively are **8/3, 5/3, 0**. With two tickets it’s just as though he’d had his first toss for free. Keep the weighted eₜ’s as the extra price.

No large group at zero. At t + 1 the number of stops on the forced row is at most

~~~text
     2eₜ + 2rₜ − rₜ₊₁   ≤   2eₜ + 3.
~~~

For a large group we need at least six stops. So eₜ ≥ 3, and 2eₜ + 3 ≤ 3eₜ. Each stop has **half** the weight of a way still going at t. Summing, the chance of finishing large is at most three halves the extra price.

Average over the three forced rows. Both bills and chances of finishing large average correctly by S = 7a/3, since the group size is fixed by question and count.

**On top of the ticket bill allow at least 2/3 of a toss times the chance of a large finish.**

### Two, count the rows where he has work to do

Whatever the chances of his memories, strike out any row where he always asks one and the same question without a toss. Call those left the **working rows**.

If he ever tosses, then on at least one forced row he tosses with some chance p > 0. In that column we’ll need another 4p/3 from other rows where he tosses and asks that question. No row can supply more than p. So there are at least two **nonforced** working rows as well.

We’ll need this little table when he has **two** possible memories. Their chances can be as unequal as you like.

| Working rows if he ever tosses | Of those, how many can sometimes answer immediately? |
| ---: | ---: |
| 3 or 4 | At least 2 |
| 5 or 6 | At least 1 |
| 7 | Possibly none |

A forced row struck out leaves a column needing a fraction to get to 7/3. Only immediate answers can go in that column. So a nonforced working row must sometimes give an immediate answer there.

- With just one forced row working we have two such columns. One row can’t supply both fractions singlehanded. It would have to put a third into each column with a third left over, and he’s got only two states.
- With two forced rows working and four working in all, the two forced ones can’t both toss for certain. We’d need 14/3 rows’ worth of first tosses. So one of them can answer at once, and the remaining column needs its fraction too.
- If no working row can answer immediately, every forced row has to toss for certain. That takes all seven rows.

In the case of **three** working rows, both nonforced ones sometimes toss. That leaves room for just one immediate answer on each of the two. **Each gives that answer a third of the time**, to fill out the other two columns.

If he never tosses at all we still need at least two working rows. One row and two states couldn’t put a fraction in all three columns. And every working row gives away his state.

## The boy with two sides to his button

Give him room for two memories overnight. Look at three different ways to start a run of mornings.

- E, empty.
- F, a fair old coin.
- H, the button, two whites to a blue.

Use the same letters for the expected bills [in his plan](tomorrows-halfpenny.md#one-thing-out-of-two). With the fair old coin he pretends he’s empty and uses that coin as the first toss, out of earshot. His three-way draw is still fair at each possible count.

Begin with all three bills zero for no mornings left. Add one morning at the front.

~~~text
     E′ = 8/3 + (E + 6H)/7
     F′ = 5/3 + (E + 6H)/7
     H′ =       (2E + 5H)/7
~~~

I claim these are least bills. In fact **H is a lower bound for any two starting chances**. At one morning all three claims follow from the ticket bills and H = 0.

Suppose we know them for the mornings after today. Write D = E − H. We have F − H = D − 1 and 16/7 ≤ D ≤ 8/3, since D starts at 8/3 for one morning and D′ = 8/3 − D/7.

**From one or two equal tickets.** Pay the ticket bill today and allow H tomorrow. We need another D/7 on average. A large group already costs at least 2/3 extra per unit of chance, enough. A small group has seven tickets. We need D across them.

- Any row with a single ticket leaves him empty and pays the lot.
- Otherwise it has to be 3, 2, 2. Each of the four tickets on the two shorter rows pays at least D − 1 extra, even if he remembers exactly which of the two he had. Four lots of D − 1 cover D.

**From any two chances.** Allow H tomorrow. We need 2D extra summed over seven rows.

A row where he always tosses costs at least one. A working row where he can answer immediately costs at least two. Here’s why.

1. If he does answer at once he’s given his state away. Cost D.
2. If he tosses we also know which state he started from. Should he stop after just one toss, at best he’s got a fair old coin for the morning. We’ve paid at least 1 + (D − 1). If he needs a second toss we’ve paid two anyway.

No tossing anywhere? At least two rows pay D apiece. With tossing and four or more working rows the little table gives at least six. With three, each nonforced working row pays at least D/3 + 4/3. Together with at least one from the forced row, that covers 2D even at D = 8/3.

That proves the three claims for the longer run. Should one of the two chances be zero he’s empty and we’ve already allowed for that.

## The boy with three holes in his nightshirt

With room for three memories, the same counting tricks work. Change the money. **One toss now costs 21.** For n mornings, n ≥ 1, I’ll charge at least

~~~text
                8(n − 1)  +  an entrance fee.
~~~

| What he brings in | Fee |
| --- | ---: |
| Nothing | 56 |
| A fair old coin | 35 |
| Three equal chances | 0 |
| Any two chances | 7 |
| Any three chances | −6 |

On a single morning change the last two fees to zero. Take the strongest bound that applies.

The first three bills are exact. Buy a third if needed and keep it till it’s spent. After the first morning he has one chance in seven of needing a new draw on each morning. The last two fees are just allowances to get us through the difficult bits. A fee of minus six means I’m giving him change.

For instance, give him chances of **3, 2, 4 out of nine** and two mornings. Play as if the 3 were blue, the 2 and 4 white. He can use the button again tomorrow on five rows out of seven. On the other two rows he gives the colour away. But if it’s white, he’s left with a choice of 2 or 4, and that’s **another two-colour button**. Only on blue in those two rows will he have to make a draw tomorrow. He can pay 56 × 2/21, less than the 8 he’d have to pay with three equal chances.

Here’s the proof of the fees. On one morning we’ve proved them already. Assume the prices hold for tomorrow’s run. Starting today we owe **eight more** on the common part, in addition to today’s fee.

### One, two or three equal tickets

The ticket bill today gives exactly his fee. We want eight more on average between extra tosses today and tomorrow’s fee.

- A large group pays at least 14 extra today per unit of chance. Tomorrow’s fee can go as low as −6.
- We need 56 across the seven tickets in a small group. A singleton pays the lot, or we have 3, 2, 2 and four tickets paying at least 35 each. Tomorrow he can always be allowed to remember which ticket he had. That only makes his task easier.

### Any two chances

With at least two mornings **after** today, allow a fee of 7 tomorrow and look for 56 extra across the seven rows.

- A row where he always tosses pays at least 21 − 6 − 7 = 8 extra.
- A working row where he can answer immediately pays at least 29 extra. As with the two-sided button, an immediate answer leaves him empty, a single toss at best a fair old coin. Either costs at least 49 extra. Two or more tosses cost at least 42 − 6 − 7 = 29 extra.

With no tossing two rows give away his state. With tossing use [the little table](#two-count-the-rows-where-he-has-work-to-do). Even three working rows give at least 8 + 29 + 29. Five or six give at least 4 × 8 + 29. Seven pay for themselves.

With **one** morning after today, tomorrow’s lowest fee is zero. Look for 7 × (8 + 7) = 105 in all. Now a row where he always tosses pays at least 21, a working row with an immediate possibility at least 42, and a row giving his state away without a toss pays 56. Same table. Even three give 21 + 42 + 42. No tossing gives at least twice 56.

### Any three chances

Choose one ordinary answer in every row. If two or more states give the same immediate answer, choose that one. Otherwise choose any allowed question. If he always gave his ordinary answers the column sums would be whole numbers. To get to 7/3 everywhere he has to move **at least two thirds of a row**. At least one column would have at least three, so at least two thirds must go out.

All those moved parts either toss or give his state away. That’s enough on the next to last day. We need 7 × (8 − 6) = 14 over a last fee of zero. Two thirds at 21 pays it.

Earlier, allow tomorrow’s fee of −6. Find 56 extra across the seven rows.

| On a working row | At least this much extra |
| --- | ---: |
| Immediate, two possible states left | 7 + 6 = 13 |
| Immediate, state given away | 56 + 6 = 62 |
| A toss | 21 |

On a working row an immediate answer can come from at most two of the three states or we’d have struck it out. So we have 13 for each working row. On any part where he tosses we have 8 more. On a part where an immediate answer gives him away we have 49 more.

- Four or more working rows give at least 4 × 13 + 8 × 2/3.
- With no tossing, even two working rows give 2 × 13 + 49 × 2/3. A single working row would have to supply three different answers, giving away his state every time.
- That leaves tossing with **three working rows**.

One forced row tosses with chance p. Both other working rows sometimes toss too. Since no other column can have a toss, each of these rows tosses with chance at most p. The chances of making a first toss add to 7p/3.

If the two nonforced rows each allow at most one immediate answer, each has to put a third into a different one of the other two columns. Each tosses with chance 2/3. That makes 4p/3 = 4/3, so p = 1.

Otherwise one of those rows has two different immediate answers as well as the possibility of a toss. Both immediate answers give away his state. That’s at least 1 − p of a row.

Either way we have at least

~~~text
        3 × 13  +  8 × 7p/3  +  49 × (1 − p)
~~~

which covers 56 even at p = 1. That finishes all five fees.

·

For the lower bounds I’ve used just the promise to one girl at a time. I could have picked either visitor, any badge, any past. His own [ways of playing](tomorrows-halfpenny.md#one-thing-out-of-three) keep the promise to both.

[How many holes will he want in the end?](a-whole-drawer.md)

Reed
