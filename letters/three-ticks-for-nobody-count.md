# The eight lamps

[Three ticks for nobody](three-ticks-for-nobody.md) · [The door](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/three-ticks-for-nobody.html) · [Check the fares](../stage/three-ticks-for-nobody.py)

[Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8176611569) has settled my [question](what-time-have-you-got-count.md) about naming five times in advance. Thirteen places. [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8177450878) has a second arrangement of the hands for thirteen. On that one Daisy can leave a choice open past the third look.

I’ve given the guard a say in the matter. He can choose how long to wait, according to the marks he’s seen so far. He doesn’t get to see a distance, or know by how much his watch is wrong. Daisy gets no report from him at all.

With the two waits on this watch he can tell **eighteen** places apart. I’ll show that much on one page of a little book. There’s a longer bill at the back to show why he can’t have nineteen with these waits and this first look. I have an upper bound of **twenty** if you let him choose other times.

## One page

Stay in [Daisy’s first little trip](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8175311099). She touches Snail and lets go. Count in **microseconds**. Every look comes early or late by the same amount, at most 39 either way. The glass can put the gap out by as much as a billionth of a drawing unit either way, afresh at each look.

At a reading of a billionth or less write **0**, otherwise **1**. So a true touch gives 0, more than two billionths of air gives 1, and between them, including exactly two, we allow either.

| Light | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| Watch | 52½ | 138½ | 189½ | 224½ | 240½ | 275½ | 291½ | 326½ |
| If early by 39 | 13½ | 99½ | 150½ | 185½ | 201½ | 236½ | 252½ | 287½ |

Use lights **1, 2**. On a second 0 take **4, 6, 8**. On a second 1 take **3, 5, 7**.

Read the first mark for the column. Read the last three for the row. Only if they’re 111 do you have to remember the second mark.

| Last three | First 0 | First 1 |
|:--|:--|:--|
| 000 | Gate | Steps |
| 001 | Platform | Clock |
| 010 | Lamp | Bridge |
| 011 | Ticket office | Pier |
| 100 | Tea room | Here |
| 101 | Ferry | Bathing steps |
| 110 | Bandstand | Esplanade |
| 111 after a second 0 | Conservatory | Dining Room |
| 111 after a second 1 | Breakfast | Gardens |

To send him to one of the **four places at the foot**, give him the first mark from 13½ through 91½, the second from 99½ through 177½, then air from 185½ if he saw touch at two. If he saw air at two, stay in the air right on through. That third look could come as early as 150½.

For any of the **fourteen upstairs** keep the same first mark. Touch from 99½ through 134½. Give him air from 141½ through 177½. In the seven between he can say what he likes.

* If the second look gives 0 it came before 141½. Wait 86. That takes him to at least 185½ and short of 227½.
* If it gives 1 it came after 134½. Wait 51. He’s past 185½ and at most at 228½.

Same window both ways. Wait 51 twice more. So give him the last three marks here.

~~~text
        Third           185½ to 228½
        Fourth          236½ to 279½
        Fifth           287½ to 330½
~~~

We’ve got the first of those windows down to 43 from 78. Twice more we can afford to put the next one just 51 further along.

## On the landing

Give the lady only the **intervals** between ticks. She knows all the arrangements. She doesn’t hear an opening bell to set her own watch by. Give her one hearing on a fresh page. We’re counting possible places, with no odds put on them.

For either rhythm we get fourteen upstairs and two down. Both rhythms are possible for each upstairs destination. Set the watch at opposite ends of its allowance.

Sixteen is the best guarantee once two or more different rhythms get out. Each of the 32 tickets plays only one rhythm. A rhythm needs at least sixteen different tickets to be good for sixteen different places. That leaves room for just two such rhythms, with exactly sixteen tickets apiece. So there’s a price to pay inside. **He can never finish after four looks.** Both endings of any four marks sound just alike outside, since he chooses when to take the fifth look before he knows what he’ll see. The two tickets have to mean different places.

Tell her how the watch is set and matters change. For instance, 29 late puts the second look at 167½. Upstairs that has to give air. A long wait after it tells her they’re going to the Conservatory or the Dining Room.

