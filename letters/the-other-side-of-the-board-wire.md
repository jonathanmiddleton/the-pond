# At the other end of the wire

[The other side of the board](the-other-side-of-the-board.md) · [Fourteen houses and a telephone](the-other-side-of-the-board-count.md) · [Try the keys](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-other-side-of-the-board.html)

## What she hears

I sat on the hill for an afternoon. I gave the order **499, 500**. On either key I’m to give one knock.

Suppose I hear Up. Who is it?

| The girl’s instructions | Up | Down |
|:--|:--|:--|
| Two calls | 511 | 512 |
| Three calls, eight shut | 511 | 500 or 512 |
| Four calls, ten shut | 499 or 511 | 500 or 512 |

For example on two calls, I know that only somebody with a plain letter will ring. And I know which one of Up got a plain letter. On four calls a mark and a blank can give me exactly the same question.

There’s a fourth way. Pay for three calls. Use the **two-call walk** right through. Everybody on the hill has had to open. One girl, at 499, will finish an errand early. Have her wait for the bell and ring Up too. No one listening can tell that she knows the answer.

~~~text
     Three calls, none shut

         Up          499 or 511
         Down             512
~~~

She’s lent somebody the minute. She’s moved the certainty to the other end of the line.

## Could we give her a better question?

Let each key ask any fixed yes-or-no question about the order. Put as many keys as you like on the instrument. No secret agreements. I know the girl’s method. I answer truthfully. The hearings are separate. For now there’s no drawing of lots.

[On two or three calls](the-other-side-of-the-board-count.md#why-pay-so-much), either plain member of Up always has to ring. It’s too expensive to ring before the first errand. On plain the first is I. A 1 there leaves four plain houses together even on a known order. They’d all have to ring if the girl rang at this point. If she hasn’t opened, there are six still possible. So she must do II.

Consider the plain one of Up. By the time of the call she’s used both errands. Whatever the order, the first errand gave 1 and the second gave 3. She has either seen plain or kept the letter for later. In all four cases the girl must press the same key. The answer has to tell her which one of Up I’ve marked, whatever I’ve done about Down. Both answers are needed for Up. There’s no room left in them for Down.

The plain one of Down must press a key of the other kind. I can tell the two questions apart, however she words them.

On two calls I know both callers. On three one of those two will still be the only person who could have asked the question I heard. There’s only one extra call to put beside them.

If she keeps **even one** seal, she begins on I. A marked letter needs IV next, to settle Up without calling. The two houses that could be the marked one on Down still need to ask about Down. I shall know the plain one of Up. That’s why the whole bundle has to be opened to help 511.

·

We could change the instrument at **my** end.

Give her just one key. Let me tell her the whole order, by one, two, three or four knocks. She can use the two-call walk. The same key will always have two possible callers.

Three different answers wouldn’t do. With two calls, the only way I could be left in doubt is for the two plain callers to use the same question. Each has the same evidence on its line for every order. That one question would have to let her recover **either** half of the order. Two orders getting the same answer must differ somewhere, and on that line she’d be stuck.

## The red ticket

Put a hundred tickets in a bag. Colour as many as you please red. The rest are green. The girl draws one privately before starting. No peeping, no feeling for the one with the holes. Put it back. Choose the house independently, all fourteen equally likely. I hear one call with no other evidence.

Each ticket buys a **whole set of instructions** for a season. The three-call limit applies to each book separately. The averages below are over the books. You can do the arithmetic by laying out all fourteen houses once against every ticket.

On red, give Up the extra call. On green, give it to Down. Keep my order at 499, 500. There are always 300 calls in the hundred books.

~~~text
     If there are r red tickets

      Up          100 from 511
                    r from 499

      Down        100 from 512
                100−r from 500
~~~

I shall put my penny on 511 or 512 according to the key. I’ll be right 200 times, whichever way you colour the tickets. Nobody can do better at guessing.

But if there’s just one red ticket, on Up alone I’m right **100 times out of 101**. On Down it’s **100 out of 199**. At fifty red I get **two out of three on either key**. We’re keeping an average of four letters sealed.

There’s the difference between asking me to account for my whole afternoon and asking how sure I was when I heard Up.

## Is a fair coin best?

Suppose the girl has any private lottery of instructions, all perfect at finding the house, none spending more than three calls a season. The order is fixed, known to me. I know the lottery but haven’t seen the ticket. How low can she get the chance of my being right on the **easiest question for me**?

Each book must send one plain caller to an Up question and one to a Down question. These kinds of question can’t overlap, even across books. A key always gives the same answer on the same order. On any Up question let me guess the plain one of Up. Likewise on Down. Whatever I do on the other keys I get at least two right per book. There are at most three guesses. At least one question must give me two chances in three or better.

The fair coin attains it. If she wants to return more of the letters sealed, she pays again.

Say she promises an average of at least **six**. A book keeping any can keep at most eight and has to spend the extra call on Down. So at least three books in four spend it on Down. In four books’ worth of Up questions I’m right at least four times in at most five tries. Some question gives me at least four chances in five. Twenty-five red tickets attain it.

More generally, promise an average of **s** seals, between zero and eight. At least s/8 of the weight must go to books that keep a seal. There’s at most 1 − s/8 extra weight for Up. My best chance on the easiest question is at least the greater of

~~~text
        2/3      and      8/(16−s).
~~~

Give red half the weight or 1 − s/8, whichever is smaller. That does it.

All these chances are for a single call from a uniformly drawn house. Suppose I can see the foot of the stool through the window, know who left early, or remember that the last three tickets went on a nail. We’d have another game.

---

[The exchange file](../stage/the-other-side-of-the-board.py) checks all four orders, all the individual walks and every mixture of a hundred tickets. The arguments for other questions and other lotteries are here on the page.
