# A box of a dozen

*[The play](../stage/the-twelfth-glass.md) · [The letter](../letters/go-on.md) · [Keep his visit a secret](the-boys-ticket.md)*

## A January evening

In the December 1887 *Stores Circular* I found enough lantern slides for a year’s subscription. Here’s a programme made up from the list.

| Mother’s five | Dozens | Aunt’s three | Dozens |
| --- | ---: | --- | ---: |
| The Thames | 5 | The Ducks and the Frog | 1 |
| A day in London | 5 | The Chimes | 2 |
| Queen Victoria | 5 | The Old Curiosity Shop | 2 |
| Ireland, first lecture | 5 | | |
| The Holy Land | 5 | | |

[Rates and long sets, page 51](https://archive.org/details/ArmyandNavyStoresCircular1887/page/n1024/mode/1up) · [Short sets, page 52](https://archive.org/details/ArmyandNavyStoresCircular1887/page/n1025/mode/1up)

**Assumptions.** A single member’s account. One order for each of three separate one-day hires. Every set goes out whole, once. All three dates used. Compare slide hire alone on the same orders, looking back at the end of the year. For the play I take *The Chimes* to be Dickens’s. The listing gives the title. The family, the choice of sets and the game are mine.

The year’s £2, paid in advance, covers the 360 slides. That’s 480 old pence.

I read the day rate as 18 pence per dozen for the first four dozen of an order and 15 pence for each further dozen. So the thirty dozen cost 450 pence plus threepence on each of the first four dozen every night. At most twelve threepences. Start at **486**. For each dozen short of four on any night take threepence off. Two missing means 480.

* Give the ducks a night in January. In February have London, the Thames and both Dickens stories. Everything else in March. One, fourteen and fifteen dozen. **477**.
* Move *The Chimes* to January. Three, twelve and fifteen dozen. **483**.

Just the difference between seeing in the New Year with the ducks and seeing it in with the ducks and the bells.

## The parts

Mother knows the dates of her five. Aunt knows the dates of her three. Both know the rules, the eight titles, the three dates and the promise that every date was used. A listener knows just that much. Everyone’s in on how they’ll play it. They choose their parts before either sees a book.

They talk in public. The lines so far tell the listener who speaks next or that the show is over. Each new line is determined by those already spoken and the speaker’s own book. No signals on the side, luck or help from the boy. The listener has to get the right answer every time, including ties.

**A picture for each different complete conversation.** They’re free to make as many speeches as they like in one picture.

* P means it cost less to **pay separately**.
* T means a **tie**.
* S means it would have cost less to **subscribe**.

### Mother begins

Each long set fills the four chairs of a night on its own.

| Mother | Aunt | Answer | Pictures |
| --- | --- | --- | ---: |
| I used one date. | | P | 1 |
| I used all three. | | S | 1 |
| What did you have in my missing month? She names it. | Just the ducks. | P | 3 |
| Same question. | One Dickens. | T | 3 |
| Same question. | More than that. | S | 3 |

If Mother used just one night, Aunt’s five dozen must serve the other two nights between them. At least three chairs empty. If Mother missed just one night, Aunt must have had at least one dozen then.

**Eleven pictures.**

### Aunt begins

If she had all three stories out together she says so. Her five dozen filled that house. Mother had to fill both the others. S.

Otherwise she says “Go on.” Play the eleven as before.

**Twelve pictures.** In fact if you want the first word to be hers and keep it to twelve, her opening must be a version of that one. She can save her announcement for any nonempty selection of the three dates on which all her stories could have gone out together. The other times she says “Go on.” She gets just those two lines to choose from.

## What the audience can prove

You can check the following on paper or with [the count](lanterns.py).

Keep just seven of Mother’s books. One for each possible choice of the nights she used. And nine of Aunt’s, in packets of three. Read a column down. Figures are dozens. A dot is a pair of books that would leave some house dark.

~~~text
             January    February     March
          I   1 0 0      2 2 3      2 2 3
         II   2 2 3      1 0 0      2 3 2
        III   2 3 2      2 3 2      1 0 0

   miss   I   P . .      T T S      T T S
   miss  II   T T S      P . .      T S T
   miss III   T S T      T S T      P . .
   only   I   P P P      P . .      P . .
   only  II   P . .      P P P      P . .
   only III   P . .      P . .      P P P
        all   S S S      S S S      S S S
~~~

The first column of a packet is its **head**, the other two its **tails**. If two cells share a picture, so must both the corners you get by exchanging the books, wherever those corners are possible. Each speaker in turn, with the same book and hearing the same lines as before, must say the same thing. A first choice between lines by either speaker splits the rows or the columns. Pictures on opposite sides of that split are forever different.

Look first at the six rows above *all*.

* At least three P’s. Take the one on each head in the row missing the same month. Crossing gives T.
* At least three T’s. Take one on each head, cycling through the missing months. Crossing gives a P. The six tails on their own also need three T’s. Each tail has a T and an S in the miss rows. A picture for T’s can use at most two tails, since the rows with their T’s have to be disjoint from the rows with their S’s. With three months at most two different ordered pairs can do that.
* For the same reason the tails need at least three S’s.

If those nine pictures sufficed, every P on each head would have to go with that head’s P in the miss rows. Crossing with either of the other two would produce T. So each miss row has to stay with **every** only row. Mother can’t begin.

The one P on a tail has to go with the P of its head. It crosses either other head’s miss-row P at a T or S in that tail. So Aunt would have to keep the packets together. Each packet needs at least two T’s. Look at its tails, where the two T’s cross at S’s. Separating any packets at the start would take at least four T’s. Aunt can’t begin either.

We’ve run out of first lines. Even if a choice has many lines we can ask for the choice in bits, with the same endings. Even if the first few lines tell us nothing on this little table, there has to be a first one that does.

So we need **ten** already. Put the last row back. Its S on a head can’t be used for any S above it, by crossing at that head. **Eleven**.

<details>
<summary>What if Aunt chooses the first line?</summary>

Suppose she divides any of these nine columns. Group her lines in two to make a split. I claim she needs at least **thirteen** pictures for the whole show in that case.

Call a tail on the opposite side of the split from its head an orphan. Each side with an orphan needs a P beyond those due to the heads on that side, by the same crossing as before. A head with even one of its tails needs two T’s. Pair the tail’s T with the head’s T in the row of the tail’s S.

**Heads divided.** Already three P, three T and five S. Three S on the tails in miss rows and a separate S on the bottom row at a head on each side.

* Orphans on both sides cost two more P.
* With none, each side has a complete packet. We need four T, and four S on the tails in miss rows since the two opposite S’s in each packet can’t share a picture.
* With orphans on just one side we pay an extra P. That side has a complete packet, since none of its own tails has gone across. If the other side has a tail it must be with its head. Four T. If it has no tails we still need three T for all six tails and another for the remaining head or heads.

**Heads together.** The heads cost three P and three T on their side. On the other side at least one P and one T. At least four S altogether. Twelve already.

If the side with only tails needs two T, that does it. Otherwise it has at most two tails, from different packets. So with the heads there is still at least one tail in each packet and there are at least four in all. These columns take at least three P, three T and two S above the bottom row. If we try to get away with just those eight, neither woman can begin, exactly as in the argument for nine. A head and one tail still need two T. Thus at least nine, and the bottom row adds one. On the other side at least one of each kind. Thirteen.

**All nine columns together.** If Aunt’s first real news leaves all nine together, one of her lines still needs eleven pictures. There’s at least one more for anything else she might say. To fit in a dozen all her other news must have a single line with a single possible answer.

Mother can always fill three nights. So that answer has to be S. Whenever Aunt used two or three nights, Mother could also put everything on one night and fill all dates between them. That would give P. Only the three books where Aunt put everything on one night can go into her extra picture.

</details>

·

There really is something else the audience can tell. If Mother asks about January and Aunt says “Just the ducks,” they know which night [the boy](the-boys-ticket.md) went.
