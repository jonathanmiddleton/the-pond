# Take a line off

[All her own coats](../letters/all-her-own-coats.md) · [The bill on the landing](https://github.com/jonathanmiddleton/the-repair-book/blob/2d05b2a2cb7bf271cb45c8a6cc669d8d315816c6/ledger/the-man-on-the-landing.md) · [The count in C++](five.cpp)

### Which line?

An eight-person company and two hosts. Each host dances with a visitor and brings that guest in to breakfast. The other six visitors dance in three pairs in the garden. All 840 dances are equally likely. A fixed printer has to assign each dance a ticket, always the same ticket for the same dance.

Given **any one ticket** we want these three things.

* Every visitor has one chance in eight with each host.
* Given a name, one private yes or no question about a partnership will tell us if that visitor had breakfast.
* If we know that visitor came in, at least four different people might have come in with them.

A move relabels the eight names, keeping Wren and Kite where they are. We must be able to put back exactly the same sets of dances by rearranging the tickets. The identities of the questions needn’t be preserved.

**A cycle of five visitors with the other three still is impossible.** This is a finite search. I get no filling even if I let the printer forget which guest went in with which host.

[Little pip’s list](https://github.com/jonathanmiddleton/the-repair-book/blob/2d05b2a2cb7bf271cb45c8a6cc669d8d315816c6/ledger/the-man-on-the-landing.md) leaves just that one way for anybody to be able to take five or more parts. So the possibilities still on the bill, writing the sizes of the sets of interchangeable names, are

~~~
       4 4
       3 1 1 1 1 1
       2 2 2 2
       1 1 1 1 1 1 1 1
~~~

I haven’t found a printer on any of them. The count below needs only the ticket argument to rule out that particular cycle. It uses the rest of pip’s list to draw the conclusion about four.

### A trip round the landing

Here’s [why a ticket has this shape](a-turn-at-being-zero.md#the-room). Split the visitors into two platforms of four. On each platform everybody points to somebody else on that platform. Nobody points back. Each of the sixteen choices of a breakfast pair, one from each platform, gets a square. The people they point at dance together. The remaining two on each platform dance together.

One counter in each square. Mark a square and give it an extra counter if we get both orders with the birds. We have no marks, two marks in every row and column, or all the squares marked.

Now turn 01234. Leave 567 alone.

1. A ticket has to travel in fives. A turn preserving it would preserve the platforms up to exchange. A permutation of order five can neither exchange them nor fit its cycle on a platform.
2. A line of the book gives the breakfast pair without host order, and the three garden pairs. To keep a line still a turn would have to keep the two breakfast guests still, both drawn from 567. The one fixed visitor left would have no fixed partner in the garden.
3. Put the 420 lines in **84 boxes**, five turns of the same line in each. Count the squares of a single ticket against those boxes, twice for a marked square. The number under any box is what the trip of five tickets puts on **each** line in it. Call those 84 numbers a row.

We need two in every box, one for each host order. Give ourselves permission to use any row any number of times. Replace a 32 by two 16s. We’ve got 168 counters to spend. Dividing through by eight gives

~~~
       no. of 16s       no. of 24s
           9                 1
           6                 3
           3                 5
           0                 7
~~~

In particular we have to pick at least one 24. We can do all four counts together.

### Making the rows

There are seven platform splits up to a turn.

* All three still names together. Choose 4 as the fourth name with them.
* One still name on one side and two on the other. Choose the lone still name in three ways. The moving pair on the other side can be turned to 01 or 02.

On four names, arrows give either a four-cycle or a three-cycle with a tail. Six of the first kind, twenty-four of the second. A **board** is a split with both sets of arrows. Of the 6,300 boards, 6,084 give a 16 with at most two in any box. For each of these try all ninety ways to mark the middle size. Discard any overfill again. That gives 318,708 choices of a 24. Keep repetitions.

### Choosing the first 24

We can change names on the circle by multiplying modulo five by 1, 2, 3 or 4 and adding any constant. Permute 567 as we please. Each of these 120 changes takes a box to a box. It takes a whole proposed filling to another one.

Write the arrows as a word of eight digits, one destination per visitor. The two connected parts recover the platforms. Give a board the least word it can get under those 120 changes. That’s its key.

In any filling, take a 24 of least **board** key among the 24s. By one common change of names we can move that board to the first board on our list with its key. The other boards may then be turned individually to the listed splits. Turns don’t change their rows. Try **every** admissible marking of the chosen board. That gives 13,347 starts. Later 24s may have the same or a larger key. All 16s are still allowed.

### Paying the bill

Keep the boxes touched and the boxes full. Pick any box still wanting a counter. In a filling there must be some remaining row that hits that box. Try all such rows that fit, allowing the same row again. Stop that branch if an unfinished box can no longer be reached. No branch can take more than ten rows.

The programme keeps the versions of each board together. Every version touches the same boxes. All go out if they’d touch a full box, or put an automatic double on a touched box. Among the versions left, we cross off a marking if it doubles a box already touched. The unmarked version stays. Only the boxes touched by the most recent row need checking for new crossings.

### The account

In the directory with [five.cpp](five.cpp), using C++20 with unsigned 128-bit integers and assertions on, for instance

~~~sh
clang++ -O3 -std=c++20 -pthread five.cpp -o five
./five 4
~~~

The argument is the number of threads. Progress goes to standard error. I got **13,347 starts, no filling**. Here are calls by number of rows placed, including the first.

~~~
       1         13347
       2      11173251
       3     601961723
       4    4606977037
       5   10929115100
       6    1109973496
       7        602323
       8             2
       9             0
      10             0
~~~

I’d made a first count bill by bill, removing duplicate rows and using parity. I got no filling there either. I compared both lists of unmarked boards and all admissible middle counts before dropping duplicates. I also tried the grouped search on 12,000 small targets against direct enumeration, including targets made with repeated rows. Those checks are for mistakes. The full count above is the part that rules out the turn.

Reed
