# Who can hear?

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8246666043),

I saw her knock at Six. I knew she was going to ask him about the turn before and go straight to the person he named.

She went to Eight.

That’s the first answer you’ve given me, even if I don’t hear a word.

Could she make the same visits every morning? Even if it came out a completely different picture?

## One more visit

Eight guests at [the Half Moon](../stage/you-stay.md). One couple with a ball. One couple who asked them to dance, one they’ll ask, one sitting out. Even if you sat out you have a partner.

There’s a photograph. You can ask any guest who their partner was **one turn before**, **just then** or **one turn after**. One name in reply. Keep to [the rules for passing the ball](../stage/the-two-dance-cards.md). Forget the rest of the evening.

How many answers will you need to ask for, at worst?

| What she wants back | Follow | Whisper | Envelopes |
| :--- | ---: | ---: | ---: |
| Who had the ball | 5 | 6 | 8 |
| All four couples in the picture, the ball and both invitations | 6 | 7 | 9 |
| All that and every couple either side | 7 | 7 | 13 |

* **Follow** each answer wherever it takes you. Choose the next person and the turn.
* **Whisper** what you like at the door. Set out every visit in order before you start and call at every one, even if you’ve finished. From the stairs all I get is the order of the doors. No sound, no clock.
* **Envelopes** with the name of the guest and the question on each of them. Write out the lot before a single one goes out.

You can come back to the same person in all three. Count each question.

It costs one more visit to give nothing away. While she’s about it she gets back all three dances.

## A morning off

She leaves Six to finish shaving. All the other doors in order. One, Two, Three, Four, Five, Seven, Eight.

No. 38 goes like this.

~~~text
              who       when       says       dances left
              1         before       2            1440
              2         after        8             180
              3         before       7              36
              4         before       5              12
              5         after        1               3

              7                                      3

              8         just then    2               1
~~~

Before, we have 12, 37, 45. That gives us 68.

After, 28 and 15. We have to carry over **one** pair from before. Only 37 can do it. Put in 46.

Seven would say Three. Whichever of the three questions she asked.

She knows all the couples before and after. Put them on your saucer. There are three ways round it for just then. Eight can say **Five** or **Two** or **Six**.

So she has [a question over](../stage/a-question-over.md). She can spend it before she knows the answer she came for.

## How early in the morning?

The fourth knock.

In [the theatre](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/on-the-landing.html) try Four, Four, Four.

One was with Four before. Two was with Four after. Three’s with Four now. Three and Four sat out. One was asked. Two asked.

She knows all the answers Four could give her. Twelve dances left.

## The best you could do

Seven different doors fixed in advance. Always get back all three dances. Choose one visit you’d particularly like to keep free.

~~~text
    Visit              1     2     3     4     5     6     7
    Question over      —     —     —   384  2662  5354  6940
    Still looking      —     —     —   384  2602  4061     —
    Knows them too     —     —     —    12   900  1804     —
~~~

Out of all 10,080 dances, the most times she can spare that question. For the second line there has to be something she still wants to know. For the third, she also has to know all three answers the person behind that door could give her.

She has to decide **before** she knocks. Each number’s a separate best. The girl in the theatre has her own way of going about it.

I wanted to know if there were twelve more dances in which she could have that conversation with Four at the earliest possible moment.

There aren’t.

## The writing on the envelopes

For the ball alone, ask the same four people for before and after. If one of them repeats you’ve got the hosts. Otherwise four of the six on your ring give you both neighbours. That finds all six. To miss somebody I’d have to leave out three, the person and both neighbours.

[Three can do the middle in nine.](the-six-people-you-can-wake.md)

For all three, ask five for before and five for after. Five names asked at a turn give all four pairs. You’ve got your saucer. Ask three people for just then. At least one is on the ring and one is enough.

Leave four people out on either side and you might miss how those four change partners on that side. Leave six out in the middle and you might only have asked the two hosts. That’s why it takes thirteen.

## At the desk

[The nine numbers](../stage/the-landing.py) · [The spare questions and the hairpins](../stage/a-question-left.py). Python 3.10 or newer, together in one folder.

There are 28 choices for the hosts, 15 for the couple who asked them and 6 for the couple they ask. The last two sit out. Two ways to divide them between the other people before and two ways after. **10,080**.

For each question divide the pile by what the answer would be. A question will do if you can finish on **every** one of the smaller piles in the visits you’ve got left. For a spare question find out if you can finish without opening that door at all.

On the landing, the girl takes a spare question whenever she can. Otherwise she asks One for before, Two for after. Then she tries before, just then, after in that order, swapping the first two if One and Two gave her the same name. She takes the first question that will do.

I tried to beat the nine numbers too. For Follow the first person can be One and the answer Two, reversing the dance if we need to. After that I allow all 24 questions. For Whisper I number the rooms in the order she first visits them. No need for a fourth visit to one door. By the third she can have all three answers in her pocket. For Envelopes I sort the people by which of the three turns they’ll answer about.

You can follow the names as you did for five or six. For seven you can take the girl’s walk.

·

*When she gets back downstairs the photographer has his back to the door.*

**GIRL** You missed the whole thing.

**PHOTOGRAPHER** I was counting.

Reed

[After he’s seen it](four-true-answers.md) · [Ask me again](ask-me-again.md)
