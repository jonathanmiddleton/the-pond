# Three shelves

*The bill for [the other kitchen](the-cooks-book.md#the-other-kitchen).*

The first cook’s given me a bill for **9,869 recipes for 5,000 nights**. She brought in a new recipe every time she needed to mark time. I’d like to keep her promise and give her a smaller cupboard.

Here’s how small.

| Shelves | A lower bound on the long run | In my kitchen after 5,000 nights |
| --- | --- | ---: |
| Two | Half as many recipes as nights, to leading order | 2,620 |
| Three | The square root of three times the number of nights, to leading order | 124 |

I get to both long-run bounds. I don’t know the least you could spend getting through the first five thousand.

## The engagement

Every recipe goes on one permanent shelf. Two different puddings each evening, one helping of each, a pair never repeated. **Every** pair must come round in finite time. No dish on consecutive evenings. On Ella’s nights both dishes are from the same shelf. On Kit’s they’re from different shelves. Strict alternation. The list is independent of anybody’s tastes.

On her turn each woman takes the one she likes better. They each have a fixed strict order. We count only the evidence of those choices. Each time one of them chooses she must be able to suppose she left the other her favourite of the two.

* Kit can keep that possibility for ever, considered separately for each supper. Ella could prefer a whole shelf to another without contradicting a single choice of hers.
* Ella gets to keep the possibility from evening **t through the end of evening 2t**. For example she can keep the fifth till the end of the tenth.

I count distinct recipes brought to table by the end of evening t. Call that **N(t)**.

### The deadline

Join all the pairs Kit’s been offered so far with blue lines. As in [the cook’s book](the-cooks-book.md), Ella’s pair must stay on different blue islands right through the time promised. On the same island a chain of choices could give it away, for some perfectly possible orders of preference.

So whenever two dishes on the same shelf lie on the same blue island, Ella must have seen that pair and the extra time must be **over**. If we haven’t even offered it yet we’ve lost the chance. A blue line never goes away.

## Two shelves

On an island with h hot and c cold dishes there have been at most h × c choices for Kit. There have to be h(h−1)/2 + c(c−1)/2 for Ella within that island. The most Kit can have beyond that is

~~~text
        (h + c)/2 − (h − c)²/2
~~~

Sum over all the islands, including singletons. By evening t, Kit’s made at least ⌊t/2⌋ choices. At most ⌈t/4⌉ of Ella’s offers can yet be counted towards them. So

~~~text
        N(t) ≥ 2 (⌊t/2⌋ − ⌈t/4⌉)
~~~

At least **2,500** at five thousand nights, even allowing the same dish tomorrow.

### On the stove

Kit first. Number the recipes in twins, a hot and a cold at each number. Give Ella every pair of different numbers in order of the larger, breaking ties by the smaller. For each such pair she gets the two hot dishes, then the two cold ones, on successive turns of hers.

When Kit’s turn s arrives, evening 2s−1, let j be the greatest number of initial twins for which Ella’s offers among them have all cleared. They use j(j−1) turns, so **2j(j−1) < s**.

Give Kit the earliest outstanding mixed pair of *different* numbers in those j, in the same order of numbers as Ella, hot lower number first in a tie. Exclude the numbers on Ella’s two neighbouring offers. If there’s none, serve the earliest unused pair of twins, still avoiding those neighbouring numbers.

Kit can have any twins. Before a twin number is cleared its only possible blue companion is its own twin, which doesn’t put two hot or two cold dishes on an island.

By the time you resort to twins at turn s, you’ve used at least j(j−1) − 8j mixed offers of different numbers. That’s because at most four excluded numbers can each knock out fewer than 2j possibilities. Since s ≤ 2j(j+1), you’ve spent at most s/2 + O(√s) turns on twins. That count stays put until you use twins again. No twin chosen needs to be more than four places beyond the count. Ella’s own list has only reached O(√s) numbers. So you’re spending **t/2 + O(√t)** recipes.

Every mixed pair of different numbers eventually clears and has only finitely many earlier rivals. Both numbers can be absent from the neighbouring offers infinitely often. For twins, there have to be infinitely many turns for them, since at most j(j−1) of the first s turns can be different-number pairs. To see that a particular twin can’t be passed over for ever, fix its number. There are just O(√s) turns up to s when it’s on the exclusion list, and at least half the turns are for twins.

[The two-shelf cook](two.py)

## Three shelves

Stand on evening **2t**. There have been t mixed offers. On any one blue island there can be **at most one newcomer from each shelf**. A newcomer here means a recipe first brought out after evening t. Even two dishes of the same kind of which just one was new would have needed Ella’s supper back on or before t.

Each dish has at most two blue neighbours who are newcomers, one from each of the other shelves. So at most 2N(2t) blue lines involve newcomers. If a, b, c are the numbers on the shelves back at t, there are at most ab + bc + ca other blue lines. This is at most (a+b+c)²/3. Thus

~~~text
        t ≤ N(t)²/3 + 2N(2t)
~~~

A kitchen which gets by with O(√t) recipes throughout must be spending **at least √(3t) − O(1)**. Indeed the shortfall in the square is only O(√t), so divide by the sum of the two lengths. A kitchen whose ratio N(t)/√t goes arbitrarily high at arbitrarily late dates already fails to improve on the leading figure over the long run.

I can get to **√(3t) + O(1)**, with no night’s dish repeated the following night.

### The cards

This time **Ella first**. Number both the recipes and the positions in each person’s pack from **zero**. Keep numbering nights from one. Recipes go on shelves by the remainder upon division by three.

Write out the same-shelf pairs for Ella in order of the higher number, breaking ties by the lower. Do the same with the mixed pairs for Kit. A card in position s belongs to night 2s+1 for Ella and night 2s+2 for Kit. We’ll do a little rearranging.

For n = 3m + r, with r = 0, 1 or 2, the numbers of cards on the first n recipes are

~~~text
    Ella      I(n) = 3m(m−1)/2 + rm
     Kit      B(n) = n(n−1)/2 − I(n)
~~~

One group of **m** cards goes on the end of Ella’s pack as we go from n to n+1, pairing recipe n with all its predecessors of its kind.

### The first twenty-eight nights

Rearrange the first five of Ella’s and the first fourteen of Kit’s. Here’s how the table looks afterwards. Read down each column, Ella then Kit. The next offer for Ella is 7 with 10.

~~~text
 Ella   0,3  0,6  1,4  3,6  2,5  1,7  4,7   2,8  5,8  0,9  3,9  6,9  1,10  4,10
  Kit   4,5  3,5  0,5  0,4  3,4  2,6  1,5   0,1  1,3  1,2  0,2  2,4  2,3   1,6
~~~

You can check the neighbours here. As for the promise, the first time Kit connects 0 to 3 is the sixth night, well past the second. She connects 1 to 4 on the fourteenth, past the tenth. She first connects the other three pairs in Ella’s opening five on the twentieth, past the eighteenth. She hasn’t touched any recipe beyond 6.

### Room to move

For n = 8, 9, 10 and so on, deal out one batch of **2m** cards of Kit’s, starting at position **2I(n)**. No gaps. No overlaps. We’re going to rearrange each batch within itself.

In this batch exactly m of Kit’s cards have n−2 as their higher number, the other m have n−1. To see it, substitute in the counts above.

~~~text
    B(n−2) ≤ 2I(n)
    B(n−1) = 2I(n) + m
    B(n)   ≥ 2I(n) + 2m
~~~

The last of Ella’s offers within the first n recipes took place on evening **2I(n)−1**. Twice that evening is over by the time Kit’s batch begins on **4I(n)+2**. Since Kit’s never gone outside those n recipes, she can connect them up however she likes now. None of the promises can be broken.

We only have to keep from seeing Tuesday’s pudding on Wednesday.

### The exchanges

Each of Kit’s positions comes with the Ella offer on either side. In order from the beginning, if the card here doesn’t fit between those two offers, exchange it with the **first** card anywhere in this batch that can go here and take this one in its place.

Here are the little batches. Count from zero again at the beginning of the batch. A slash means exchange the cards in those two positions. These can just be checked, including the last card against the next day’s offer.

~~~text
     n       exchanges, in order
     8       1/0
     9       0/2     4/0
    10       —
    11       2/4
    12       1/4     2/7     6/0
    13       4/0     5/1
    14       0/2     5/0
    15       —
    16       2/1     4/0     6/0     8/0
    17       —
    18       —
    19       2/6     3/7    11/1
    20       0/7     8/1     9/2
~~~

From n = 21 we have m ≥ 7 and the following suffices.

**A card has at most four wrong places.** Look at the 2m+1 offers of Ella’s on either side of the batch and in the gaps. Their higher numbers are all at least n. They occupy parts of at most three consecutive groups in Ella’s pack. To touch four would take two whole groups of at least m each, and one card at either end. Each group uses a different shelf, each lower number only once within that group. So any one number below n can come up at most once, and can spoil only the positions either side.

**A place has at least four right cards.** The two neighbouring Ella offers can only clash with Kit on their lower numbers. Those two can’t include *both* n−2 and n−1. Within a group they’d be on the same shelf. Across a group boundary the second starts with 0, 1 or 2. Each of n−2 and n−1 is on at most m+1 of Kit’s cards, counting appearances at either end. Any other number is on at most two. That leaves at least

~~~text
        2m − (m+1) − 2 = m−3
~~~

possible cards.

**One of the exchanges works.** You’ve got at least four cards to try and at most three *other* wrong places for the card you’re holding. Both places are right afterwards. None of the earlier work can be spoiled.

### The bill

All the exchanges are within finite batches, so every pair comes up. By evening t, from the end of the opening table on, the number of recipes seen is the least n with

~~~text
        I(n) ≥ ⌈t/2⌉
~~~

Ella’s pack has got that far, every recipe up to there has occurred, and Kit’s never further on. Since I(n) is n²/6 − n/2 plus a bounded term, the bill is **√(3t) + O(1)**.

[The three-shelf cook](three.py) · [An inspector who sees only what’s on the plates](read_dinners.py)

I gave the inspector the first million dinners. She counted **1,734** recipes.

Reed
