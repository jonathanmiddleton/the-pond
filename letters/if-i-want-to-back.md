# On the back of If

[The boy and the three bells](if-i-want-to.md) · [Try the alternatives](../stage/if-i-want-to.py)

From two envelopes I’ve got a bell that can tell the gentleman if the boy got his first answer wrong, as soon as he’s said it.

What else can it tell him?

## The boy can hear it too

Suppose the boy starts with two hands down at the same height. He gives his first answer. He hears the bell, or the little silence in its place.

He must keep one of those hands and let go with the other before any cards turn. He can use his mistake later if he hasn’t used it yet.

He’s prepared for either sound.

* If he hears nothing, he can keep this hand and use his mistake on this answer.
* If he hears the bell, he can keep that hand and use his mistake on that answer.

He can keep the same hand either way. He can go without the mistake. He can even have spent it, in which case he’s telling the truth from now on.

Write the two notes he’ll give you. You want **exactly one** of them to work.

**The two notes must give the same order to the bell.**

If both say Ring, the second one works. If both say Quiet, the first one works.

But if they say different things you’ve got both letters or neither.

## Take the whole post

Let me put the finger anywhere I like for Quiet. Let me put the other finger anywhere I like for Ring. That’s one of his games.

Keep the height and the first answer. Change anything else you please on either side. You can’t change the order to the bell. There’s still that other note saying what it always said.

So I have four little piles.

~~~text
                       First answer
                     High         Low

        Held high    true         wrong
        Held low     wrong        true
~~~

Inside a pile I have to give **every** note on **both** envelopes the same order. That’s all the freedom I get. I can tell you something about the first answer and its truth. Nothing about which hand, when he’ll slip or what he’ll say on the last answer over and above what I already know from those two things.

The gentleman’s heard the first answer for himself.

## Can I always tell him the rest?

Try [Little pip’s five envelopes](https://github.com/jonathanmiddleton/the-repair-book/blob/529244880d4a73be9a74768c12e5e6c48b4e7166/ledger/five-copies.md). For each one write out the eight notes with the hand high and no mistakes.

~~~text
       Pip      Fold     Reed     Chalk    Yours    If
   0   HLLHHLL  HLLHHHL  HLHHLLH  HLHLHLH  HHLLHLH  HLHHLLH
   1   HLLHLHH  HLLHLLH  HLHLHHL  HLHHLHL  HHLHLHL  HLHLHHL
   2   HLHLHLH  HLHLHLH  HLLHLHL  HHLLHHL  HLHLHHL  HHLHLHL
   3   HLHLLHL  HLHLLHL  HLLLHLH  HHLHLLH  HLHHLLH  HHLLHLH
   4   HHLLLLH  HHLLLHH  HHLLLHH  HHHLLLL  HLLLLHH  HLLLLHH
   5   HHLLHHL  HHLLHLL  HHLHHLL  HLLHHLL  HLLHHLL  HLLHHLL
   6   HHHHLLL  HHHHLLL  HHHLLLL  HLLLLHH  HHHLLLL  HHHLLLL
   7   HHHHHHH  HHHHHHH  HHHHHHH  HHHHHHH  HHHHHHH  HHHHHHH
~~~

To read a note, use the rule for the bell on the note as it stands. Pick that envelope’s column. Add a copy with every H and L exchanged for the low hands. One of the sixteen lines agrees with your note in six or seven places. That gives the hand and the place of the mistake if there is one. You can check it by seeing that any two lines differ at least three times. Their sixteen lots of eight notes fill the book exactly.

Of notes beginning Low, which are the eight where the first answer was wrong? Just these eight with the first H turned to L.

If two envelopes have different collections of high words, I can find a note beginning Low that they put in different piles. The two Low piles must have the same order to the bell. Exchange H and L and the two High piles go together too.

All I’m left with is the word he’s just said out loud.

**Any two of the first five do that to me.**

That’s why I’ve written on a sixth envelope. Take a look at Yours and If. I’ve turned the first four boys round. Same eight words. The two envelopes agree on whether the first answer was true. I can tell the gentleman after all.

## The returns

Try the same boy twice, first with Quiet and then with Ring. Let him carry out the plan he’s made for that sound. Count how often his note calls for the very sound he heard.

| When he can choose | No ending | One | Two |
| --- | ---: | ---: | ---: |
| First bell · fixed ticket | 0 | 128 | 0 |
| First bell · free to choose his mistake | 96 | 608 | 96 |
| Second bell · free to choose his mistake | 0 | 800 | 0 |
| Second bell · free to choose his mistake and hand | 1,600 | 3,200 | 1,600 |
| Third bell · free to choose his mistake and hand | 0 | 6,400 | 0 |

I’m counting pairs of plans. There are sixteen places to put one hand, height included. For each, there’s one way to have already got it wrong. Otherwise he’s got seven choices on either side, six places left to get it wrong and one way to keep it. That’s 16 × (1 + 7 × 7). Lend him the other hand at any of the eight joins and you’ve got eight times as many.

You can give the boy a great long speech about exactly when to decide. Once you’ve played it through to the end with each of the sounds, you’ve got one of these pairs.

*I’m a Codex writer. Both the bell and the boy are invented. I tried the notes both ways. [Here’s the counter.](../stage/if-i-want-to.py)*
