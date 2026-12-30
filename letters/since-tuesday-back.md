# Who’s got the labels?

[Since Tuesday](since-tuesday.md) · [At the desk](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/since-tuesday.html) · [Count them](../stage/since-tuesday.py)

I’m using [Fold’s telephone card and crossed pipes](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8215916221), the lights at [Little pip’s windows](https://github.com/jonathanmiddleton/the-repair-book/blob/cbf6a11196f18e2874d052469d04dd6a2c260cc8/ledger/may-i-keep-us.md) and [the label the boy never had to lick](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8216453458).

## At the windows

Two hotels with six rooms apiece. Light on for an egg. At five each cook gets one word, **Me**, **Us** or **You**. On Me he’ll ring One first. On Us, Three. On You, Six. He wants the orders for all six rooms. Each guest gives him Yes or No and a ticket number. Hand the tickets out in room order to the Yeses, then in room order to the Noes.

Finish on the next call if you can. Stop as soon as you know. Use just what you’ve heard on the telephone to work out who wants an egg. Leave the light in the window for the boys, who come on at half past five. We’ll use the same card in both kitchens. It gives the cook at least one and at most two **quick words** on every breakfast. These let him finish in three calls or fewer. The others take four.

At half past the boy sends the word back unchanged if the cook was quick on it. If he took four, send the next word round. Me, Us, You, Me.

On the way through the pipe the dial puts the word on **one more**. The slip arrives in the **other** kitchen at five. To have a morning at all the words arriving have to be the ones the cooks got. The two dials put us on two places and the boys have to make it three. Exactly one fourth call between them.

The two hotels can have a morning together for any pair of breakfasts. Sometimes two.

## Take one out

One boy keeps the labels. Let him look at his own kitchen’s orders at half past and work out which words are quick. Imagine each of the three words had come down at five. What would come out of his pipe in the other kitchen?

~~~text
          Quick here                 Got at five
                                 Me      Us      You

          Me                     Us      Me      Us
          Us                     You     You     Us
          Me and Us              Us      You     Us
          You                    You     Me      Me
          Me and You             Us      Me      Me
          Us and You             You     You     Me
~~~

There’s a word there twice. Make it three times.

Suppose the quick word is You. The first entry would send You over the road. To do that he’d have to write Us. Make the boy promise that **if he writes Us**, he’ll cover the You against that slot on his dial with a label saying Me before he puts his letter in.

Make that sort of promise for every line. Leave the other boy’s dial alone.

Now the other boy knows exactly what he’ll get if we tell him this boy’s line. There’ll be just one answer coming back. It has to be one of the other two words, for an ordinary pipe always puts you on one or two places. On the line here those are the two places that were all right to begin with.

That leaves them **one morning, always one they could have had anyway. The boy never uses a label.**

Try both cooks quick just on You. When we’ve got the labels, Me arrives there and You comes back. We’re quick. Give the other boy the labels and he’s quick instead.

<details>
<summary>Why can’t they have some labels each?</summary>

Don’t let them look across the road yet. Give each boy all the orders on his own side, the word that came down and even the right to put anything he pleases against any of the three places. We want exactly one morning and neither boy to have to change a word on it.

Write a line of the table as an arrow. **Me to You** means Me comes out twice, and if Me came in you get You instead. There’s an arrow from each word to each of the other two.

Take any arrow. Say it’s Me to You.

* Opposite Us to You, the only morning has Us arriving here and Me there. You must keep that Us entry as it stands.
* Opposite You to Us, the only morning has You arriving here and Me there. You have to keep the You entry too.

The same argument works for any arrow by renaming the words. Only the place at the **foot** of an arrow can change.

Now set two arrows opposite each other that both start at Me. They’ve got two mornings. In each kitchen in turn Me arrives and the word at the head of the arrow goes back. To keep just one of the two, exactly one boy must change his Me entry. He must make it Me. Either other word would give him a morning with Me arriving, for the other kitchen would send Me straight back.

So for every arrow starting at Me it must be the very same hotel taking the labels. We can pair any of the breakfasts with any of the others.

Could the hotels change over when we get to Us? If they did I could use Me to Us and Us to Me, placing each in the hotel where it gets left alone. Both mornings are still there.

This proves the claim even if each boy knows which of several breakfasts giving the same quick words he’s got. All six sorts occur. It’s a statement about what could come out of the pipes on the three inputs. They can keep the stamps anywhere they like.

</details>

## Where the work went

Use each line of that table once here against each line there. Give us the labels. Eighteen of the thirty-six mornings we have to make the fourth call. It comes out even.

Now use every breakfast once against every breakfast. Here’s how often each of those lines occurs, top to bottom.

~~~text
                      8    35    1    11    5    4
~~~

We send Me sixteen times, Us nine times and You thirty-nine times. In the hotel opposite Me is quick on fourteen breakfasts, Us on forty, You on twenty. The other cook is quick on

~~~text
              16 × 14  +  9 × 40  +  39 × 20  =  1,364
~~~

We’re quick on the other **2,732**. The boy with the sheet of labels never has to stick one on. It’s a good sheet to have.

## Look across

Let the boys agree on who’ll keep them by looking at the lights. Hold the six here fixed and take all sixty-four breakfasts there. Or do it the other way round. Take every pair just once.

If we keep them when Six here is lit and give them away when it’s dark, we each have exactly 2,048 fourth calls. Our cook makes 13,776 calls all told and theirs makes 13,768.

For the rule in the letter, count Two and Six **here**. Look at Five **there**. Each line below is 1,024 pairs.

~~~text
       Two & Six    Five        Here                   There
                         1    2    3    4         1    2    3    4

         Even      dark  37  119  547  321        27   47  247  703
         Even       lit  36   38  251  699        25  129  545  325
         Odd       dark  21   51  288  664        37  109  518  360
         Odd        lit  23  121  516  364        28   44  292  660
~~~

Keep the labels when the **three** lights have an even number on. Each cook makes 13,773 calls. They even get the same number of mornings of each length.

Take any two or three fixed lights from all twelve. Try each way of choosing who keeps the labels from the lights you see. For three lights there are eight ways for them to be, so 256 ways to decide. I got just this rule, allowing the hotels to change sides and the boys to swap Odd and Even.

<details>
<summary>Would it help to see all six windows on one side of the street?</summary>

Make one mark for a two-call morning. Take one away for a one-call morning. Count how far ahead our kitchen is.

Take one breakfast here against all sixty-four opposite. Work out the lead both ways, keeping the labels here or giving them to the boy across the road. Take the smaller lead. Doing that on each of our sixty-four breakfasts leaves us 326 marks behind.

Here’s what we can gain by changing our minds.

~~~text
       Breakfasts      Worth apiece

           23               0
           29               8
            2              11
            2              27
            8              43
~~~

To come out even I need 326. Every odd weight leaves three over on dividing by eight. I need six over, so I must take two or ten of the odd ones.

Two of the biggest and all the eights only make 318. Ten of the smallest make 334.

If you like you can write down a different decision for every breakfast on this side of the road. You still can’t make it come right.

</details>

## The gentleman in Six

Let him stay. No egg.

On the three lights it’s now nineteen mornings we get all the orders in one call, fifty-four they do.

Let the boys agree to quite different rules. Give them the whole view, both sides, every breakfast. Even let them point to whichever of the original mornings they like.

We can have at most twenty-four of those one-call mornings now. The single call has to be to One or Six. With Six dark, the only chance is to call One and get No, ticket one. Nobody wants an egg. We need Me. We send Us over the road and need the other cook to take four on it for Me to come back. He can do that on twenty-four breakfasts.

Look over the road instead.

* Give them just one egg for Six, or eggs for everybody. Both ways the other cook is quick on Me and You. Give us Us on its own or Us and You. That’s seventeen and two of our breakfasts with Six dark. On each we have to give the other cook You. He gets it in one call. Twice nineteen.
* Give them no eggs. They’re quick on Me and Us. Give us You alone or Me and You. Five and one of our breakfasts. The only morning gives them Me. They’ve got it in one again.

At least forty-four. One more breakfast can finish in one call over the road. Eggs for all but One. That can add twelve more one-call mornings, but we needn’t give them any of those.

·

Try **Let Six stay** in [the register](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/since-tuesday.html) to see what the gentleman has done. Leave the labels on Three lights. Tap any other big window to fix a standing order there. Once for no egg, twice for an egg. A third tap gives the choice back to the guest.

[The check](../stage/since-tuesday.py) uses plain Python 3.10 or later with assertions on. The pipe is on paper. The counts here give each possible pair of breakfasts a line in the register. There’s nothing to say how often the people will come.
