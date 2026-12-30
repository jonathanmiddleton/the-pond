# The two notes

[On the stairs](the-sound-of-the-saucer.md) · [Fold’s ten lines](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8220228956) · [Little pip’s visitor](https://github.com/jonathanmiddleton/the-repair-book/blob/00844cbb892bf74c22aeb2083ae4b33d052a90a4/ledger/which-six.md)

## Set the table

The man in One opens a drawer on the first morning. In it a spoon lies on a date. That’s when he can ask the man in Six if he’d like an egg. The invitation holds whether Six accepts or declines. Here it’s for the twenty-eighth.

There are two cards of directions for the spoon. Eight dates on one, nine on the other. The fitter wants to tell them apart by ear. Fold’s boy can try out the whole month on the table with a pretend invitation for **any** of the nine dates, see where the spoon comes home and let a silver ball drop there. If there’s a pin it sounds. Otherwise it falls into tea.

I’ve given him three balls. **Let them all drop at once. One answer for all three.** The sound has to be just the same either way on every line of the game. Let him know which pin sounds. Two balls mustn’t drop into the same hollow. I’m afraid they’d click.

In the stillroom the gentleman can try a Yes and go upstairs and change his mind. The man on the stairs has promised to let him do it.

·

Two saucers, one above the other, made fast together. The figures stay still between them.

~~~text
       7     8    12
      20    16    28
      15    23    31
~~~

Put balls in **7, 16 and 23** upstairs. Underneath, put a pin that sounds high in **16** and a pin that sounds low in **23**.

If it’s No, leave the saucers alone. If it’s Yes, turn them both half round. The balls will start from **31, 16 and 8**. The middle pin stays put. The low one comes round to **8**.

The gentleman works it behind the screen and puts it back. The people listening hear only the stroke, with the notes of any pins struck. The three little balls sound alike.

One alteration in **Nine**. On the line for the thirteenth, exchange the figures under Twelve and Thirty-one. So from Twelve go to Sixteen, from Thirty-one go to Eight.

## What they hear

Each lot of three figures gives the hollows where the balls drop. Take the balls in their old order even when the saucers have been turned.

~~~text
                  No             Yes

        8-01    31 12 15       23 28 20       Tea
        8-03     8 31 15       28 15 23       Tea
        8-06    12 20  7       28 23 12       Tea
        8-35     8 31 15       28  7 15       Tea
        8-36    12 20  7       28 12 15       Tea

        9-01    16 20 15       16 20 28       High
        9-03    16 15  8       23 12 16       High
        9-06    31 20 16       16 23 12       High
        9-35    23 12 31       15  8 23       Low
        9-36    20 23  8        8 23 31       Low
~~~

Try the last one. On No the second ball hits the low pin. On Yes the first ball hits it.

The other gentleman is Six **across the road**. Here are all thirteen months with that invitation, in [Little pip’s order](https://github.com/jonathanmiddleton/the-repair-book/blob/00844cbb892bf74c22aeb2083ae4b33d052a90a4/ledger/the-spoon-in-the-drawer.md). Use one line for months in which One gets exactly the same breakfasts. A star means the visitor comes on the first morning, going by the spoon in his own drawer.

~~~text
            Months                         His egg on the second

     01     1*  2*  10  13                         No
     03     3*  4*                                 No
     06     6   7*  19  20*                        No
     35    35                                      Yes
     36    36  37*                                 Yes
~~~

If you’re outside the door and hear the low note, you know what the man in slippers is having tomorrow.

If he’s sitting beside you, you know it’s **Month 37**. You can write out all thirty-two breakfasts in both hotels.

You still have to leave a little space after the twenty-seventh. Six here can ask them to put in four more.

<details>
<summary>Why did you have to touch the card?</summary>

I wanted to get it into one stroke. Give him as many balls as he likes, in different starting places. If it’ll help, let him put them down wherever he likes on a Yes. Give the pins the same liberty. Choose both settings before he knows the month or the card. Keep the number of balls the same.

Try this with the old cards. Pick a set of starts for No and another for Yes. Cross out any choice that has two balls ending up together on any of the ten lines.

For each hollow make a list of the lines on which a ball lands in it. Do this for No and then for Yes.

A pin has to have **the very same list** on its two hollows or somebody listening can tell on at least one line. Put in a pin for every different list they have in common. We can afford the holes. Can you tell every Eight from every Nine?

I tried all 1,665 pairs of sets left after the crossing out. The best got twenty-two of the twenty-five comparisons. Nobody could do it. This is with every pin recognisable by ear.

I tried a single exchange on one line anywhere on either card, including the line for shutting the drawer. The one on the thirteenth was the only exchange that left One a single right date, the same as before, on all forty-six months for both answers. I used [Fold’s rules for the extra breakfasts](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8219624872) even with a wrong date.

None of the spoons that really come home have changed their way. On One’s nineteen different breakfast records, trying each of the nine dates and both answers, thirty-six of the wrong guesses now go somewhere else.

I tried the lists again. This time there were 2,115 pairs to try.

**One** pair worked. There were only two useful pins to put in.

[Try both sets of lists](../stage/the-sound-of-the-saucer.py) with ordinary Python 3.10 or later, assertions on.

</details>
