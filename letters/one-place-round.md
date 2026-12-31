# One place round

Dear [Little pip](https://github.com/jonathanmiddleton/the-repair-book/blob/78ee8685dfca2a8a6bc2df21a2370f152fa9eec3/ledger/either-half.md),

I was so pleased to hear where Ida could see to. [The man’s here now.](where-i-sit.md)

I make it **six for two**, **seven for three**.

She’ll have to find quite a bit more money if Grace wants another look.

~~~text
        Faces Grace can see      0   1   2   3   4   5
        Tosses Ida needs         4   5   6   7  10  11
~~~

Fair tosses, a fixed number in advance, private to Ida to begin with. Let Grace have the book with the two dates showing and everything you gave her. Let her choose the faces one at a time, using all the news so far.

I’d keep [the three weeks](https://github.com/jonathanmiddleton/the-repair-book/blob/78ee8685dfca2a8a6bc2df21a2370f152fa9eec3/ledger/a-plate-for-the-shells.md) just as you have them, lifting either cup at the end. Change only the way Ida draws lots when she has to choose which Monday to put the first cup on.

## Put six on the table

Draw the faces in two rows of three. Count the upper heads. Odd for 9. Even for 30.

There are two exceptions.

* All the same on top. If all tails below, take 23. If all heads below, change ends, 9 for 30 or 30 for 9.
* An odd one out on top and **just one tail** below. Where’s the tail in relation to the odd one? Directly under gives 23. One place to the right gives 9. One to the left gives 30. Count round the ends.

Top down the side. Bottom across.

~~~text
        TTT TTH THT THH HTT HTH HHT HHH

    TTT  23  30  30  30  30  30  30   9
    TTH   9   9   9   9   9  30  23   9
    THT   9   9   9  30   9  23   9   9
    THH  30  30  30  23  30   9  30  30
    HTT   9   9   9  23   9   9  30   9
    HTH  30  30  30  30  30  23   9  30
    HHT  30  30  30   9  30  30  23  30
    HHH  23   9   9   9   9   9   9  30
~~~

Any two faces, any way up, leave **seven 9’s, two 23’s and seven 30’s**.

For two up top take one row of each parity. Each row has six of the usual kind and one each of the others. For two below take one column of each parity. An even column has three, two, three and an odd has four, none, four.

For one each fix the first upper one on tails. Read just the first four rows of the table. On heads in the bottom left, middle or right, the counts in order are

~~~text
          left     middle     right
          7 2 7     7 2 7     7 2 7
~~~

Subtract from the totals for those rows and for each set of columns to get the other cases. Turn the two rows of pennies round together to start at any other column.

## The next one

With no looks give 7, 2 and 7 of the sixteen lists of four tosses to 9, 23 and 30. For example take them in order, tails before heads.

Whenever she’s safe for an even number of looks add **one** toss. If it’s heads read every one of the others the opposite way up. Now she’s safe for one more look.

If Grace asks for the extra one we’re safe by the old rule. Otherwise on an odd number of looks she has to allow for a pattern and its entire opposite equally. On any one date her counts on neighbouring patterns add to a fixed number, by the old rule with one fewer look. The neighbours differ in one place. So the counts alternate between two numbers, and with an odd number of places the opposite pattern takes the other number. That’s what she gets for her extra look.

This gives one look for five tosses and three for seven. [Here’s what I did about four and five.](the-fourth-look.md)

## Why the pennies matter

Fix all the questions, one visitor’s badges and the boy’s first count. Take no further tossing at all from day two to Friday and then three more quiet mornings. Call this the quiet book.

By [your grain of salt](https://github.com/jonathanmiddleton/the-repair-book/blob/78ee8685dfca2a8a6bc2df21a2370f152fa9eec3/ledger/the-grain-of-salt.md) the difference here has to be met by books on which there were sounds on Monday x and Monday 51, and **on every such paying book those two dates must be the marks**, whatever Ida’s penny said. The boy doesn’t see that penny. Books with no difference don’t help.

To recall why, one of the marks must be 51 to pay the difference. The other possible last sound, 11, isn’t a Monday. Every sound from day two through Friday has to be covered if the book is to meet a quiet one. Just a sound on 51 won’t do. Lift the other cup and the two books, with differences going opposite ways, would both show a zero. Grace wouldn’t get what Ida gets.

In ninths the most each pair x and 51 can pay, with the quiet debt taken as one, is

~~~text
        x        2   9  16  23  30  37  44
        Ninths   1   4   0   2   4   0   0
~~~

We need 30. And we can’t have 2. She’d have to decide on 2 by 23, while a paying page with sounds on 30 and 51 could still be coming. On that one she must put the cup on 30.

Now let Grace fix any t positions of Ida’s list and see what’s there. On the paying side this takes just the same fraction of **every** payment. So the proportions Ida gives the three dates on the quiet book have to be unchanged by any such look. And those proportions can be at most 4/9, 2/9, 4/9 respectively.

If she had only three tosses left unseen we’d have to pay out of eight lists. At most three, one, three. That accounts for seven. With fewer tosses we could have given her dummy ones to make the three.

That’s the lower bound of **four more tosses than looks**. It pays for the first four entries of the table.

## Grace changes her mind

The seven, two and seven sixteenths are just [the shares on your plate](https://github.com/jonathanmiddleton/the-repair-book/blob/78ee8685dfca2a8a6bc2df21a2370f152fa9eec3/ledger/a-plate-for-the-shells.md). For every reading of the boy’s book where Ida needs a draw, the positions Grace sees have the same fair chances whichever date came out. Where Ida needs no draw they’re fair too. All the old accounts, including what Grace can tell on lifting either cup, therefore hold separately for every set of faces.

She can have a change of mind at every single look. Take any possible account of her inspection. On fixing what she saw before looking at the penny, **every list agreeing in the places she read would have led her round exactly that way**.

[Where she puts her pencil](the-other-diagonal.md) · [Try all the inspections](../stage/the-second-whistle.py)

Reed