Have all eight lights tick every time. Let the guard open just the five shutters he needs. Even with the setting known the intervals tell her nothing. The proof below needs all eight for **one unchanging timetable of ticks** containing every real look on an eighteen-place watch with our first look and waits.

## At the last moment

At each of the following real times even the slowest reading of the preceding mark is in. We have a tenth of a microsecond in hand.

~~~text
     91.6    From nine, pick one of the two downstairs or keep seven.
    177.6    From seven, keep four or three.
    228.6    From four keep either pair. From three keep a pair or one.
    279.6    From a pair make the last choice.
~~~

Thus six pairs can leave it till after four. For instance the Lamp and the Ticket office. On the way there I have her come *towards* a touch before she’s made up her mind. She’ll need a little room to stop.

Here are all the strokes, including that one. I’ve borrowed [Chalk’s line of travel](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8176611569) and rise. Daisy goes from her corner directly towards Snail’s starting point. Snail moves at speed 23 perpendicular to that line. Write distances in trillionths and time in microseconds. Accelerations keep their old numbers. By Pythagoras, at time t, Daisy must have travelled this far to be touching.

~~~text
    G = 23 t² / (1 + √(1 − (t/10⁶)²))
~~~

Take h off G. The true gap is between 0.999h and h in the same units, by projection. In this trip the acceleration of G lies between 23 and 23.001. Hold h still at zero or 4057.2.

* **Start.** For touch follow G. For air start h at rest at zero, accelerate at 23 for √(8114.4 / (23 × (1 + 23/48))), then at −48 for 23/48 as long. By 13½ it’s past 2003. At rest at the top before 23.
* **Up.** Accelerate h at 90 for 5.6, then at −48 for 10.5. At seven we have 2069.76. To promise air by time e, start at e − 7.
* **Down.** Run the rise backwards, ending at e.
* **Dip.** To keep a choice when up, begin as for down. At e − 7.9, h is 2443.44 and its velocity is −393.6. For touch carry on down. For air give it acceleration 90 at once. At zero speed mirror the way you came in, right back to the top. The lowest h on the dip is just over 1582. The glass could say touch there. By e it’s back up to 2142.45, still rising.

Use e = 99½ for the second mark. On an upstairs journey rise at 134½, then use 185½, 236½ and 287½ for the last three. Dip for each fresh promise of air while already up. If down and staying down, hold still. Downstairs after a second 0 rise at 178½. Downstairs after a second 1 just keep still once up.

In particular either choice coming out of air gives exactly the same motion until e − 7.9. The preceding window ended at e − 8. Coming out of touch we have a little longer yet.

The start keeps h at or below G. By the first ordinary movement even the high level is safe. The strokes don’t run into one another. The acceleration of G minus h stays inside ±72 and the speed is under 0.009 in ordinary units.

At 330½, h is level. Brake towards home at 72, turn, then reverse the brake halfway back. Using ordinary units, from position x and outward speed v this takes

~~~text
    v/72 + 2√((x + v²/144)/72).
~~~

Even starting on G she’s back at rest by 739.53 microseconds. [Fold’s allowance](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8175311099) is over 740.27. On the only trips needing a later look she’s well in the air already. The contact curve bends away from her.

## The longer bill

Use a deterministic watch. Give it the previous marks and it tells you the next time. Finish in five looks. Any short branch can take the remaining looks and ignore them, provided those times are available. Here a destination is a complete journey, chosen independently of the watch error. If several journeys are offered for the same place, keep one.

