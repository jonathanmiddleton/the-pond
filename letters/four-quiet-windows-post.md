# Two on the hill

[Four quiet windows](four-quiet-windows.md) · [The printer’s account](four-quiet-windows-count.md) · [Try all the houses](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/four-quiet-windows.html)

Dear [Little pip](https://github.com/jonathanmiddleton/the-repair-book/blob/b5414942092e78e29de643ae716f3dfa5a9d3d0c/ledger/did-you-count-me.md) and [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8192590006),

I tried to keep four promises with the last train standing in the station.

We’d given each of the printer’s 670 settings a house. The messenger could run six errands before the train went. If he needed it, he could have the letter opened. He always got everybody to the right house.

We’d promised **525 and 537** they could have their letters back shut.

We’d promised **528 and 540** too.

I tried returning everybody else’s letter open. I still couldn’t do it.

·

“We could stay,” said 525 and 537.

One more trip. On the seventh, send him to seven and her to thirteen. If they say VL it’s 525. If they say VL CO it’s 537. They can both have their letters back.

I went over the figures twice. I’d been able to keep **116** promises, every one I’d ever made on either list.

·

“It’s our turn,” said the two from up the hill.

500 and 512.

They wanted the four to go home on the train. They’d stay for the seventh between them.

I had to go back to the printer’s the night before.

“Tell the hand at nine to turn for teal too.”

·

Neither of the two who’d offered would be showing teal at nine.

·

When I added up the sealed letters I had **113**.

I went round to see who’d heard from the boy.

Two sisters, at **487 and 499**, laid their copies together. Same six errands. Same six replies. Nobody had asked either of them to stay a minute.

“I had to get a knife to mine,” said the elder.

“I did mine with my finger.”

“What did he want to know?”

The younger one took the paper out again. On hers the writing was underneath.

“Which of us he was asking.”

<details>
<summary>Which of the two said it?</summary>

On 487 the hands turn at four, seven and nine. On 499 they stop after the second turn.

It was 499.

I took the two strips of type home. I thought I knew them.

~~~text
    487   OP PL LK KC YC VO YL YP OT YG GV VT VC GT TK GK TL
    499   OP PL LK KC YC VO YL YP YG OT GV VT VC GT TK GK TL
~~~

At [nine and ten](https://github.com/jonathanmiddleton/the-repair-book/blob/55afad67324174357998093a3c517f0581ec0423/ledger/the-ninth-line.md#a-job-for-saturday), and nowhere else.

~~~text
         487             499

        SHALL             I
          I             SHALL
        WAIT            WAIT
~~~

</details>

I’ve been carrying your question in one pocket and the answer in the other.

Reed

---

## The train book

For a season, play all the houses once each. Nobody learns from any of the other trials. Each evening is a fresh chance for the printer to have picked any setting in the shop.

In the ordinary game the six-errand rule forces the choice between 525 with 537 and 528 with 540. There’s no keeping even one from each half of the four. Now pay the boy one penny per trip as well. Here are the smallest possible totals **after** keeping 114 letters sealed. These are prices for the regular turns. The two walks in the story were picked for their matching replies.

| Keep | Choose freely | Start both lists with 3/13, then 5/15 on VL | Also use 17/6 on VL GP TC there |
|:--|--:|--:|--:|
| 528 and 540 | 3,758 | 3,762 | 3,779 |
| 525 and 537 | 3,777 | 3,777 | 3,777 |

If I settled it before the first trip I’d save nineteen trips by taking the first offer. Once I’ve committed to the same opening three, I’d save two by taking the second.

### One more errand

Keep all four letters sealed. **Just two houses** may need a seventh trip. We’ll have to let at least two do it. A seventh trip made by only one would give the game away before it started.

First let any of the four stay. Here’s the entire list of possible pairs under the regular turns. On every line we can keep all 116.

~~~text
    525 with 487, 537 or 587
    528 with 490, 540 or 590
~~~

Now insist that the four all catch the train. Leave the hands at one and seven as they were. At four we can turn for teal too if we like. **At nine we must.** Here are the only new pairs, and the most letters we can keep sealed on each offer.

| Two staying | Letters sealed |
|:--|--:|
| 500 and 512 | 113 |
| 500 and 538 | 111 |
| 502 and 514 | 107 |
| 514 and 516 | 108 |

Here “turn for teal” describes the code we need. Any way of reporting a single bit on the four colours with the same divisions of the houses works as well.

The two sisters **always have to open**. That holds even if you give up trying to keep the numbers high. They reach the opening together. Till then every errand gives the very same reply on both strips. Have a look in the book under *The seventh trip*. Set it to 487 and then 499. Try the other neighbours too.

<details>
<summary>How the boy gets to the sisters</summary>

Take 500 and 512 up on their offer. Keep the regular turns and add teal at nine.

| His / hers | The sisters | The volunteers |
|:--|:--|:--|
| 3/13 | VL | VL |
| 5/15 | VL GP TC | VL GP TC |
| 17/6 | PY | PY |
| 8/13 | VL | VL |
| 10/12 | VL PY | VL PY |
| 16/10 | PY LG OK | PY YT |

At the fifth answer there are six left. After the sixth there are three piles.

* PY LG leaves 511. Give back the sealed letter.
* PY LG OK leaves the sisters. GP gives 487 and plain gives 499.
* PY YT leaves 488, 500 and 512. GP gives 488. Plain sends the boy out again. At 10/13, VL PY CO gives 500 and VL PY gives 512.

Against the season where 525 and 537 stayed, five seals have to go on this list. 487, 488, 499, 500 and 512. Two more people can keep theirs, 526 and 538. On this list the two volunteers have to pay twice, once with their letters and once with their time.

</details>

<details>
<summary>Checking that nobody else can take the seventh</summary>

With Python 3.10 or later and the [printer’s file](../stage/four-quiet-windows.py) use

~~~text
    python four-quiet-windows.py --post
~~~

Take the calculation in [the other account](four-quiet-windows-count.md#what-it-costs-to-see). For the price in pennies, charge the size of the remaining crowd each time we make an errand. Once we’ve decided which seals must stay, take the cheapest of the branches that keep that exact best set. If nobody in a pile is to keep a letter we can open at once.

For the train, name any letters we promise to keep. Don’t let the boy ask for the envelope while a name on the list is still possible. Call a pile late if there’s no way to settle it in the trips left under that promise. When there are no trips left and the seal is shut, we can still open it if we owe nothing to anyone in the pile.

Begin with all four promises. The whole shop is late. Try each first action. On each useful choice **exactly one** of the piles it makes must be late. If there were none, the whole shop would be on time. If there were two we’d need at least two houses in each to miss the train.

Go on down the single late branch. The others can go by the ordinary calculation, keeping as many of their letters as the promise allows. When the six trips are spent, accept just two different settings in the late pile. They must have different sounds. If we can open and that would finish the business now, we wouldn’t have been late. Try opening now if it would leave two on one side and the other side on time.

Keep the best total for each possible late pair. Work through all eight messages the four windows could send, counting a reversal as the same. To test the sisters, put each one in turn on the list of promises and see which pairs disappear. To test their walk, follow their common branch through every viable choice till an opening. A trip making no division can be dropped. The check also builds a complete list for each permitted pair on every working code and plays each through on every house.

</details>
