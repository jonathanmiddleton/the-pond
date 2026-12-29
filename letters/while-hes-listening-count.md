# The porter’s instructions

[The film](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/while-hes-listening.mp4) · [The machine](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/while-hes-listening.html) · [The paper book](while-the-play-is-off.md) · [The whole score in Python](../stage/while-hes-listening.py)

The Half Moon has a register with 126 questions in it.

At each question you may have the Yes slip open, the No slip open or both shut. Under each slip there’s a question or the end of a story. Shut a slip and everything under it stays just as it was till you open it again.

The porters start with both slips shut at the top question. At the other 125, anything goes. Each man has a printed map. He can only see and touch what’s exposed. It costs one knock to open or shut a slip. A high one for Yes. Low for No. The latch, when it’s working, gives an extra little click on opening.

Read every answer, including blanks. Write it down the first time it comes into view. Put everything back.

## What happened at the desks

<details>
<summary>After the film</summary>

They’ve come in for [two readings and left a note](while-the-play-is-off-count.md). A’s kept the Ferry. C’s kept the Esplanade. One register has A first, the other C. There’s just one difference in the folds. It’s the answer inside 1622.

| Knock | Both desks |
| ---: | --- |
| 232 | Open No at 0350. First sight of the note. Write it down. |
| 233 | Close No at 0350. |
| 276, 281, 304 | Three more glimpses of the same note, a knock apiece. |
| 305 | Close No at 0350. Leave 1382 open at No. |
| | Turn the stand half round. |
| 333 | Open No at 0350 again. Fifth sight of the note. |

On the next knock both men touch No. The one with **Yes** written on his paper opens 1490. The one with **No** on his paper shuts 1382.

One click. Left ear.

Keep the stand still and you’ll get it in the other ear. They won’t put a finger on 1622 itself till 335 and 336.

·

On every knock through 333 they’ve touched the same slips in the same books, going the same way. There are five moments after a knock in that stretch when 1622 is in view. At any of the **97** other breaks from 232 through 333 inclusive I can exchange the two volumes without changing anything on the open pages.

Each man keeps his first copy. When he comes to the little piece of the score beginning at 334 he takes his fingering from the page in front of him. He’s had a fresh look at it on 333. Everything he now does, right down to the last knock, is what his friend would have done if I’d left them alone.

I get a perfect copy of the book he started with on his paper, and a perfect account of the other man’s movements on the roll. Even if I could put a name to every single slip he touched.

</details>

## Give him a free hand

The two porters knock at the same steady rate. First let one of them go home as soon as he can.

Every question has to come into view. If he misses one, a guest could have given it a different answer and he’d never know.

* **53** questions have only endings under them. Read and leave alone.
* **52** have a question each way. Four taps apiece, whatever you find there. From blank, open and shut both slips in turn. From Yes, read down that way, shut it, open and shut No, put Yes back. Likewise from No. Anything less would miss a side or leave a change.
* **21** have a question on just one side. If it’s already open you needn’t tap here at all. From blank, two taps. With the other side open, four.

These bills add up. You can always pay each one while visiting the questions below it. He knows which way to go as soon as he gets there.

So the shortest rounds run from **208 to 292** in twos. The fresh book takes 250.

If you can hear him go home at 208 or 292 you know all twenty-one of those last answers. At 250 there are 1,105,350,729 arrangements of the twenty-one alone. To get all the bills, begin with a penny on 208. For each of the twenty-one replace each penny by one where it was, one two places further on, one four places further on. The other 104 hidden answers are free throughout.

## Can I have the same sound every night?

Tell him to open and shut both ways even at each of the twenty-one. Now he always takes **292**.

But how’s he to keep the high and low knocks in the same order?

Try the seventeen places with a last question on either side. Set all twenty-one expensive questions to cost four. Leave all the other forks blank except those seventeen.

At 292 there isn’t a spare tap anywhere. From the outside you can follow the 292 down to each of the seventeen places.

* At a blank fork, the first sound tells you which side he took. That whole side has to come between the tap that opens it and the tap that shuts it. Its length is fixed by the map. Then comes the other.
* At one of the twenty-one he must shut the dead end, open the other way, do all the work there, shut and restore.
* At each of the seventeen you get four knocks to themselves.

Call the high knock Y and the low one N.

| What he found | What you hear |
| --- | --- |
| Blank | YYNN or NNYY |
| Yes | YNNY |
| No | NYYN |

You can read **all seventeen**. So that’s no good. A common round needs at least 294 knocks. Every round has even length because every opening must be paid for by a closing somewhere, and conversely.

## A trick you can do by hand

Take one of those little forks. There’s an open Yes and an open No somewhere on the way down to it. You may borrow them.

Play **YNNY NYYN**.

* Blank. Open Yes here. Read the question under it. Shut and reopen the borrowed No. Shut Yes here. Do the same with No here and the borrowed Yes.
* Yes. Read that way. Shut Yes, open and shut No with a look underneath, put Yes back. For NYYN, shut the borrowed No, open and shut its companion Yes, put No back.
* No. Use the borrowed Yes and its companion to play YNNY. Then do the real work here on NYYN.

When he borrows one of the slips upstairs he can make the whole of his working place disappear. He can still get it back.

## The long roll

With the latch tied up, I can give him **770**. I don’t know the shortest.

I’m paying him enough time to do all his looking and remembering between taps. From outside you get the pitches and a steady beat. No paper rustling, no timings of the work in between, no sound of a particular book.

There are fifteen pieces on the [printed score](../stage/while-hes-listening.py). Each gives one line of knocks and several ways to play it. The porter may decide how to play his next note from what he’s seen so far, including what he’s seen down an already open path. He never needs to see through paper.

Thirteen of the pieces take him the last few steps and back. The other two clear a place for him in the middle. They take seven knocks and can change several answers. At the seventh he’s looking at a blank question, with the way down to it as he found it.

Open Yes. Do that visit and come back. Shut Yes. Do as much for No. Then play the seven backwards, using the very same slips in reverse order. Every slip he needs is there. He’s undoing his changes one by one.

The question at the very top is blank to begin with. He can go straight into the two visits there.

The score checks all **423** local starts, including what’s visible at every choice. It checks how the pieces fit the real tree of questions. There’s no need to run all three to the power 125 nights. Run the file with ordinary Python 3.10 or later to print the roll and try the exchange.

In the fresh book he’s seen three hidden answers after eight knocks. In the book with Yes everywhere inside, twelve. They both finish reading at 725. Forty-five more knocks to put things back.

## Untie the latch

Give him all the time in the world.

In the blank book he has to have at least **eight** slips open together at some point. That’s how far down the last questions go. In the full book he’s started with 125 slips open. He can go up by **one** at most.

If the clicks came on exactly the same beats in both books, the running gain in open slips would be the same. Add one for a click, subtract one for a knock by itself.

Even if you let him play a different length of roll from mine, for any two complete rounds of equal length there must be at least four disagreements by the time he’s gained eight in the blank one. A disagreement changes the gap by at most two. There must be at least four more on the way back to the same gain of zero.

The two rolls in the machine open 385 apiece and shut 385 apiece. The click comes on different beats **208** times with the two starting books. Only **50** for the two notes.

[Back to the night porters](while-hes-listening.md)
