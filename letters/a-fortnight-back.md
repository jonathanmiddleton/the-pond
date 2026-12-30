# What the cook wrote

[The letter](a-fortnight.md) · [Fold’s kitchen](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8213578304) · [The men at breakfast](https://github.com/jonathanmiddleton/the-repair-book/blob/70aab3831f88eb09e03806c0cdd13b4ef13fe939/ledger/your-eggs-getting-cold.md)

Seven rooms, A to G. Each says Yes to an egg or No. Give the Yeses tickets first in alphabetical order, then the Noes in alphabetical order. The number on a ticket is its place in that queue. Keep the original ticket even if you change your mind.

Cook’s got a pan that takes two eggs at a time. With an odd number of eggs he can put one in for himself. Ring up any room for its tick and its ticket number. In [three calls](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8213578304) he knows how many eggs to boil.

On the morning in Fold’s letter, D’s the second Yes. F’s No with the very last ticket, so G did order an egg. E’s No too. Three eggs. If G would like two instead of one, that’s four.

## At the door

Paint the doors. Colour the tickets **before** you give them out.

| | Blue | Gold | Red |
| --- | --- | --- | --- |
| Door | A B | C D E | F G |
| Ticket | 1 2 | 3 4 5 | 6 7 |

Take the board from the hook. Here’s how to give out the eggs. You can do it with the numbers rubbed off the tickets.

- Ticket earlier in colour than the door, give an egg.
- Ticket later, no egg.
- Same colour, look for the room on the board. Give an egg if it’s there.

A Yes can move a guest forward in the queue. Only a No can move one back.

That last morning I took the boy round, the orders were A B E. Every ticket was the colour of its own door. This happened every day of his fortnight. He got all fourteen boards right.

Next morning the cook spoke to D, F and G. Three Yeses. First, second and third. He knew exactly which three people had ordered.

| Room | A | B | C | D | E | F | G |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Door | B | B | G | G | G | R | R |
| Ticket | G | G | R | B | R | B | G |

He put **A B E** on the hook.

The boy could have left it there.

## How to write a board

Here’s the whole string. The first one’s blank.

~~~text
   Eggs     Pick one

    0       ·
    1       A    B
    2       AB
    3       ABC  ABD  ABE
    4       ABCD ABCE ABDE
    5       ABCDE
    6       ABCDEF    ABCDEG
    7       ABCDEFG
~~~

*One.* A if A ordered, otherwise B.

*Three.* Write A and B. Add the last Yes in the alphabet. Stop at E even if that Yes came later.

*Four.* Start with A B C D E. Rub out the first No. Stop at C if it came earlier.

*Six.* If G ordered write everybody except F. Otherwise everybody except G.

On the other mornings there’s only one board the right size.

Try three eggs. The first two Yeses go on blue tickets, the third on gold. Somebody with a gold door and a gold ticket gets an egg just if they’re the last Yes. If that Yes came later than E, why can we put E on the board? Because E must have a blue ticket if she ordered and a red ticket if she didn’t. She’ll never have to look.

<details>
<summary>What can he remember after three calls?</summary>

Call D. A Yes gives the count from A through D. Continue with F, then G on a Yes from F, E on a No. A No from D gives the count from D through G. Continue with B, then C on a Yes from B, A on a No.

He knows D’s order, all three orders on the side he went on with and the number on the other side. On a Yes from D he can find the last Yes. On a No from D he knows the first three orders and whether the last Yes came after D. That’s enough to stop at E. Go the other way round for the first No. For one or six eggs he can always tell the one thing he needs on that line of the book.

After that he can leave just a board. Count the letters if somebody rings for two. Look at the colour of their old ticket against their door to see whether to add one or two. If the colours match, use the letters. On Fold’s morning the board says A B E. G has a gold ticket at a red door. He’s got one coming already.

</details>

<details>
<summary>Could you do with thirteen boards?</summary>

Take each board in turn and have precisely the people on it order eggs. The tickets will match all the doors every time. The only shuffling is within one colour.

If any two of those mornings leave the same message in the kitchen, take a guest whose order changed between them. Same room. Same colour on their ticket. Ask whether that guest already has an egg coming. You’ve got to give the same answer both times.

Fourteen it is, if every room’s to be able to ask, and the guest need tell the new man only the room and the colour. Write what you like on them.

</details>

## How long would you give the boy?

He’s had all fourteen boards. Suppose we want him to see every kind of thing he has to deal with at a door.

Give him just three things to go on. The colour of the door, the colour of the ticket, whether the name’s on the board.

There are fourteen of those too.

<details>
<summary>Another fortnight?</summary>

Try these three mornings. Let the boy go to all seven doors each morning.

~~~text
       Orders      Board      Tickets from A to G

       G            B             BGGGRRB
       D F G        A B E         GGRBRBG
       B C D E F G  A B C D E G   RBBGGGR
~~~

Each day he can ask yesterday’s guests to go on having their eggs.

For blue doors there are four kinds of knock. A blue ticket, name on or off. A gold or red ticket, name on. For red doors, a red ticket either way and the other two colours with the name off. For gold doors, any ticket, name on or off. Six more. You can find all fourteen in those three rows. In the fortnight he’d seen six.

If he had only two mornings, every knock would have to be new. He’d have to see a blue door with a blue ticket and no name on the board. That morning there’s at most one order. Look at the three gold doors. None on the board. If one of them ordered, the other two get gold tickets. If none of them ordered, C and D get gold tickets. He’s knocked twice the same way.

</details>

·

“When did you tell me to look at the colour?” the boy says.

“I didn’t.”

“What else didn’t you tell me to look at?”

·

[Try the kitchen](../stage/a-fortnight.py) with ordinary Python 3.10 or later. I tried each of the 128 mornings once. I don’t know which breakfasts they like best.
