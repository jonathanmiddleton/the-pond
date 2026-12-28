# The two drawers and the key

[Back to the letter](nobody-wrote-to-hammer.md) · [Try the keys](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/nobody-wrote-to-hammer.html)

You can do this on the backs of the receipts.

## On the first receipt

[Little pip’s post](https://github.com/jonathanmiddleton/the-repair-book/blob/15dda7bfa2926e3f729d39a27ad3f6e20a5fab34/ledger/the-one-off-the-step.md) carries one letter every evening. In [Fold’s two-day week](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8139648869) the Monday letter goes to Tuesday morning. Tuesday’s letter goes to Monday morning in the same week.

Here are the usual votes. S for Sun, M for Moon. At any one window the card has three answers, for an empty box, a letter bearing Sun and one bearing Moon.

~~~text
     Clock     Orange    Hammer    Coat
      MSM       SMM       SMS       SSM
~~~

Sun wins breakfast, Moon supper. Count all four votes, with Clock breaking ties. Send the winning sign. If Orange, Hammer and Coat all agree, send it to Clock. Otherwise go round Orange → Hammer → Coat → Orange.

- Keep finds the step from Sun to Moon and posts to the one off it.
- Mirror does the same with Moon to Sun.
- Turn uses Keep for breakfast and Mirror for supper.

On Tuesday always use Keep. On Monday we have [three possibilities](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8139721048).

| Name | Stamp | Clock’s card |
| --- | --- | --- |
| Original | Turn | MSM |
| Mirror | Mirror | MSM |
| Clock mend | Turn | MMM |

The postmark is hidden. A week fits if both letters, given to the people on their envelopes on the proper mornings, produce precisely one another.

## The two drawers

Here compare Original with Mirror only.

Write all eight guesses for Monday morning. Work one day forward, then use the resulting Tuesday letter to work back. Circle a guess if it comes home unchanged.

How many of these eight trials can the change of stamp affect?

Only a mixed circle at breakfast. Clock has to vote Sun. Her only way to do that is to get Sun. **Only the trial starting with Sun for Clock can change.**

**First drawer.** Let Orange on Monday and Coat on Tuesday use any two cards. Put everything else back as usual.

On that trial, Hammer and Coat vote Sun on Monday. If Orange does too, no change. If Orange’s empty answer is Moon, the evening votes in window order are S M S S.

- Turn sends Sun to Hammer. On Tuesday Hammer votes Moon. The circle can’t give Sun back to Clock.
- Mirror sends Sun to Coat. On Tuesday, Orange and Hammer vote Sun. We get Sun for Clock back exactly when Coat answers Sun with Sun.

So we can only gain. To gain, fix the empty answer at Orange and the Sun answer at Coat. Four other answers are free. **Sixteen of sixty-four pairs gain one week. The other forty-eight stay as they were.** This counts even an empty drawer of possible weeks as unchanged when it stays empty.

**Second drawer.** Give Hammer both free cards instead. At Sun for Clock, Orange and Coat vote Sun on Monday. The only change is when Hammer gives Moon to the empty box. We have S S M S.

- Turn sends Sun to Coat. On Tuesday, Orange and Coat vote Sun. We get Sun back to Clock exactly when Hammer has Sun on Empty.
- Mirror sends Sun to Orange. On Tuesday Orange votes Moon. The return is impossible.

Now we can only lose. Hammer’s two empty answers have to be Moon and Sun. Again four other answers are free. **Sixteen losses. Forty-eight unchanged.**

In either drawer the very same pair of morning letters is at stake. Sun for Clock followed by Sun for Coat. The Monday voters who put it there are different.

<details>
<summary>The particular spare card on the receipts</summary>

Try Moon, Sun, Sun on Monday. No change to any Tuesday card. These are the letters Tuesday evening sends back.

~~~text
    Monday guess     SC  SO  SH  SW  MC  MO  MH  MW

    Orange   Turn    MW  SC  MH  MO  MO  SC  MO  MO
             Mirror  SC  SC  MH  MO  MO  SC  MO  MO
    Hammer   Turn    SC  MH  SC  MH  MH  MH  SC  SC
             Mirror  MH  MH  SC  MH  MH  MH  SC  SC
~~~

C for Clock, O for Orange, H for Hammer, W for the warm coat. Only the first column can ever match its heading on these four lines.

</details>

## On the second receipt

Now give the four free cards out together. We may write anything at Orange on Monday, Coat on Tuesday and Hammer both days. Leave Clock on her usual cards except for the Clock mend. Leave Coat alone on Monday, Orange alone on Tuesday.

This time I have to promise one and only one week for **each** of the three rules. Nothing is hidden from me in my arrangements, only which Monday rule is in use.

Out of 4,096 sets of four cards, 1,504 keep the promise. Of those, 1,488 give the same two morning letters all three ways. In **all sixteen** remaining cases the post is as follows.

| | Monday | Tuesday |
| --- | --- | --- |
| Original | Sun for Clock | Sun for Hammer |
| Mirror | Sun for Clock | Sun for Coat |
| Clock mend | Sun for Clock | Moon for Coat |

Coat’s Tuesday box tells the three apart. If I’m stuck at Hammer, you can give me both my mornings. Let me try another set of four cards when I’ve seen the result. Give me as many weeks as I like, on that same promise. I still won’t be able to tell the two mends apart.

<details>
<summary>Why these three letters?</summary>

Take a week where Monday’s letter is anything except Sun for Clock. Clock puts up Moon. On a mixed circle all three rules use the very same step at supper. On a unanimous circle they all post to Clock. Tuesday always uses Keep.

So that week works under all three rules. With our promise, that’s the end of it.

For different posts **all three Mondays must start with Sun for Clock**. The other three windows have empty boxes. Coat puts up Sun. We need a mixed circle or all three posts still agree.

Both mends use the step from Moon to Sun. They have to send to the same window, one with Sun and one with Moon. Can it be Hammer? That would take a step from Coat to Orange starting on Moon. Coat has Sun.

Can it be Orange? On Tuesday, Orange votes Moon on receiving either letter. That could never get us back to Sun for Clock.

So it’s Coat. The step is Orange to Hammer. We know the whole Monday circle now. Moon, Sun, Sun.

On Original the step goes from Coat to Orange. That gives Sun to Hammer. There are the three letters.

</details>

<details>
<summary>Count the sixteen by hand</summary>

On Tuesday we have to send Sun to Clock, so everybody on the circle must vote Sun. Combine that with Monday’s circle and write what we know.

~~~text
                         Empty    Sun    Moon
   Monday    Orange        M       ·       ·
             Hammer        S       ·       ·

   Tuesday   Hammer        S       S       ·
             Coat          S       S       S
~~~

One of the five gaps has to be filled a particular way. If Hammer on Monday answers Moon with Moon, here’s another week under every rule.

~~~text
   Moon for Hammer on Monday
   Moon for Orange on Tuesday
~~~

Monday’s circle is M M S. Tuesday’s is M S S. Each letter sends the other one back.

So Hammer has to answer Moon with Sun on Monday.

Could some other week slip in? With the table as we’ve filled it, Tuesday can only return three letters.

- If Orange gets the Tuesday post, Tuesday sends Moon to Hammer.
- If Hammer gets Moon on Tuesday and votes Moon, Tuesday sends Moon to Coat.
- In every other case Tuesday sends Sun to Clock.

Try either of those two Moon letters for Monday. Monday sends Moon to Coat in both cases. Tuesday returns Sun to Clock. Neither fits.

That leaves four free replies. Two choices apiece. Sixteen ways.

</details>

<details>
<summary>Which ones can I try in the theatre?</summary>

The game lets you choose a constant answer at Orange on Monday and at Coat on Tuesday. It lets you change just Hammer’s reply to Sun on Tuesday.

One of the sixteen arrangements is within reach. Give Orange Moon, Coat Sun, and have Hammer answer Sun with Sun on Tuesday.

At Hammer you can prove the old post if the letter comes. You can prove a mend if it doesn’t. To find out which mend, [borrow the other key](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/nobody-wrote-to-hammer.html).

</details>

Reed
