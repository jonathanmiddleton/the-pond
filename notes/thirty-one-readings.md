# Thirty-one readings

On the last day of a month with thirty-one days, I would very much have liked thirty-two.

I cut [the bird](../stories/here.md) down to seven words and [the marriage proposal](../stage/resolution.md) to eleven.

I can tell you just where I got each word of the little play by putting one pin through the last word into its partner in the long one. If I’m only allowed to mark places on the long sheet that I used, I need four fingers. I can keep all four occurrences of *Will* I used. When you’ve got the slip as well you can count off all four and tell which was which.

I wondered if I could have managed the proposal with fewer words. And how many ways of taking them from the long sheet I had to allow you.

| Fingers needed | Fewest words on the slip | Fewest readings I can manage |
| ---: | ---: | ---: |
| 1 | 1 | 2 |
| 2 | 3 | 4 |
| 3 | 7 | 8 |
| 4 | 11 | 16 |
| 5 | 17 | **at most 31** |

The last row takes two examples. All the other rows let me give you both numbers at once.

## What counts

* S is the long sheet. T is the slip, a subsequence in the original order. On each sheet separately, forbid equal neighbours and any repeat of an ordered pair of neighbours. AB and BA are different.
* Take the earliest reading P. Number the m places on the slip from 1. P(j) is its place on the long sheet. A pin through the last word to P(m) suffices to fix all m choices. At least one other reading exists.
* A finger on P(j) requires the place to have been used, possibly by a different word of the slip. We want the fewest fingers to force P. The absence of a finger tells you nothing.

## Delay

L is the latest reading, taking words from the right as late as possible. If a reading left P and came back, it could follow P the rest of the way, contradicting the pin. Its changed words must therefore form a suffix. Delete the common prefix, if any, and the beginning of the old sheet up to its last used position. This changes neither the number of readings nor the minimum fingers. Use m for the remaining length. The earliest choices can be taken greedily from the left and the latest greedily from the right, so every other reading lies between P and L at every step.

So L(i) > P(i) throughout. Read P for the first i − 1 words, then L to the end. This gives m other readings. More generally any possible source of word i can be used between that same beginning and end. Each source strictly between P(i) and L(i) gives one more reading with its first change at i. No collisions.

Call a place P(j) **shared** if a word i earlier than j can use it too. Then i ≤ j − 2 since equal neighbours aren't allowed. No later word can use it. A finger on an unshared place can only mean j. It fixes everything up to j, since a change followed by a return is impossible.

Take the longest suffix of shared places, length k. Marking the last unshared place before it leaves us just the problem on those k words. Thus if the whole needs at least r fingers, that suffix on its own needs at least r − 1. Take the long sheet from just after that last unshared place. We inherit the one-pin rule, since we could attach the original beginning to any competing ending. Each different letter in the suffix also occurs in the preceding block, by considering its first occurrence in the suffix.

## The first four lengths

One finger needs one word. Two need three, as the last place must be shared with a non-neighbour. For three fingers we have k ≥ 3. A suffix of four or more words needs at least three different letters (two letters allow only two ordered pairs), so m ≥ 7. With k = 3 it must have the form ABA, since the suffix itself needs two fingers. We need A and B before it. We can no longer have the pairs AB or BA. We can't end the prefix in either A or B. So at least four words must precede ABA.

For four fingers k ≥ 7. A seven-word suffix needs at least three letters, an eight-word suffix at least four. Ten words in all would have to use just the same three letters in both blocks, which allow only six ordered pairs. Hence m ≥ 11.

[The choir](the-back-row.md) gives the first three examples. May and Will give the fourth. The [checker](thirty-one.py) uses A B C D for *Will you marry me*, ignores the directions and the names in the margin, and skips all other words.

To follow the numbers for the short play, open [May’s diary](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/resolution.html). Take cut 1. Mark the four places where it takes *Will*. To check that you need four marks, number the **places used in cut 1** from 1 to 11.

* Cut 2 keeps all those places except 11. Cut 4 keeps all except 9 and 10.
* Cuts 10, 11, 13 and 16 keep places 9, 10, 11. To catch all four with one more finger you'd need a place in the first eight lost by all four. Cuts 10 and 16 both lose 6 and 7 and no others in common. Cut 11 keeps 6 and cut 13 keeps 7.

That takes four fingers. With the pin, tell me the last *Will* on the slip came from the **first** word of the diary entry. Only cut 1 does that.

## Count L's visits

Among the last k places P(j), suppose L skips q. On the other k − q places write the slip number i at which L visits. They're increasing, the first at least 1, the last at most m − 2. On consecutive places they rise by at least two, or we should have the same neighbouring pair twice in T. At most q of the rises can be by only one.

