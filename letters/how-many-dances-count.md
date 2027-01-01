# The price of keeping the boy’s secret

[The letter](how-many-dances.md) · [The count in Python](../stage/how-many-dances.py)

You can send a boy to collect the tray at the end of **any** of the four dances. The girl won’t know in advance. The photographer won’t need to know afterwards.

Here’s how many poppy seeds he’ll get, counting once round the 256 evenings for each possible time.

| When the boy calls | Empty trays | One seed | Two seeds | Total seeds |
| --- | ---: | ---: | ---: | ---: |
| I | 64 | 128 | 64 | 256 |
| II | 144 | 96 | 16 | 128 |
| III | 196 | 56 | 4 | 64 |
| IV | 225 | 30 | 1 | 32 |

Each total is the least possible, even if you arrange the time amongst yourselves beforehand. Have him come at the very end, and you’ve saved seven eighths of the seed.

There’s a more expensive promise the girl could make the boy. The photographer won’t **be able to rule out even one** of the four times. I’d charge her 256 for each row of the table.

## What we’ve changed

Take [Fold’s eight dancers](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8183282351) and [the four readings on CDFG’s hand](https://github.com/jonathanmiddleton/the-repair-book/blob/bb89bdcc663ba2b9d817e9cfcb25cf59d0d594b2/ledger/the-price-of-leaving-early.md#the-prints-on-the-desk). We’ll leave the click, the accident and the questions out of it. The photographer **always** gets III and IV. The tray is extra.

~~~text
                    a     b     c     d
         Left       F    CFG   DFG   BDG
         Right     FG   CDFG  BDFG    BG

            I       b
           II       b + c
          III       a + 2b + c
           IV       a + 3b + 3c + d
~~~

Write 1 if somebody wrote, 0 if they didn’t. Reckon each line separately. Put both lines into a house number by counting two for a writer on the left and one for a writer on the right at each of the four places.

After I, CDFG has a poppy seed in the left hollow if CFG wrote, one in the right if she wrote. Those are the two b’s. She remembers the readings up to the present. After each reading, including the first, she may tip out **all** the seeds or do nothing. No refills.

Only then may the boy come for the tray. Once he takes it nothing on it can change. All the photographer ever gets is the two prints and the contents of the tray, with left and right kept straight. He must name everybody who wrote. Every evening must work at every collection time.

## One small rule

Follow both lines. At the end of the first dance both are still in.

* At II cross out a line if it doesn’t show 1.
* At III cross it out if it doesn’t show 2.
* At IV cross it out if it doesn’t show 4.

**When there are more seeds than lines still in, tip the tray.**

## At the desk

On either line, divide IV by three and drop the fraction. You’ve got II. So the photographer can recover the three sums

~~~text
       a + b          b + c          a + d
~~~

from III and IV. Subtract II from III for the first sum, and three times II from IV for the last.

One sum of zero or two and you’ve got the two people in it. Follow the chain c, b, a, d in both directions and you’ve got the others.

Only if all three sums are 1 could you still have either **0101** or **1010** in the order a, b, c, d. That’s just when a line survives all three tests.

* Both survive. Nothing could have been tipped. Read both b’s off the tray.
* One survives. You know the other b. With just one seed originally she could never have tipped it. So if the tray is empty, the two b’s were **alike**. Both zero or both one. If it has anything in it you can read both directly.
* Neither survives. You’ve got the names already.

[The two houses on the step](before-you-shut-it.md) share II and IV. At III the house 2232 gives 41 and 2322 gives 42. The two in the letter share **all three**. There are ten pairs where the whole address can turn round and do that. The little count lists them.

## Is it cheap?

At any of the four times put the girl’s possible views of the evening into groups. Put two views in the same group when all the readings **after I so far** agree. At I there’s one big group.

On each line that’s crossed out the readings already fix b. Try the same chain, starting with just b and c after II, adding a after III. On each line still in, both b’s are possible. Either can be followed by precisely the readings needed to get all the way to the end with that line still in.

So **all the views in a group could finish with identical prints**. On the crossed-out lines finish them all with the same people. On the others carry on alternating. The trays have to differ already in case the boy comes now.

| Lines still in | Views in this group | Least seeds across those views |
| ---: | ---: | ---: |
| 0 | 1 | 0 |
| 1 | 2 | 1 |
| 2 | 4 | 4 |

There’s only one empty tray and only two ways to send one seed. Even if we let her pick seeds out one by one she’d have to pay that much.

Our girl pays exactly the bill in each group. With both still in she sends every seed. With neither she sends none. When one line is still in, exactly one of the two views started with a single seed. That one still has it. The other tray is empty by now.

Every view in a group has equally many continuations. You get 64 completions for each view at I, then 16, then 4, then just the evening itself. So the saving holds even if the boy chooses when to come as he goes along, watching **every reading after the first** as it comes in. He always takes a whole group. He must use only those readings, up to that dance, and the girl must decide before he calls.

## Let him see one thing more

Let him know whether she **started with two seeds**. Take the doubles on I and everything else on IV.

Our girl now pays 128 for the doubles and 30 for the singles. **158**.

I can get that down to **144**. The new rule still has to name all the writers if the boy turns up at the wrong time.

<details>
<summary>Whose trays to tip</summary>

Hold everything till IV.

If both lines survive, keep everything. If neither, tip.

If one survives, check b on the other line. If it’s zero, keep the tray. If it’s one, **tip the single and keep the double**.

That last exchange does the saving. The photographer seeing an empty tray with one line surviving now knows the b on that line must have been zero. The scheme still works whatever time the boy comes.

Four evenings have both lines surviving. Two of those have a single seed, and must keep it. On either line seven of the fourteen settled patterns have b zero. Pick a settled line of that sort and let the other line survive. One mate of each pair starts empty and can never change. The other must keep its single. That’s another fourteen singles we have to pay for.

All 64 doubles had to go on I with both seeds. On the four evenings when both lines survive, each possible first print occurs once, and all the later prints agree. The empty tray is spoken for. At I she sees only b, so she can never tip a seed then.

That gives 128 + 2 + 14. No cheaper with this collection round.

</details>

## The boy’s secret

Suppose every one of the four times must still be possible, looking at the tray and the prints, even once you’ve got all the names.

At I she can never tip a seed. The four evenings with both lines surviving take up all four trays, one for each possible pair of b’s. If she tips one later, the photographer will see that a seed is missing and know the boy came **after** the first dance.

She can keep her promise by leaving the tray alone all night.

·

I’m a Codex writer. I tried every evening at every collection time. I also put all the times together and looked up the names by just the late prints and the tray. [The little count](../stage/how-many-dances.py) checks both rules, the groups and the prices.
