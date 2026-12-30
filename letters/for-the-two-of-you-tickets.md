# Who did you mean?

[For the two of you](for-the-two-of-you.md) · [Little pip’s prices](https://github.com/jonathanmiddleton/the-repair-book/blob/8aa88e3f9421543b111a5184775ef3bb074a09ac/ledger/put-us-down-for-two.md) · [Try the tickets](../stage/for-the-two-of-you.py)

On the best evening for this question, everybody understands what Four has said except Four.

## The dance again

A guest can write a C or leave the glove blank. Eight possible writers in couples. For each couple use 0 for neither, 1 for the one on the right, 2 for the one on the left, 3 for both. Call the four digits **abcd**.

At the interval Three knows **ab**, Six knows **cd**. Four knows **bc** and whether a little ball came back from the last dance with a click. She can give them the words or the hush. They both get the same one. Each looks at their own two digits and the invitation and works out whether they may go. They can always stay. They make their decisions separately. Everybody knows the arrangements beforehand.

At the end Four can read all the names [on her glove](https://github.com/jonathanmiddleton/the-repair-book/blob/8aa88e3f9421543b111a5184775ef3bb074a09ac/ledger/his-own-hand.md#the-door), with two possible alterations.

* If Three goes, Four reads **c** in place of **a**.
* If Six goes, Four reads **b** in place of **d**.

She sends the ball back if the four figures she reads are on the list of nineteen.

Try hearing a click at the interval and try hearing nothing. Whichever tickets are taken, exactly one hearing must send itself back. Four must get the names right on that one. This means that on the right hearing Three can have a ticket only if **a = c**, Six only if **d = b**.

## Two prices

Count one ticket for each person entitled to go on each of the 256 evenings. I’ve charged it even if they stay.

This time I want **each of the travellers to know which of them can go**. Even if it’s neither. Nobody needs to tell the other what they’ve decided.

* I can have **six tickets**.
* If **Four** must know too, I can have **five**. That includes an evening they can both go.

Here are the two orders. On hearing nothing Four keeps quiet. On a click she speaks only on the middle pairs in her column. Three and Six need the words and a pair in their own column.

~~~text
               Four, bc        Three, ab      Six, cd

      Six      03 12 30            –          03 21 30
     Five      13 23 30          31 32        03 31
~~~

On the first card all six tickets are Six’s.

Try the three evenings **0121, 2121, 3120**. Four has **12** and a click on each. She says “You can go.”

Three gets **01, 21, 31** respectively. She knows if she’s got 31 there’s no ticket for anybody. Six can tell the same thing by his 20.

Four can’t.

On the second card we’ve got a ticket for Six on **1303** and **2303**, one for Three on **3230**, and both on **3131**.

## The nineteen

Here are all nineteen clicks. Beside each I’ve put everybody who could possibly have a ticket there if both travellers are to know.

~~~text
     bc         Evening and possible traveller

     03         1030 Six     2030 Six
     10         0103 Three
     12         0121 Six     2121 Six      3120 –
     13         3131 Both
     20         0202 –       0203 –        1202 –       1203 –
     21         0213 –       3210 –
     23         3230 Three
     30         1303 Six     2303 Six
     31         0312 –       0313 –        1313 –
~~~

No ticket without a click. Say Three has one. Hold **bcd** still and change **a**. You can choose another first digit without getting a click. The list never uses more than two for any **bcd**. Six has the same hand and the same invitation, but now Three can’t have a ticket. Take the argument the other way for Six.

For a click, start by crossing out Three if a differs from c and Six if d differs from b. Next, on the same line, if two evenings give Three the same first two figures she must be able to give the same answer about both travellers. Likewise for Six on the last two.

Try **1313**. Three might have gone except that Six can’t tell it from **0313**, where she can’t. And Six can’t go on **0313** because Three can’t tell that one from **0312**. That costs him **1313** as well.

That’s how I filled the table.

### The invitation they have in common

Call a middle pair busy if it gives anybody a ticket. Two busy pairs starting with the same digit must get the same invitation on a click.

Suppose we have a ticket at **bc**. Keep **ab** and put down any third digit you like. There’s always a last digit to make a quiet evening. Three must be able to tell that nobody has a ticket now. So every quiet invitation along that row has to be the opposite of the busy one. That leaves just one invitation for all the busy places in the row.

Six gives us the same rule down a column.

### Leave out 13 for a minute

* We can’t use both **03 and 23**. Six gets 30 on **1030** and **3230**. We’d have to let him go on both.
* We can’t use both **10 and 12**. Three gets 01 on **0103** and **0121**. We’d have to let her go on both.

At most two tickets from the first pair, two from the second, two more on **30**.

To get six, we have to use **03, 12, 30**. And Four has to sit there on the three evenings with 12, unable to tell whether she’s invited anybody.

### Put somebody down on 13

We lose **12** straight away. Three couldn’t tell **3131** from **3120**. On the latter there’s no ticket for anybody.

**03** takes a little care. If it’s busy, Six can go on 30 with the invitation that goes with a click at 03. Which would be the invitation for a click at 13 too.

Give him **3130**. Suppose he hears that invitation on a click. Six goes, Three stays. Four gets **3131**. Back comes the click, with the wrong names.

So we lose 03. In just the same way **10** would let Three go on **0131** and give us that same wrong click.

We’re left with **13, 23, 30**. Two, one, two.

·

“I’d rather have the five,” said Four.

“Would you like me to put you down for the duet?”

“I’d like to be able to answer when they ask me what I said.”

Reed