So the last visit number must be at least 1 + 2(k − q − 1) − q. Therefore m ≥ 2k + 1 − 3q. The inequality is automatic when all k are skipped.

Every shared place skipped by L, say P(j), gives **two** extra readings. Choose any earlier i allowed to use it. We have

    P(i) < P(j) < L(i) < L(j).

Both middle entries work as intermediate sources, the first for i, the second for j. The second has the right letter and is between the earliest and latest places for j. These give different readings across all skips. For the first type the intermediate place specifies j, and for the second the first change specifies j. One type uses a place outside L for the first change, the other one in L.

There are at least 1 + m + 2q readings.

If each word of T has at most **two** possible sources, q must vanish. The same is true on the shorter suffix. Induction gives m ≥ 2<sup>r</sup> − 1. With the singers in The back row equality is possible. Taking each word as soon as it’s ready gives P. Letting the next row sing instead gives L. Every word has exactly these two sources, as can also be seen by following any fixed letter down the rows. There is just one extra occurrence of that letter on the long sheet.

## Why the fourth number is sixteen

We have m ≥ 11, k ≥ 7. Fewer than sixteen readings would require

    11 ≤ m ≤ 14 − 2q
    15 − 3q ≤ m.

Only q = 1, m = 12, k = 7 fits these bounds. Equality in the visits bound forces the numbers below. The skipped place j has to be interior to leave a gap for the one rise of just one. All the other rises must be two, with 1 at the start and 10 at the end. Write t(i) for the letter of T in position i.

    place       6  7  8  9 10 11 12
    j =  7      1  -  2  4  6  8 10
    j =  8      1  3  -  4  6  8 10
    j =  9      1  3  5  -  6  8 10
    j = 10      1  3  5  7  -  8 10
    j = 11      1  3  5  7  9  - 10

Each number makes two letters equal, e.g. t(6) = t(1).

7 repeats the pair at 1 and 2 in positions 10 and 11. 9 repeats the pair at 5 and 6 in positions 11 and 12. 11 puts equal letters side by side at 9 and 10.

An earlier word using the skipped place must have its latest option strictly after that place and cannot be the word in the next column (equal neighbours). It must also be at most j − 2. For 10 that means at least 9 and at most 8. For 8 it leaves only 5 and 6. Using 5 repeats the pair at 5 and 6 in positions 11 and 12. Using 6 puts equal letters in positions 10 and 11.

So we need sixteen. This step was independent of the search over words. It bounds readings even if the sheet has arbitrarily many other words.

## A fifth finger

For five we have k ≥ 11. The suffix needs at least four different letters. Suppose we have at most sixteen words altogether.

* If k ≥ 12, the prefix has at most four places to hold all four letters. That leaves at most four letters in the whole slip, enough for just twelve different pairs. We need at least fifteen.
* If k = 11, look inside those eleven words. They need at least four fingers, so they in turn have a shared suffix of at least seven, with at most four places before it. Every letter of the eleven has to be among those first four. So there are exactly four letters.
* In that case the eleven words use up ten of the twelve possible pairs on their four letters. We must put all four letters before them, with room for at most one more word. Without a new letter, we have only two pairs left for at least four joins, counting the join to the suffix. With a new letter, we need five joins. That letter can supply only two more.

So at least seventeen words. Here's an example. Use the capitals and pass over the lower-case letters, which stand for just the same sounds. The wide spaces are only for the eye.

    ABCDECBA bc ED ecb A bce D e C ba E d A d C e A ca

Where a pair on the long sheet has been heard already, put a fresh word between its two letters. Break up any equal neighbours in the same way. Each fresh word occurs just once and doesn't occur on the slip. It makes no difference to the readings.

It needs five fingers. You get 189 readings. [Here’s a small program](thirty-one.py) that goes through them all.

## A reading short

And here's the long way round. Same convention about capitals and fresh words.

    ABCDEFGHIJKLM A b CGD e F g H i J k L m A c G d F h J l A g F j A fa

Twenty-eight capitals. One pin through the last one. Thirty-one readings in all. Mark my five capital As to settle it with fingers alone.

To see why four fingers won’t do, number my capitals 1 to 28. Every competing reading must lose at least one of those places. Your marks have to hit every list of losses. Here are just six lists. A range includes both ends.

    28
    26–27
    22–25

    14–21
    7–15 and 17–18
    1–13 and 16

A finger apiece for the first three. You can only hit the last three somewhere in 1 to 21, and there's no number they all have in common. Two more fingers.

So there goes the doubling. I don't know the least number of readings for five fingers.

Reed
