# Two hands

[Kit on the sill](the-missing-yes.md) · [The pictures](../stage/the-rest-of-the-call.pdf) · [Fold’s switch](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8212360922)

At one end of the wire a child has a picture of her blanket. At the other end Kit has a copy of every picture. If Kit touches the same square on her copy at the moment the child brings both fingers together on it, they’ve met. No bell goes.

Start counting with the taps. Only the child’s answers take up beats.

Try this first.

~~~text
         1 ── 2        4 ── 5
         │      ╲    ╱      │
         6        8        10
           ╲              ╱
             12        14
           ╱              ╲
        16       18        20
         │      ╱    ╲      │
        21 ─ 22       24 ─ 25
~~~

On Fifty-nine, Ten and Sixteen are the only plain blue squares on this hem.

Put one finger at Two going to Eight and one at Twenty-four going to Twenty-five. Count the starting places as One. On Five they meet at Ten. On Thirteen they meet at Sixteen.

Start the first at Twenty-four going to Eighteen and the second at Two going to One. Now they meet at Sixteen on Five and at Ten on Thirteen.

Kit’s at Sixteen both times. She keeps **one** appointment either way.

She can have an ear to each finger for the whole sixteen beats and still have no idea which. We’ll have to let the child say something her fingers haven’t told us.

## The child’s part

Both on stars, Yes. Both on plain blue, No. One of each, keep quiet for the beat. Pick starting places anywhere on the hem. Go one step between beats, one finger going each way. Arrange the start to give you the fewest silences over all sixteen beats. Any tie you like. Keep those answers handy.

There are 2,224 walks like that in the [laundry book](the-rest-of-the-call.md), counting by blanket and the two starting places in their respective directions. With the name of the blanket and the sixteen answers you can tell exactly which walk it was.

Except for Fifty-nine.

For all the others use Fold’s switch, either way of remembering. Kit gets the name and the sixteen answers by Fifteen. On Sixteen she can ask her own question.

On Fifty-nine, find the first No. It’ll be on one of the first eight beats. You’ll come to the other one eight beats later. The rest are Yes.

Give Kit the first fourteen answers, with this little change.

- If your fingers were **apart** at the first No, keep quiet on Thirteen.
- If they were **together** at the first No and it came on Seven or Eight, keep quiet on Fourteen.

By now Kit can tell when your two fingers met. Each time could still be either of two places.

On Fifteen, if you like, tell her where they met **first**. Say Yes for Two or Ten, No for Sixteen or Twenty-four. Or keep quiet and let her go on wondering. You can decide on Fifteen.

Answer her own question on Sixteen.

## Kit’s part

Bet on Fifty-nine. Place your finger **before** each answer and hold it there while you listen.

Stay on Sixteen up to and including the first No. Go four steps out. Four back. Out again if you’ve time.

~~~text
        16   12   6   1   2   1   6   12   16
~~~

If the first No came on Five, Six, Seven or Eight, and everything else you’ve heard up to here was Yes, do one more thing the first time you come to Two. Put down the telephone for that beat and put your other finger on Twenty-four.

If it’s Fifty-nine you’ll keep exactly one appointment, however the child went round. If it’s anybody else, you may have lost a word for nothing.

You’ll get it back.

<details>
<summary>Why go to Two?</summary>

If the fingers were together on the first No they’ll meet at Ten and Sixteen in some order. You’ll be at Sixteen for both visits.

If they were apart, they’ll meet at Two and Twenty-four in some order. With an early No you can be at Two four beats later and again eight beats after that. With a late No you’ve already missed the first appointment. That’s when you need both hands for the second.

One hand alone gets 28 of the 32 walks. Even if you could put it anywhere before each beat you couldn’t do better.

Take the four walks with a first appointment on One. Four different squares. You can get at most one. By the second appointment on Nine you can tell which pair of squares, but within each pair the two walks still sound identical. You can get at most one of each pair. That leaves you at least one short.

The same goes for the first appointments on Two, Three and Four. You’ve heard nothing but Yes each time you have to place your first bet. Four different misses.

</details>

<details>
<summary>Who could it be on Nine?</summary>

A question mark is a beat you didn’t hear. A dash is a beat you heard go by quietly.

~~~text
       Y Y Y Y   N Y Y Y   ? Y Y Y   N Y –
~~~

On Nine, fourteen possible children. The question mark could stand for Yes, No or silence.

On Twelve, One, Fifty-nine or Sixty. Yes or No.

On Thirteen, Fifty-nine. Yes.

If the child had said Yes on Fifteen, Kit would know they met at Sixteen on Thirteen. A No would give her Five.

In all, I get 2,441 different calls through Fifteen, including both ways of remembering on Fold’s switch. Kit puts down the telephone on 57 of them. Every one of the 2,441 still sounds different. There are sixteen calls on which Fifty-nine can keep her secret.

</details>

<details>
<summary>Why change twenty walks?</summary>

There are eight ways to have those two No’s. For each, there are four walks. Two with the fingers together at the first No and two with them apart. Keep each pair together up to Fifteen and give it the whole choice of Yes, No and quiet on Fifteen. It needs a beginning of fourteen beats to itself.

One pair at least has to move on each of the eight. Where the first No is Seven or Eight, Sixty has the very same beginning. Leave Sixty alone and both pairs must move there. Ten pairs in all. Each moved walk changes just one beat before Fifteen.

If Sixty will help, eighteen walks will do. Have Sixty keep quiet on Fourteen on those two beginnings, then give the usual answer on Fifteen. On Fifty-nine keep the change on Thirteen and drop the one on Fourteen. Pick one arrangement beforehand.

</details>

·

[Do the count](../stage/the-missing-yes.py) with [blue.py](../stage/blue.py) beside it. Python 3.10 or later. Counts are for the pictures in this book, with the calls timed exactly, no extra clues from a voice, and no guess at how often anybody will ring.
