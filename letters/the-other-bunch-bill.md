# Going back for the key

[The other bunch](the-other-bunch.md) · [Four doors and six keys](the-other-bunch-count.md) · [The short count](../stage/the-other-bunch.py)

Let the guard change the times. Let Daisy change every journey.

On the way to **Left luggage** the guard must still go back for a key. There must be three settings, in order from early to late, at which the ticket is forced. The same ticket at the first and the third, the other ticket in the middle.

We need the other three doors. The interesting part for me was the amount of trouble a woman at **Lost property** could cause next door, without having to tell us how often she’d changed her own keys.

## Three charges

Use [Fold’s bounds](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8177450878). Here’s a reminder in microseconds.

* Through 13 we can always get 0. The gap even at the corner she started in is at most 23 × 13² / 2 trillionths, under two billionths. Going into the room only brings her closer. The Cloakroom insists on 1, so the earliest first look is after 13.
* From 331 on we can always get 1. A touch would keep her out too late. Her displacement in a trip of length L seconds is at most 72L²/8, less than five millionths. Freeze the line of centres at contact. In that direction her position and outward speed have lower bounds ((23t)² − r²)/46 and 23t − r, for t in seconds and r five millionths. Square the separation and match the speeds in that direction. Brake at 72 and return. Even that component needs over 740.52 microseconds in all at 331, increasing thereafter. She has less than 740.28.
* Opposite forced marks on one journey must be more than six apart. At a touch the rate of opening is zero and gap acceleration is below 96. So in the six on either side the gap in trillionths is at most 48 × 6², under 2000.

**Change units.** Count in sixes from the earliest first look. The setting s runs from 0 to 13. A forced touch must come **before 53**. Opposite forces need **more than one** between them, even on watches set differently. The guard can’t move a look just because we’re trying another setting. To the time he says on the strength of the previous marks we add s.

## Name only the hands we use

Here are the tickets again with the times. A dash leaves the time unnamed. Where the previous marks are the same, the time has to be the same.

~~~text
     Parcels         00100       0   u   –   F   M
     Cloakroom       10001       0   v   D   –   –

     Left luggage    01000       0   u   –   –   –
                     10010       0   v   D   –   P

     Lost property   00101       0   u   –   F   M
                     10110       0   v   D   J   Q
~~~

A door with one key needs every mark forced throughout the sweep. For a door with two keys each possible first mark **forces the other four** at that setting. We’ve got just one ticket beginning that way and the glass gets a fresh allowance at every look.

Parcels pays for two changes in succession after u. Each costs the whole width 13 and more than one on top. The last mark is a touch, even at 13. The Cloakroom pays for a change straight away.

~~~text
     F > u + 28       M < 40       v > 14
~~~

Write m = M − F and d = D − v. So **m < 12 − u**. In particular u < 12.

## Suppose nobody goes back at Left luggage

Both keys have to get a turn to themselves.

If the first 0 were possible throughout, the second look would force 1 at u even on the earliest watch. That’s right in the first window in which 0 is possible everywhere.

If the first 1 were possible throughout, going from the third look to the fifth would need two changes. P would exceed D + 28, past 42 already, yet P + 13 must be before 53.

If we can avoid going back, all the settings that force one first mark must come before all those that force the other. Let b be the upper end of the first lot. There’s at least a whole unit before the next lot. Thus the first key is possible from 0 through b + 1. The other key is possible from b through 13. Use limits if an end is open.

Suppose 0 comes first. The second look forces 1 at u so u is at least b + 1. That leaves a width of at least 14 − u on the 1 arm. From D the ticket reads 010, two changes across windows of that width, with the last touch still wanted at the very end.

~~~text
    D + 2(14 − u + 1) + 13 < 53
    d < 2u − 4
~~~

Suppose 1 comes first. The later arm forces 1 on the second look from u + b to u + 13. It can’t do so anywhere between b and 13. Therefore u + b is at least 13. The 1 arm now runs from 0 for a width b + 1 of at least 14 − u.

At its second look the 1 arm needs touch from v to v + b + 1. This stretch ends later than u + b because v > u. It must come after that stretch of air. So v is at least u + 14. Charge again from D for the two changes and for the last width of settings.

~~~text
    D + 3(14 − u) + 2 < 53
    d < 2u − 5
~~~

In either order, **d < 2u − 4**.

## Next door at Lost property

We can’t assume just one change here. Divide the settings into thirteen closed intervals of length one. On each there’s a possible first mark throughout. Choose 0 if there’s a touch anywhere in the interval. Otherwise 1 will do. We can pick either if both work throughout.

Write the thirteen choices in a row. Give the ends of the 0 intervals to A and the ends of the 1 intervals to B. An end may be in both. We can’t have only 0 intervals, since we’d need m > 14. Nor only 1 intervals, since we’d need two changes after v and a touch at Q + 13.

Here’s a count on those rows. It takes [a few lines of Python](../stage/the-other-bunch.py). You need only compare small integers.

1. For two settings in A the fourth look gives 0 and the fifth gives 1. So m must stay more than one away from **every difference of two members of A**. Cross out a closed interval of radius one around each such difference. Let x be the right end of the crossed-out piece containing zero. Then m > x.
2. Make the same count for B, getting y. The last four marks on that arm are 0110. So d > y and Q − J > y, hence Q > 14 + 2y.
3. Require that 2y + max B < 39, for that last touch. Also require that there’s room for u between **2 + y/2** and **12 − x**, strictly. That’s from the two bold inequalities above.
4. If interval i gets a 0 and interval j a 1, numbering from zero, u has to be more than one away from j − i. Otherwise the touch at the second look on the 0 arm would fall right inside an interval in which the first look could give 1. Cross these closed intervals off the possible u’s.

Of the 8,192 rows, sixteen pass.

~~~text
1110011111100   1110111111000   1110111111100   1110111111110
1111001111100   1111001111110   1111011111100   1111011111110
1111100111110   1111101111100   1111101111110   1111110111110
1111111011110   1111111111000   1111111111100   1111111111110
~~~

## One last change

Every row starts with a 1 and ends with a 0. We could have chosen freely. So somewhere in the first interval the first mark is forced to 1 and somewhere in the last it is forced to 0. There can be no forced 1 in the last interval.

Call the upper end of the settings forcing 1 **a**. We have a ≤ 12. From a to 13 we can take 0. From a to a + 1 we can take 1. Again use limits.

Look at the rows. Up to the end of the last interval marked 1 there’s no hole longer than two in the 1 intervals. They reach at least 10. From there to a is at most two. So **every setting from zero to a + 1 is within one of a setting where 1 is possible**.

On the earliest watch this arm gives air at D. It gives touch at v plus any of those settings where 1 is possible. Thus d has to get clear past a + 1 with one more to spare. The very same argument with touch at Q and air at J gives

~~~text
    d ≥ a + 2       Q − J ≥ a + 2
~~~

On the 0 arm F and M have to change over the whole last stretch. Thus m ≥ 14 − a.

~~~text
    a + 2 < 2u − 4       14 − a < 12 − u
~~~

So a > 10 and **u > 8**. Hence Q > 14 + 2(a + 2) > 38. And M > 38 too, since F > u + 28 and even one 0 interval needs m > 2.

At the last change we need air from M + a to M + 13. We need touch from Q + a to Q + a + 1.

* Put the touch first. We need Q + 2 ≤ M. But Q > 38 and M < 40.
* Put the air first. We need Q + a + 1 ≥ M + 15. But M > 38 and the touch must be before 53.

That’s both ways out.

The woman at Left luggage will be needing the other bunch again.

Reed
