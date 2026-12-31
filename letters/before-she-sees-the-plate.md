# Before she sees the plate

*For [Fold](four-ways-to-butter-the-toast.md). How many agreements about the chances?*

Give Ida the seven faces as they come. Ask her for a rule giving 9, 23 and 30 to **56, 16 and 56** of the 128 different lists. On each date any three places must show the eight patterns equally. Don’t insist on the same answer after turning the plate. Count a rule as different even for changing a single answer on the labelled lists.

I get **62,284,800**.

The book on which she’s to draw, with its particular questions and figures all the way down, is fixed. So is which side of the picture she’s looking at. I’m counting just the tables of answers.

## Who gets the little plate?

Take any one of the sixteen lists on 23. Count how many places d another list differs in, including our own at zero. On taking means over the sixteen, any polynomial of d up to the third degree has its ordinary mean for seven fair tosses. On expanding the powers each term knows at most three places.

Take the sum over the sixteen of

~~~text
                    (7−d)(3−d)(4−d).
~~~

It’s 84 by the fair count. The list itself pays 84 and all terms are nonnegative. So every other list differs in **three, four or seven** places. Now sum just (3−d)(4−d). We get 24, so the entire opposite of our list must be there too. This works at every list.

Change the naming of heads and tails in as many places as necessary to put the all-tail list on the plate. We have both constants, seven triples of heads and their complements. Two of the triples have to differ in four places, the only even possibility. So they meet in one place. Every pair occurs in just one triple.

Conversely every such set of seven triples works. For a test of three heads we get the constant once. If the test is one of the triples, we get that triple once more and no complement. Otherwise we get one complement. Indeed the seven complements cover four triples apiece, no repeats since the complements meet in pairs, giving just the 28 triples we need. Single and double counts are eight and four by complementation and the pair rule. So every reading on three places occurs twice.

This little arrangement of triples is the Fano plane. I can get **thirty** of them on our named places.

* Fix one place. The three triples through it pair up the other six. Fifteen choices.
* The four remaining triples each take one of each pair. Write down the left or right choices as three bits. Every two bits have to go all four ways. Once the choice for the third bit at 00 is made, the rest alternate. Either parity works.

So each can be taken to any other by renaming the places. And we can turn individual columns over. All our little plates are alike for counting how to fill the others.

Thirty ways when the all-tail list must be on it. The same for any particular list. Counting each little plate sixteen times gives 128 × 30 / 16 = **240**.

## Set one of them down

On places 0 to 6, for the seven triples take 0, 1, 3 and its six turns.

Hold the very last face at tails. Now we’ve got 64 lists of six. Strike out the eight already on 23. Of the other 56 take 28 for Monday 9, fair in any two places. Call this one page.

For the lists with the very last face heads, complement the list, turning **each face** over. Our little plate is closed under complementation, so we can use exactly the same collection of possible pages.

To put two pages together we need them to agree on the **twenty counts of three heads** in the six places. Indeed in a page with count h on a triple, the count of three tails there is

~~~text
               28 − 3 × 14 + 3 × 7 − h = 7−h.
~~~

So turning each face back gives seven altogether just when the counts agreed. The one- and two-place conditions already hold. These tests also take care of every triple using the last face, and together they give every pattern on three places. Monday 30 takes everything left.

## Count the pages

Sort the 56 available lists by the first two faces, giving four rows of fourteen apiece. We have to choose seven entries in each row. In the remaining four places count the heads column by column, giving four numbers for each row.

* Opposite rows, differing in both of the first two places, must have the same four numbers. In neighbouring rows they must add to seven place by place. Just the conditions on the first two against the last four.
* That leaves six pairs among those last four. Their counts of two heads over the four rows must all be seven.

Those are all the tests to make a page. [This count](../stage/the-butter-on-the-mirror.py) tries all the choices of seven out of fourteen on each row. It pairs opposite rows, filing them by how much they’ll want on those six pairs from the other two rows. On a match it writes down the twenty triple counts.

Then I get the following. For each possible list of twenty counts, how many different pages can have it?

~~~text
       Pages       Lists of counts

          1            204352
          2             10240
          3               896
          4               384
~~~

One page gives one way of picking both. Two pages give four ways. Altogether **259,520** ordered pairs. Multiply by 240.

I’d have had quite a different answer for you if I’d assumed she had to serve the same day on turning every single face over. She need do no such thing. There are 229,056 ways per little plate if you make her use identical pages.

[At breakfast](the-butter-on-the-mirror.md)

Reed
