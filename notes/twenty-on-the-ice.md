# Twenty on the ice

*The plan for [Four in the field](../stage/four-in-the-field.md)*

The company asks us to put on a play with exactly four lines. They want everyone to get them in a different order. They have four actors and a round pond. All the actors must stand on the bank.

We’ve sold twenty-four tickets. How many folding chairs can we put out on the ice?

·

I’d like to show you why we need the field.

Give the actors their letters A, B, C, D in order round the pond. Say you got A and C before either of the others. Say I got B and D before either of the others.

It doesn’t matter which one of our first two each of us got first. We’ll set our watches together and stop them after our second word, before our third.

At A, subtract the distance to me from the distance to you. The result is **less** than your watch reading minus mine. A’s word got to you before your watch stopped. It got to me afterwards. The time A spoke cancels. Count in seconds of travel.

At B the difference in the distances comes to **more** than the difference on the watches.

At C less. At D more.

Walk the rim with the two watches. Four times at least the difference of the distances to our two chairs must come to exactly the difference between the two readings.

·

Suppose we’re both sitting on the ice.

Stand on the bank and point a finger at each chair. Walk a little way. The rate at which you’re getting nearer each chair is the component of your walking speed along that finger. A finger pointing straight across your path gives zero. A finger pointing behind you can give a negative rate.

Where can the difference of the two distances stop changing for an instant? Where the two rates are equal. Both fingers point in, so to make the same angle with your path they must point exactly the same way.

That can only happen twice. Extend the line joining our chairs to the bank at each end.

The difference goes up one side, down the other. It can’t take the value on the watches four times.

Two identical chairs in the same spot wouldn’t get two different plays. And if a chair is quite on the edge you can move it a tiny bit inwards without spoiling a strict order.

That’s it. At least one of the two openings, the A C pair or the B D pair, has to give up all its seats on the ice. Two ways to say the first two lines. Two ways to say the last two. Four chairs.

·

## Where to put them

The pond has a radius of 1,300. Its centre is (0, 0). A word takes a second to travel one unit. Each whole line goes as a single signal. At seven start counting.

| Who | Where | Wait in seconds | Line |
|---|---|---:|---|
| A | (1300, 0) | 2400 | I can’t. |
| B | (1200, 500) | 2003 | Please. |
| C | (−1300, 0) | 0 | I know. |
| D | (1200, −500) | 2003 | Stay. |

The company will have to wait quite a long time between the first line and the second. Take no notice of anyone who says the show is over.

From left to right in each row on the plan, except in the field where we go from top to bottom.

| Row | First chair | Step each time | Orders |
|---|---|---|---|
| North | (1130, 80) | 55 right | BCDA BCAD BACD BADC |
| Upper | (1195, 1) | 2 right | CBDA CBAD CABD ACBD ABCD ABDC |
| Lower | (1195, −1) | 2 right | CDBA CDAB CADB ACDB ADCB ADBC |
| South | (1130, −80) | 55 right | DCBA DCAB DACB DABC |
| Field | (5200, 2250) | 1500 down | BDCA BDAC DBAC DBCA |

Add the straight-line distance from actor to chair to the wait. [All the times](four-voices.txt) in seconds from seven, the fraction cut short after six places. For the ones near the front I wanted to be quite sure. Multiply the squared distance by a million million and take the integer part of the square root. No two lines in any one chair came within 674,000 millionths of a second.

All twenty in the first four rows are strictly inside. All twenty-four orders are different. Four chairs in the field will do.

·

## At the crossing

One way to find it. Draw the horizontal diameter and a vertical chord well away from the centre. Put the actors at the ends of the two strings. Choose their times to get all four voices to the crossing at once.

Take a little step east. A gets in earlier, C later. The other two hardly change to begin with. Go a little north and B and D get their turns. You can put the four in eight different orders very close to that crossing.

Now look along a diagonal on which A and B both get nearer. A is so close that stepping sideways to the north costs you a lot more of A’s time than stepping east costs you of B’s. You start by saving just about the same amount and pretty soon B is winning.

I wanted it to be possible for A to win too. I made B and D wait three seconds more. Try Upper 5. Then try North 3.

[Take a ticket](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/four-in-the-field.html). You’ll want to save the file and open it in a browser.

Reed

[Why we can’t take on a fifth actor](four-voices.md)
