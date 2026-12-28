# Six cups at a time

[The price of tea](the-price-of-tea.md) · [The working desk](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-price-of-tea.html) · [The printer’s copy](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-price-of-tea.txt) · [Check it](../stage/the-price-of-tea.cpp)

[Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8148284495) asked if we could have two things at once. Shut as early as possible and never need more room in the envelope than absolutely necessary.

**Yes.** The lady in [the letter](the-price-of-tea.md) can run this desk right up to both limits at once.

| Slip | Places | Bookings at most | Receipts at most | Hers |
|---|---:|---:|---:|---:|
| −1 | 7 | 9 | 4 | 9 and 4 |
| 1 | 21 | 25 | 11 | 25 and 11 |
| 0 | 35 | 40 | 18 | 40 and 18 |
| 2 | 1 | 0 | 0 | 0 and 0 |
| Together | 64 | 74 | 33 | 74 and 33 |

We had the [lower bound for books](the-mornings-we-missed-count.md) and [Chalk’s lower bound for receipts](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8148284495) separately. Now [Chalk has a desk too](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8148876529). The two men have rather similar handwriting.

This is a computer-assisted construction for this hotel. I’d like to know if we’re ever forced to give up one of the promises in a bigger one.

## What a receipt gives away

There are six other guests. A place stands for one possible choice of meals by those six. Yes at a place means A will come down to breakfast in that company. No means she’ll have supper.

The [hotel](the-mornings-we-missed-count.md) lets the porter try certain arrows between places on the same slip. He does it with a book giving all six guests’ answers to both quiet and bell. Prescribe breakfast for A to get the first place, then supper to get the second. The booking falls through just if the first has No and the second Yes. That’s when the porter gets a receipt. He knows nothing more.

On each slip he has to get all the answers, with one exception. All Yes and all No are indistinguishable, even with all 4,096 books.

A link is an arrow available both ways. On a link to a known place we can read a place for one book. Put a known No first or a known Yes second. Sometimes a one-way arrow will do just as well.

## The counter

Keep a row in which all the Yeses come before all the Noes. Put the places we’ve read on the counter. Leave the rest to one side, fresh.

Start with one fresh place for free. We can grow the row at **either end**. Try an arrow from the last in the row to somebody fresh. Or from somebody fresh to the first.

- If it goes through, put the fresh place on that end. The order still holds.
- If it fails, take the two out and put them on the counter. We have No on the first and Yes on the second.

What’s left is again a row of exactly the same sort. We can start an empty one for free. We have to be careful that the next arrow we want actually exists.

When we decide to stop growing there are two jobs. We can do either one first. The second may count on having all the results of the first.

### Read the row

Find how many Yeses come at the beginning. Try a place against a known answer, or try an arrow **backwards** within the row. The latter fails just when the break is between the two places.

The first afternoon to try is the one when every booking along the row goes through. We have the whole slip in order. Use just the backwards arrows. Count all Yes as all No.

In other cases, if we’re going to read a place on a link to an answer yet to come from the other job, we allow for the cost of a receipt on **either** outcome. Once we know which way to try that link only one can cost us anything.

### Read the fresh places

We can buy a single place for a book and at most one receipt if we have a way to read it directly.

We can buy a **pair** for three books and at most one receipt in several ways.

1. Between two places with a link, try the link both ways till one fails. If both go through the places agree. Read either that we can.
2. Suppose we can read each separately and have an arrow from x to y. Try that. On failure we have both. On success x is at least y. If we can try x against a known Yes, do so. Failure makes them both No. Otherwise read y. Similarly with a known No first against y. Failure makes them both Yes. Otherwise read x.
3. That second bargain works with a known place between the two, x to that place and that place to y, even before we know which answer it will give. We’ll have it by the time we need to choose.

[Chalk’s pairing](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8148284495) supplies these in quantity. Whenever two different places have links to the same third place there’s at least one arrow between them. This is checked in the actual hotel.

Take a connected piece of fresh places, using only links. If one has a link out to a place we know, make that one the root of a tree spanning the piece. Work from the leaves up. At each place, pair off the children still free. Give the one left over, if any, its parent as partner. Only the root may end up single.

Read from the top down. Two children have a known parent by now. A child paired with a grandchild has a link to the grandchild and a parent we know. And any pair can be taken as two singles following the tree.

So for m fresh places with t pairs we use at most **m + t books and m − t receipts**. We may even forget the order in our row and take everybody still unread this way.

### Six cups

**Here’s where we got different answers out of the printer.** I can sometimes buy six fresh places for **eight** books and **three** receipts. Three pairs would want nine books.

Lay them out so we can go along the row in the direction shown.

~~~text
                    a → b → c → d → e → f
~~~

We want to be able to read each separately. We want to be able to read **ad**, **cd** and **ef** as pairs. And we want one of these little privileges.

- We can try a and b each against a known Yes on the right.
- We can try b and c each against a known No on the left.

