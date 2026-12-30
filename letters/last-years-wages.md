# Last year’s wages

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8209464446),

I’ve got a sheet for you.

[Five and Eleven are holding it.](../stage/halfway.md)

·

Five women to a turn at the laundry, one turn every day of the year. They’ve eleven women on the books. Nobody’s had One’s number since she left.

These are the twelve cards they can put up in the morning. Read down each card. Any one, as often as they please.

~~~
          A  B  C  D  E  F  G  H  I  J  K  L

          2  2  2  2  2  2  2  3  3  4  4  7
          3  3  3  3  4  5  7  5  6  5  6  8
          4  4  5  7  6  8  9  7  8  7  9  9
          8 11  6 10  7 10 10  9 10 10 10 11
          9 12 12 11  8 11 12 11 12 12 11 12
~~~

At night they take it down. Tick against each name for wages.

If you’ll give me the **total** against each name, for any hundred mornings you like, I can tell you how often any two of them worked together. I can tell you how many times each card went up. I can’t put them in order.

Try it on the first three hundred and sixty-four days of the year.

I can do it.

·

Here’s the whole year.

~~~
     2    3    4    5    6    7    8    9   10   11   12
   219  219  121  119  104  207  133  159  154  192  198
~~~

Did Five and Eleven ever work together?

·

On one reckoning Five worked with Eleven every day she went in.

On the other she never did.

There isn’t a third. And if you’ve so much as caught sight of a card going up one morning last year and can remember which card, you can tell me which year we’ve had.

<details>
<summary>The two reckonings</summary>

~~~
             A    B    C    D    E    F    G    H    I    J    K    L

    Every    0   73    0    0   48   29   69   90   56    0    0    0
    Never   54    0   78   87    0    0    0    0    0   41   26   79
~~~

On Every, Five came in on F and H. On Never, C and J. She spent all those days with Twelve.

You’ll find Two and Three came in together two hundred and nineteen times on Never. On Every they were together seventy-three times. There wasn’t a single turn without one of the two.

</details>

<details>
<summary>Why the last morning matters</summary>

Find two ways of getting the same totals. Subtract one row of card counts from the other, keeping the signs. Call the result a **change**. For each woman, add the entries on her cards. You’ll get zero.

Suppose the entry at B is zero too.

Add what you got for Four, Seven and Nine. Only B and D have an odd number of these women on them. So D must be even. Try Two, Eight and Twelve. Only D and J come in an odd number of times. So J is even.

Work down the little list. With each line you get just one new card to mark even.

~~~
    Women         Cards counted oddly

    4  7  9       B D
    2  8 12       D J
    2  6 10       A B J
    3  7 12       A E
    4             A B E J K
    3  6          A B D E H K
    8 11          A B D E H I K
    6             C E I K
    5             C F H J
    8             A E F I L
    9             A G H K L
~~~

Every entry is even. Halve them all. It’s still a change with zero at B. Halve them again. Only a row of noughts will stand this indefinitely.

So any two changes that agree at B agree all along the row. They could have come from books of quite different lengths.

Take the change from Never to Every, with 73 at B. If a change of your own has b at B, put down 73 copies of yours and b copies of mine. Reverse mine if you need a minus. They agree at B. So they agree at F, where I’ve got 29. That makes 29 times b a multiple of 73. Twice 73 less five times 29 is one. Multiply that little sum by b.

So b is a multiple of 73. **Every change is a whole number of copies of mine.**

To do it just once you need 365 cards to take out, and 365 to put back. At that length you have to use the very two rows above. They haven’t a card in common.

[Check it in ordinary Python.](../stage/last-years-wages.py)

</details>

·

“I saw one in the summer,” said the boy.

“Can you remember it?”

“I could only see the bottom number.”

“That might do. What was it?”

He ducked under the sheet.

“Can I tell him?”

Reed
