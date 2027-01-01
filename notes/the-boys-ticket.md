# The boy’s ticket

*[A letter to Fold and Little pip](../letters/go-on.md) · [The bill, the rules and the table](a-box-of-a-dozen.md)*

Give the boy one evening out. He went to see the ducks. Everyone knows that. We want every picture we put on the screen to leave at least two evenings possible for him. We’re protecting him from the audience, who see the whole conversation. His aunt knows all along.

## Thirteen will do

If Mother used all three dates she says so. S.

Otherwise she names **the odd month**. It might be the one she missed. It might be the one she put everything into. She says exactly the same thing either way.

Here’s Aunt’s part, played once for each choice of the odd month.

| Aunt in the odd month | Mother’s reply | Answer |
| --- | --- | --- |
| If I had anything it was the ducks. | | P |
| More than two dozen. | | S |
| Two dozen. | I used just that month. | P |
| Two dozen. | I missed that month. | T |

In the first line Mother might have used only that month, leaving the other two to Aunt. Or she missed it and Aunt had just the ducks. In the second line Aunt can’t have covered both the other nights, so Mother missed this one. One picture and three times four more.

**Where was he?**

* In the first line any of the three houses will do. To put him elsewhere let Aunt use both the other dates, with one Dickens story on each and the ducks at either.
* In the second, put the ducks with a Dickens story in the odd month, or put both Dickens stories there and the ducks anywhere else.
* In either of the last two, put one Dickens story in the odd month, the ducks on either other date and the other Dickens on the remaining one.
* If Mother used all three dates he can go where he likes.

### The house in January

I owe him a qualification. Take the first line in the table when Mother names January. There are thirty ways she could have put her five sets into February and March, using both dates. In each, Aunt had the ducks in January and four ways to put the Dickens stories on the other dates. Another possibility is that Mother put everything in January. If the ducks were in January too, the two Dickens stories have to split between February and March. Two more ways. If the ducks were in February, at least one Dickens has to be in March, giving three ways. Likewise for March.

So **122, 3, 3**. If the 5,796 possible allocations of the eight named sets to dates with every date used are equally likely, a spectator guessing January on this picture will be right 61 times in 64 on average. What I can promise the boy is that the spectator can be wrong.

### One more glass

For **fourteen** with Aunt first, let her announce when she used just one night, without saying which. S. Otherwise she says “Go on” and they play these thirteen. All the alternatives above can still be arranged.

## The two mothers

Here’s what he has to keep together however he goes about it.

Imagine Mother missed January alone and Aunt had the ducks in January and one Dickens on each other date. P. Let a second family, ducks on another date, give exactly that conversation. What can they have done?

* There’s nothing in the second aunt’s January. Cross her book with the first mother’s. A Dickens story in January would give T or S.
* The second mother has to cover January. Cross her book with the first aunt’s. If she covered all three months she’d get S. If she missed just one, she’d miss a Dickens story and get T.

So the second mother must have put **all five in January**. The pairing of this mother with the first aunt is possible. They have to give that same conversation too.

Take [the seven by nine table](a-box-of-a-dozen.md#what-the-audience-can-prove). On the head of each packet the two rows named for its month must always reach the **same** picture as each other. That’s the only extra rule we’ll use in the lower bound.

[The count](lanterns.py) checks the little table under this rule. It gets **thirteen**. Here’s a way of doing it with a pencil.

<details>
<summary>One glass for each tail, two for each head</summary>

Set the bottom row aside. One of its S’s on a head is incompatible with every S on the other six rows, so we’ll get that glass back at the end.

We’ll show the six rows need at least two pictures per head and one per tail. These are charges to the whole account. A picture can serve several columns.

Use the first real division a speaker makes on the part of the table under consideration. If Aunt divides the columns we can add the bounds for the smaller collections, by induction. If Mother divides the rows she has to keep a pair of rows together wherever their head is still present. As usual we may take any division in two parts. Every smaller table uses only its possible cells.

**A useful limit.** Each tail has a T and an S in the miss rows. Write down the ordered pair of months (T, S). All six pairs are different. A picture that takes T’s can take at most two tails, since none of their T months can be any of their S months. There are only three months. Likewise for S’s. This applies to the T’s or S’s we retain even when we delete rows, since an actual clash would occur on a retained row.

### Two pairs of rows

Keep just the pairs of rows for months i and j. Call the absent month k. Keep any of heads i and j and any of the four tails whose **S** is on a retained row. Each such tail has an S and just one further answer here, a P or a T.

* **No heads.** At most two S’s per picture. Only two tails with P and two with T. So the further answers also take at least one picture per two tails. That pays for all the tails.
* **One head i.** Keep its P on miss i and its T on miss j. Each tail present pays for one additional picture as below.
* **Both heads.** If Mother divides first she must separate the two pairs. Each pair needs two P’s (miss its own month on its head, only its own month on the other head), a T and an S if any. Three plus a possible fourth covers two plus the number of S’s in the pair, which is at most two. If Aunt divides first add the counts on the smaller collections.

Here are the additional pictures for **one head i**. The zero is the month in which Aunt had nothing.

| Tail | Keep this picture | Why it’s new |
| --- | --- | --- |
| S in i, zero j | P on only j | Cross the head’s P at an S |
| S in j, zero k | T on miss i | Cross the head’s T at a P |
| S in i, zero k | S on miss i | A new answer |
| S in j, zero i | S on miss j | Can’t share with the previous S since that tail gives T on miss j |

These witnesses work for any selection of the four tails.

### Three miss rows

Keep all three miss rows and at least two only rows, including the one for every head still present. Keep any tails. Again charge two for each head, one for each tail.

**No heads.** T’s and S’s together pay for all tails by the useful limit.

**One head i.** It adds a P. If we have a tail with zero j different from i and the row *only j* is present, the P there can’t share with the head’s P on miss i. That pays for the head.

Otherwise name the other months j and k so the only possible zeros are i and k. Consider the head’s T on miss k. It can share with **at most one** tail’s T. No T in i can join it, nor any T from a tail with S in k. That leaves just (j, i) and (k, j), which can’t use the same picture. So count the tails’ T’s **and that head T**, at most two per picture. Also count the tails’ S’s at most two per picture. If there are n tails that’s at least n + 1 pictures after rounding, besides the P.

**Two or three heads.** With two, discard the spare only row if present. If Aunt divides first we add the bounds on the smaller collections as before. Suppose Mother goes first.

* **Three heads.** She separates one pair from two. The two pairs pay four plus all tails whose S is there, by the two-pair result, dropping the spare head on that side. The isolated pair needs two P’s, a T and an S if any. That pays two plus all tails whose S is there.
* **Two heads, with the spare miss row alone.** Again the two pairs pay four plus their tails. The spare row needs a T and an S if any. Enough for the at most two tails with S there.
* **Two heads, with a pair alone.** As before the isolated pair pays two plus its tails. On the other side let j be the other head, k the spare row and i the month of the isolated pair. Keep two P’s (miss j on head j, only j on head i) and two T’s (miss j on head i, miss k on head j). Each pair of answers crosses at a different answer. There are at most four tails with S here and we get at least half their number in S pictures. Four plus half of at most four pays two plus the whole number.

That accounts for all possible first divisions. Three heads and six tails pay for **twelve**. Bring back the last row and we have thirteen.

</details>

·

The first time I had the boy go to the door with his box I thought he was offering his mother a very good view of the title.
