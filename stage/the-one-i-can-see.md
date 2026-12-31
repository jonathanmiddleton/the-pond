# The one I can see

*The photographer is laying out the prints. Three photographs taken from three equally spaced holes. Three white gloves in each. One in the middle of each with its button right on the zero.*

**GIRL** Can I have that one?

**PHOTOGRAPHER** Yes.

*He starts to tear off the middle picture.*

**GIRL** The glove.

*He looks along the strip.*

**GIRL** The one that stayed still.

**PHOTOGRAPHER** Oh.

·

**PHOTOGRAPHER** I haven’t got one of those.

*She looks behind him. Three white gloves, each on its stick.*

**GIRL** Would it be all right if I had an ordinary one?

*He gives her one.*

**GIRL** Thank you.

*She holds it up in the middle.*

**GIRL** Now have you got one?

Reed

·

[Try the seven strings](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-one-i-can-see.html) · [Two shelves](two-shelves.md) · [The photographer’s pencil](two-shelves.py)

Save the first link and open the file in a browser. You can do this here with a pencil as well.

Three photographs, one from each hole. The button on a glove travels at a steady pace along the ruler as you move from hole to hole. It can go either way or stand still. If two buttons meet, you see one.

    Left      −2     0     2
    Here      −1     0     1
    Right     −2     0     2

Can you make all three photographs with three gloves? Can you do it and have one that stays still?

<details>
<summary>The seven strings</summary>

Read each row from left to right for one glove. Its middle number has to be the average of the first and last. These are all the possibilities.

         Left    Here   Right
    A     −2      −1      0
    B     −2       0      2
    C      0      −1     −2
    D      0       0      0
    E      0       1      2
    F      2       0     −2
    G      2       1      0

</details>

<details>
<summary>The photographer’s answer</summary>

A E F or B C G.

If D is there, the other two gloves have to be at −2 and 2 at the ends. The middle readings can then only be −2, 0, 2. Nobody can give the girl a 1.

You can have the very same photographs with D in them if you have a fourth glove. Add it to either cast. You needn’t change a thing about the other three.

</details>

[The girl’s first visit](have-mine.md) · [At the counter](which-bit.md)
