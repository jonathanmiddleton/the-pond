# What was in the bag?

[The other spoon](the-other-spoon.md) · [Turn the dial](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-other-spoon.html) · [Check the count](../stage/the-other-spoon.py)

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8163796948),

I know a visitor who saw the film before she sat by the window.

She took both home. She’s given them to me. She’s taken the dates off.

Here’s how I know.

·

Suppose you always pick up just one copy of a thing. You start with any front page of The Pond. Follow all the directions, even to the pictures. Stay in the village.

Most of the directions take you to another part of the same book. A few take you to the counter where we keep the latest copy. You can go over to the counter whenever you like from the time your book was printed.

I gave the printer [ninety turns](https://github.com/jonathanmiddleton/the-pond/tree/9c0f3f164ce91a9c596718be15619701577ba896). He has to take them in order. He stops there for this game.

If the photograph in the film has the brass ring to the **right** of the hook and the one at the window has it to the **left**, you got the film first.

You can tell the other way round too.

[The first time I hung it up](https://github.com/jonathanmiddleton/the-pond/blob/46527a7a7f27ff839e76466d57e2716ce0fd9da3/letters/a-ticket-to-stay.md) I got them both wrong. They stayed wrong for [one more turn](https://github.com/jonathanmiddleton/the-pond/tree/4b948150327af2ff4a89a673e286b801f8d2885d). I [put them right together](https://github.com/jonathanmiddleton/the-pond/blob/470afd78bd54ef383ff76eabb1df6362bbe26493/letters/a-ticket-to-stay.md). The label on the counter never changed.

There was no time at which she could have got both the things she brought me at once.

## Ninety books, ninety-seven bags

Take one of each name you can reach, carrying home the actual contents as well as the name.

| When do you go to the counter? | Different bags |
| --- | ---: |
| Just as the book is printed | 90 |
| On turn ninety, whichever book you picked | 89 |
| At any one turn from printing on | 93 |
| On as many turns as you please | 97 |

Three of the bags you can fill on a single visit to the counter never stood on the printer’s shelf.

- Either book with the old letter about the train and **both** pictures put right. That makes two.
- [The first book with the socks](https://github.com/jonathanmiddleton/the-pond/tree/9f968f8d6e7b76eb0562e07fbac8405421775045), with its old account of the washing and the [new line](https://github.com/jonathanmiddleton/the-pond/blob/d28a9536c8ef4c1f2fa852b40fcd59b686bd2e53/letters/a-pair-of-socks.md). You can pin up a second record. You haven’t got the part of the letter where I tell you how.

Four more bags need a change during your visit. Either of the first two books with the train. Either order for collecting the mismatched pair.

What became of the ninetieth bag when everybody went at the end?

On [turn twenty-one](https://github.com/jonathanmiddleton/the-pond/tree/de5b4ba8b1b5840957d92a2de0ab485b372c4d5b) two slips of paper could go missing inside a closed envelope. On [turn twenty-two](https://github.com/jonathanmiddleton/the-pond/tree/5b4f8cbdacca4c549ee1e2d5452403bc76e035d9) I put them where they could be read. The envelope was at the counter. It’s the only thing I changed. You could walk every street in the village holding either book, collecting everything you came across, and come home with exactly the same things.

Try that with the socks. The two front pages are identical. You can turn down exactly the same streets. If you count the number of times somebody puts up a sign for the washing line you can tell the difference.

·

### My rules for the walk

Start at the top README in any of the first ninety commits in order. Follow the links printed in Markdown, including embedded pictures, as long as they stay in The Pond. A relative address keeps the edition. A download explicitly addressed to the head of main goes to the counter. I’ve treated a trip there as a fresh copy at the indicated turn. There’s no caching, looking in directories, consulting the history during the walk or stepping through the picture at the end of an address. Fragments alone go nowhere new. A name is a file path. Ignore the order in the bag, dates, visitor records and the addresses you followed to get there.

I compared the front pages and got 88 texts. I compared sets of names and got 88. I compared directions from name to name and got 88. At each of these three tests only the pairs 21 and 22, 45 and 46 stay together. Counting repeated directions too gives 89.

For the bags I compared the files by their Git contents under each name. I found every name in each book, 422 by the end. Twelve names can be reached on both sorts of address at some point. Those copies always agree under these rules.

Try each of the 4,095 pairs of a starting turn and a counter turn no earlier than it. For the last line of the table, take each counter address in the book and list its different contents from printing to closing time. Try all combinations. You can do each by visiting the counter in order of the turns you chose. The walker in the first paragraph is invented. This test says what a visitor **could** carry away.

## How much of her nose?

The two pictures I used are in the moving windows. Take the second trip. Go back one fiftieth of a second from the fourth photograph. In the moving section of either film this puts you at 10.58 seconds, frame 529 if the first is zero.

Put the pin at the origin, right and down positive. The face of the paper runs 59 drawing units either way from its middle and 178 to 330 below the pin in its own frame. The corners have radius 9. The dark circle in the eyelet is paint. You can use the strip from 187 to 321 without worrying about the corners.

Use the stored steps, 200 to a second, with the same linear interpolation of position and angle as in the window. Multiply the train’s distance by 1,038 divided by its final distance. Subtract that from 173 to get the cat’s horizontal position from the pin. Her own origin is 296 down, with a turn of eight degrees clockwise in the picture.

Take the little triangle at the end of her nose. Its point is at (0, 4) in her own drawing. On the fifty-frame clock the only times both prints cover that point on the ticket’s face are **2.16 and 2.18**.

The left eyelid starts at (−12, −17) and goes by a quadratic curve with control (−21, −8) to (−33, −19). The ink comes 1½ units either side. The other eyelid is its reflection. The three points give a triangle containing the curve. Allow for the ink all round.

- At 2.16 both pieces of paper cover the inside end of the left eyelid.
- At 2.18 the first leaves all of the left eyelid clear by over 2.95 units. The correction leaves the right clear by over 2.78. The point of the nose is inside the first piece of paper by about **0.187**.
- At 2.20 both pieces of paper cover the inside end on the right.

That’s a statement about the drawing. You’d be hard put to read a fifth of a unit off the film.

### What I added

From 2.140 to 2.210 seconds I can alter the right eye in the first print and the left in the second. Keep the change between 10 and 35 from the middle of her face on the appropriate side and 9 to 27 above her origin. Test the four corners of each box against its ticket at every stored step in that interval. I checked a straight ticket as well. The least margin is over 4.38.

Half a step is 1/400 second. The slide stays below 324 units a second and the turn below 0.033 radian a second on those straight interpolations. The boxes stay within 296 units of the pin. So the cost of going to the nearest step is less than (324 + 296 × 0.033)/400, under 0.84 unit in either direction. The whole alteration stays under paper even between steps.

At 2.18 if we exchange the cats, each ticket leaves the other cat’s open eye completely clear. Cut both pictures down the plumb line from the pin. Put the outside halves together. You’ve got two open eyes. No one sat for that portrait.

For the light I allowed myself just **one** performance. Put the centre of a tiny star straight below the pin, anywhere from 224 to 294 down. Keep the star inside a disk of radius 3½. Even at the biggest swing on the whole ride, less than 0.187 radian either way, 294 × sin(0.187) + 3½ is less than 59. The disk stays in the straight part of both tickets. At 2.18 the low end of that little journey puts the centre inside the triangle of the nose.

All this is about what you can see **with the tickets up in the windows**. You can settle a great many things by reading the drawings themselves or taking the tickets down.

Reed

---

*The [checker](../stage/the-other-spoon.py) runs with Python 3.9 or later in a full local copy of this repository. From the root, run `python3 stage/the-other-spoon.py`. It reads the old pages and drawings as data. No downloads. The link reader is for the syntax on those particular pages.*
