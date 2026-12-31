# The little square

[Three questions](three-questions.md) · [To the gate](../stage/your-little-hand.md)

When I looked in the middle of the book I found a square.

    ABABABA  ABCABCB  ABCACBC  ABCACAB  ABCACAC
    ABCBACA  ABCABAB  ABACABC  ABACACB  ABACACA
    ABCBCAC  ABACBAC  ABCBABA  ABABCAB  ABABCAC
    ABCBCBA  ABACBCA  ABABCBA  ABCBCAB  ABABACA
    ABCBCBC  ABACBCB  ABABCBC  ABABACB  ABABABC

That’s the whole stock of seven-letter middles which have an order of the three names missing. Pick out the names from left to right, skipping letters if you like.

I’ve left out consecutive repetitions. You never need two A’s in a row to find a B A C. And I’m calling the first two writers in the middle A B.

There are five places left. A choice of two names each time, so thirty-two possibilities. The remaining seven have all six orders in them.

Give me a middle of eight and I’ve got a square of side six. Nine and I’ve got seven.

·

I’ll number the places **after** A B from one to m. I need m at least four.

    A B   1 2 3 4 5 6 …

Look for the first C. If there isn’t one, or if it’s in the very last place, take a corner at either end of the main diagonal. There’s just one word of each kind. You have to alternate till you get there.

Otherwise let the first C be at f, followed by X, one of A and B. Call the other one Y.

Am I missing C Y X?

·

If so, look for the first Y after that C. Write g for the number of the place before that Y, using m if there isn’t such a Y.

I can put you anywhere you like off the diagonal.

Put the word at row f, column g if X is A. If X is B, use row g, column f. We have f strictly less than g.

To read a word out, alternate A B till you put C at f. Alternate X C from the next place through g. Finish by alternating Y C, starting with Y, if you have any places left.

    Row two, column four

    f=2   g=4   X=A   Y=B

    A B   A C A C B

No choice about any of it.

·

If we’ve got C Y X we’ve even got C X Y X. All we want beginning with C. And we’ve both the other letters before and after the first C, so we’ve got everything with C in the middle.

There’s only one way to go wrong from here. Miss B A C. To do that we have to start A B C, or we’d have A B A before C.

Find the first A after that C. It can’t be the last letter. Call its place i. Put the word in row i, column i.

All the places down the diagonal between the two corners. From two to m−1.

Alternate C B from place one up to the place before i. Start A B at i and go on to the end. You can’t afford to put another C anywhere from there.

And it works. With i equal to two there’s A B A after C, since m is at least four. Any later and there’s B A B after C.

·

I can get all of them past one another on the stairs.

Reed
