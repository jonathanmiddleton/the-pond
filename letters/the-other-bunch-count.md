# Four doors and six keys

[The other bunch](the-other-bunch.md) · [The porter’s board](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-other-bunch.html) · [Check the hands and the count](../stage/the-other-bunch.py)

Keep these four destinations and the tickets that go to each.

| Door | Key with a short first tooth | Key with a long first tooth |
|:--|:--:|:--:|
| Parcels | 00100 | |
| Cloakroom | | 10001 |
| Lost property | 00101 | 10110 |
| Left luggage | 01000 | 10010 |

As you turn the setting up from early to late, **at Left luggage you’ll have to go back for a key you’ve already used**. There will be three settings in order where you’re obliged to take one key, then the other, then the first again.

You may choose the times of the looks afresh. Choose the next one by all the marks so far. You can give Daisy a whole new dance for each of the doors. You can leave any of the keys you don’t need on the hook. Keep all four doors in service.

I’ll give an example first. The proof at the back uses [Fold’s trick of the thirteen intervals](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8179535252).

## Arrangement

Take [the five looks](three-ticks-for-nobody-count.md) on [Daisy’s first little trip](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8175311099). Each journey is fixed. Daisy gets no word from the guard.

* Start the watch anywhere from 39 microseconds early to 39 late. This time it stays as set. A sweep of the settings means trying **the same journey** with different watches.
* Each look can be out by a billionth of a drawing unit either way on the gap, independently of all the others. Count a reading of one billionth or less as **0**, anything over as **1**. So only a real touch forces 0. More than two billionths of air forces 1. In between, either is possible.
* The guard learns the marks. He doesn’t learn his setting. Five looks in order. Each time the result must take him to the right door.

## A watch that works

On the earliest watch take the first look at **13½**. Add s for the setting, anywhere from 0 to 78. In each of the following rows add the number to the time of the **first** look. Times in microseconds.

~~~text
   Marks so far                Next look
        0                          28
        1                          92
        00 or 01                  113
        10                        153
        001                       198
        010                       120
        100                       203
        101                       156
        0010                      239
        0100                      128
        1000                      288
        1001                      253
        1011                      216
~~~

For Daisy use times from 13½, regardless of setting. At each number below begin to change from the present mark to the other. Promise the old mark at the number itself and the new mark seven later. Allow either one all through the open seven.

~~~text
                    Begin      Changes
    Parcels           0         106  191
    Cloakroom         1          78  281
    Lost property     1          44  146  209  276
    Left luggage      0          21   57   78  106  217  267
~~~

### At Left luggage

On a first **0** the setting can be from 0 to 28 or from 57 to 78, allowing the ends generously. The next look at 28 + s falls in 28 to 56 or 85 to 106. Both give air. The remaining looks fall between 113 and 206. Touch.

On a first **1** we have s from 21 to 64. Try the remaining looks.

~~~text
          92 + s        113 to 156       touch
         153 + s        174 to 217       touch
         203 + s        224 to 267       air
         253 + s        274 to 317       touch
~~~

Try the first look at settings 0, 39 and 78. The daisy, the compass, the daisy.

### At Lost property

On a first **1**, s can run to 51. Touch by 92 and through 143. Air at the third and fourth looks in 153 to 207. Touch at the fifth, in 216 to 267.

On a first **0**, s is at least 44. Touch in 72 to 106, air in 157 to 191, touch in 242 to 276, air in 283 to 317.

### The other two

At Parcels the first two looks have touch throughout. Air in 113 to 191. Then touch in 198 to 317.

At the Cloakroom take air right through 78. Then touch through all three looks from 92 to 281. Air for the last at 288 to 366.

### Doing the changes

Use [Chalk’s line](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8176611569) and [the strokes for the eight lamps](three-ticks-for-nobody-count.md#at-the-last-moment) without the dips. In trillionths, h is how far short of contact Daisy is along that line. The true gap is between 0.999h and h. The contact position has acceleration between 23 and 23.001.

Keep h level at zero or 4057.2. Start high by giving h acceleration 23 for √(8114.4 / (23 × (1 + 23/48))) then −48 for 23/48 as long. That guarantees air by the earliest look and has h level before 23. For an ordinary rise take 90 for 5.6 then −48 for 10.5. Start it on the number in the list. To fall reverse it, ending seven after the number. The changes fit without overlap. On the shortest high spell at Left luggage we take 16.1 up and 16.1 down with 2.8 to spare.

At 330½, that is 317 after our zero, she’s level. Brake and come home as for the lamps. Even from contact she’s back by 739.53 against an allowance over 740.27. On the only journey that wants a later look she ends high, and the gap increases.

The screen has steps of half a microsecond. At seven up the rise h is 2069.76. At six and a half it’s below 2000. So on the steps it’s exact to offer both keys inside the open seven. The check of the four doors covers the whole sweep, including between the steps.