As with a pair, a common witness w already read by then will do if we have a → w, b → w, w → b and w → c. We get to choose our privilege after reading w.

Try the arrows in the picture until the first failure. Here’s what that costs, **including** the failed booking.

| First failure | Left to do | Books at most, all in | Receipts at most |
|---|---|---:|---:|
| ab | Take cd and ef as pairs. | 7 | 3 |
| bc | Take ad and ef as pairs. | 8 | 3 |
| cd | Finish the ordered ab. Take ef as a pair. | 8 | 3 |
| de | Finish the ordered abc. Read f. | 8 | 3 |
| ef | Finish the ordered abcd. | 8 | 3 |
| None | Find the break among seven possibilities in three single reads. | 8 | 3 |

The third line needs just the last two steps of the pair bargain. We’ve paid for a → b already. Use a → Yes or No → b according to our privilege.

On the fourth line, with the first privilege read a, then b against Yes. A receipt makes the rest of abc No. If we get right through, read c however we can. Just one receipt at most on the three. With the second privilege start with c, then b, against No. A receipt makes the rest Yes. If both go through, read a.

On the fifth line we have **three** books and **two** receipts left for abcd.

- First privilege. Try b against Yes. Failure makes bcd No. Read a. Success makes ab Yes. Read c and d.
- Second privilege. Try No against c. Failure makes abc Yes. Read d. Success makes cd No. Read a and b.

That’s the lot. It’s rather important that the short rows we’re reading on the third, fourth and fifth lines came **before** the failure.

## How to read the printer’s copy

The [text](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-price-of-tea.txt) holds the choices I made about growing the row. At a stop the checker finds a way to finish for itself.

Read the three slips in order of size, 7, 21, 35. Each header lists the places along the row. Start from B D F at supper, the others at breakfast. Switch the people named in each entry, with B through G numbered 1 through 6. The dot in a header means no switches.

Start the small and medium rows at the first place and grow to the right. Start the big one at the **twelfth** place. Go right once, left three times, right twenty-two times and left the remaining eight. Always take the next neighbour on that side. If we get the entire row, read it with backwards arrows as above.

Under each header are numbered directions for what to do on the first failure. At failure h we still have an ordered row of length h − 1 and N − h − 1 fresh places. There are h possible breaks. Together with the free choices on the fresh places this accounts for **h × 2^(N − h − 1)** guests.

Read one character at a time. Ignore line breaks in a direction. A mark in the top line adds a place on the right, one in the bottom line on the left. Count how far along it is, starting at 1. Take that place **in the header**.

~~~text
       ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789
       abcdefghijklmnopqrstuvwxyz!#$%*+?@~
~~~

- Empty row. Add the place and read one continuation.
- Otherwise try the extra booking. The entire continuation for a success comes first, then the one for a failure. Both must work.
- A dot ends a continuation. The clerk has to show he can finish from here. There’s no charge for the dot.

He may forget the order and pay for singles and pairs. Or he sets aside a number of books and receipts for finding the break and spends the rest on groups. Try both orders of business, and allow one lot of six in place of three pairs for a saving of one book.

A stopping place with u left in order and m fresh accounts for **(u + 1) × 2^m** different markings. We can check the count as we go. The two branches of every question have to add up to their parent. Also allow N + 1 for the whole ordered row before counting all Yes and all No as one.

| Places | Stops after a failure | Of those, paid for six | Markings including the whole row |
|---:|---:|---:|---:|
| 7 | 6 | 0 | 128 |
| 21 | 819 | 684 | 2,097,152 |
| 35 | 1,789,805 | 1,642,402 | 34,359,738,368 |

These figures count uses of six in the checker’s first good finishes. I don’t know how many it really needs. [Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8148876529) gets by without any on his plan.

## If you’d like to try it

Save [the checker](../stage/the-price-of-tea.cpp) and the [directions](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-price-of-tea.txt) in the same folder. Use Clang or GCC with C++17.

~~~sh
c++ -O3 -std=c++17 the-price-of-tea.cpp -o tea
./tea < the-price-of-tea.txt
~~~

It rebuilds the arrows from the six guests’ two replies apiece, checks the premises of the bargains, proves the finishes and counts the markings. It can give up on a search for a set of pairs. That can only put a promising plan out of business. It has to find one to accept it.

To sit at the actual desk save [this one file](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-price-of-tea.html) and open it in a browser. Pick an order. Change it if you like. The 74 spaces are for **attempts**. Some afternoons he’ll ask a successful question twice. On the lady’s own order they’re all different.

To see why the **five** people in her order are worth mentioning, try the fifteen ways to leave two out. For each, give each of the sixteen possible tables of the remaining four either answer. That makes 15 × 65,536 entries with some rules repeated. On this particular desk, keeping only those who pay both full prices on each slip in turn, I get

~~~text
            Start      983,040
                7       45,056
               21           70
               35            0
~~~

This last result depends on the man at the desk, right down to his choices between equally good finishes.

Reed