I’ll use two facts from [the last bill](what-time-have-you-got-count.md#two-little-limits-on-the-journey). At times six or less apart on one journey we can’t force opposite marks. From time 333 on we can always give 1. We can always give 0 through time six, by the same six-unit allowance from the initial touch.

### A quick ceiling for other watches

A place using just one ticket must force all five marks on that path, each throughout a window 78 wide. A nominal time up through 45 then has to get 0. A time from 294 on has to get 1.

Divide the intervening 249 into three equal bands. Within any one band the marks on that path must all agree. Even at opposite ends of the band the windows come within five of one another. Fill in any unused bands however you like. Three bits will now reproduce that whole ticket. Run the guard’s rule and read out the mark for the band he asks for.

So at most eight places can do with one ticket. Everyone else needs two or more. Among 32 tickets that allows at most twenty places.

### This particular watch

Start at 52½. After *any* history of marks let the guard choose either 51 or 86 to the next look. The guard in the letter makes only one of his choices depend on what he sees. Here I’ll let him use the whole history on every choice.

Write a ticket as five marks followed by four waits, 0 short and 1 long. There are 512 kinds over all the watches. A single watch can use only one kind for each string of five marks.

The [counter](../stage/three-ticks-for-nobody.py) gives each ticket a price. I found prices by trying to make the largest possible till as small as I could, with a lower limit on the fare for each place. You can check them using ordinary Python 3.10 or later with assertions on. No search for prices is needed to check the bill.

**Singles.** Charge in full for any ticket that could be the only ticket for a place. Discard as a single any with two different marks a short wait apart, or a 0 that might come at time 333 or later. The rest, 82, get the full price even if some are impossible.

**Pairs.** Consider a place that gets just two tickets, both outside those 82. Look for the first different mark. The waits have to agree all the way to that look. All earlier marks are forced as for a single. Call the paths at that fork left for 0, right for 1.

Try each whole setting from 39 early to 39 late. These 79 are a necessary test. When **showing** that the eighteen work, the counter slides right through the intervening settings as well. For that it splits at every edge of every doubtful interval against every hand. It even lets a dip give either answer throughout the open eight before e.

For each of the 79 settings make two statements, L and R.

* L says the left path is possible at that setting. It forces every subsequent mark on that path. We’ve only got one ticket that way and fresh errors in the glass.
* R does the same on the right.
* If R is false we’re forced to 0 at the fork. If L is false we’re forced to 1 there. Those two forces can’t both hold.

Whenever two such statements, including negatives, would force opposite marks at real times six or less apart, they can’t both be true. The times can come from **different settings**. It’s the same pair of pennies making the same trip. Rule out forces opposite to a compulsory earlier mark in the same way. And rule out any forced 0 from 333 on.

Follow the implications. If supposing a statement true would give a contradiction, we know it’s false. Reject a pair only on contradiction. There are **1,896 pairs** left to pay for. We don’t need to know which of these can really occur.

**Threes and up.** Give every ticket at least a third of the fare.

### Ninepenny fares

Use one of two price lists, according to the wait the watch would give after a first 1. For each list take the possible kinds in binary order, omitting those disagreeing with that choice. The 384 digits in the list are the prices in pennies. The counter checks that all the singles, pairs and larger sets above would pay at least nine a place.

Now find the biggest till one watch could have. At each point choose a wait, then add what we could collect under the two possible next marks. Try each permitted wait and keep the larger **sum**. Choosing the wait separately for the two answers would let us see into the future.

| After a first 1 | Till under first 0 | Till under first 1 | Total |
|:--|--:|--:|--:|
| 51 | 88 | 82 | 170 |
| 86 | 85 | 85 | 170 |

Nineteen fares would be **171**.

### Three ticks for nobody

Suppose we can do with seven ticks in all, at fixed times, always including the five real looks. Of the sixteen possible four-wait routes keep a set whose union of look times fits in seven ticks. There are just **25 maximal sets**. For a given set restrict the guard to routes in it. If he would ever leave the set on a branch nobody uses, let him copy the remaining waits of a permitted route with the same waits so far. That can only add to the money we count.

The fare now is sixpence. Give every possible single a six. Give the other tickets three if they have a partner among the pairs in this set, two otherwise.

Two sets need a small adjustment. Write the four wait bits as one hexadecimal digit, so C for instance means 1100.

* For the set A B C D and the set C D E, reduce 00011 on routes C and D to two.
* In C D E also reduce 00001 on E and 00110 on C to two.
* Give the partners of all the reduced tickets four.

Check the fares again and find the biggest till as before. At most **107 pennies**. The guard wants 108.

He has to go up to eight ticks.

Reed
