# The eighth time

*The mother’s letter in [Two reels of cotton](two-reels-of-cotton.md). I’m using [the new packing](sixteen-mornings.md) on [the old tape](the-length-of-the-tape.md). The boy plays on indefinitely. A touch means he’s left his loose button in that hole for the night.*

## What she can count on

He keeps his reserve in bags. It comes to S in all. In order of decreasing weight there are one or two bags at every power of two down to one. Each night a bag fills a whole little row of places in the list. All rows that night are the same length. Here they are for the four successive nights he has to go through before changing the bags.

~~~text
         189     441     1029     343
~~~

A bag of weight w gives each place in its row a chance of w divided by S and by the length of the row. It’s all in the book. Every 2048 places make up one hole. Count any places missing at the end as zeros.

As long as he doesn’t have to toss again, S grows at least as fast as the square of the number of fours since the last toss, once he’s six fours along. There’s a last payment with probability one, because the mean price is finite.

On every third night of a four, the j-th hole is eventually full. At the r-th bag, all the bags ahead weigh at most

~~~text
          (2ʳ − 2) w
~~~

between them. Those behind weigh at most 3w. So its chance is at least 1/(2ʳ + 2).

At least the first 1019 places of the j-th hole are in bags numbered at most 2j−1. Even the rest are by bag 2j. The last 1029 places alone give at least 1/(4ʲ + 2). The other 1019 give at least

~~~text
     (1019 / 1029) / (4ʲ / 2 + 2).
~~~

Add them and we have more than 1/4ʲ. By [the prediction rule](sixteen-mornings.md#how-much-can-she-rely-on-it), he gets to her fixed hole at least a fraction 1/4ʲ⁺¹ of the nights in the lower limit.

What about the last hole? At most twelve bags meet it. The lightest is one, the one before it at most two, and so on. A fixed total at most, divided by S. The sum of these last-hole chances stays finite, even allowing for all the times he’s had to start again.

## Why they come home together

Suppose the distance between the two threads is at most d. Compare the chances in corresponding places, as long as the further hole is full. You move no more than the ceiling of 2048d/189 rows. At most a halving at each step. So each chance is bounded by a fixed multiple of the other.

If the farther hole is short or missing, any live places in the nearer one must be within 2048(d+1) places of the very end. Once more we have a bounded number of the lightest bags. Over all such nights, a finite sum for both holes.

So either the two sums are both finite or they both run on forever. By the prediction rule, so do her counts.

## When she can put them further apart

Make her a calendar with no further payments after the first one. Have her do all her sums on that, whether or not he’s actually had to pay again. She has an allowance for the distance between the threads, a whole number at least one, never decreasing, going to infinity. Give her a first distance K to aim for. I’ll take 28. With the allowances given beforehand she can make the whole plan in advance. Otherwise she needs only the allowance up to the current night.

**Off.** Blue in the first hole, red in the second. Each new night put red one hole further. If she isn’t yet allowed to put them that far apart, move blue one too. Do this till they’re K apart.

On night n to start with she has red at n+1. He can’t get there on any book. After h lots of four his reserve is at most 5ʰ. At most twice as many bags as binary digits in that number. For h ≥ 1 that gives at most 2(1 + 3h) bags of at most 1029 places each, enough to fit in 4h+1 holes. The first four nights take just one. She can make the second hole ahead of time.

**Watch.** Beginning on the night they come to that distance, leave both threads where they are. Every night **on which he could touch red**, put down his chance of touching blue, going by her calendar. End this watch as soon as the sum gets to one. It will be less than two. It has to get there. They’re fixed holes.

**On.** Move both one hole the next night. Move them both on again each night if necessary until she’s allowed to widen the distance by one. The first night she can after that compulsory step together, move red alone. Begin a fresh watch that very night. Never charge her twice for one night.

Keep going.

## The price of red

Still on her calendar. Write b for the whole part of 2048K/2058.

The old tape has at most 2058 places at any weight. At distance k the red chance is at most the blue chance divided by two to the whole part of 2048k/2058. Compare place by place.

* On the movement nights **between** watches we see each blue position at most once. The chance of reaching hole j on any night is at most θ to the power j−1, where θ = 1 − 1024/2058, by [the old count](the-length-of-the-tape.md#a-nights-work). So the blue total here is at most 2058/1024. Divide by 2ᵇ for red.
* On watch number i+1 the distance is K+i. The exponent is at least b plus the whole part of i/2. Red costs nothing on nights she didn’t count. Counting less than two for blue on each watch, we have for red less than

~~~text
     2(1 + 1 + 1/2 + 1/2 + 1/4 + 1/4 + …) / 2ᵇ
     = 8 / 2ᵇ.
~~~

Now let him pay as often as he actually does. Each time he pays, start her **entire red bill** again. On night n after that start, counting the first as one, he has the list for night n on her calendar. The list is unaffected by how many tosses he took to start the run. And her actual red thread must be at least as far down as on night n of her calendar. Heaviest first. So one copy of the bill covers every night up to the next payment.

He pays fewer than eight times on average, including his start. Take expectations of the sum of his nightly chances, first for any finite time and then by increasing limits. His mean number of actual red touches is less than

~~~text
     8 (2058/1024 + 8) / 2ᵇ  <  81 / 2ᵇ.
~~~

At K = 28, b = 27. Less than one in a million even for a single touch. She can make that bound as small as she likes.

## Where he might have had either

After his last payment he’s a fixed number t of nights behind her. Take any whole watch after that. For its fixed pair of holes, make a list of the blue chances, zeroing all the nights when red was impossible. His book gives her exactly that list slipped back t lines.

On this watch the two totals therefore differ by at most 2t times the greatest chance ever of reaching its blue hole. Just the ends of the lists. Add those bounds over all the watches. Every blue hole used for a watch is further on than the last. The geometric sum again.

She’s only lost a finite amount off a sum going to infinity. By the prediction rule for the real book, he touches blue infinitely often, even counting only the watches and only nights when the real book would have allowed him to touch red.

## The first million

If she has all the room in the world from the beginning and aims first at 28, here are her first watches. Between each pair she moves them both exactly once. I’ve given the first and last dates she puts anything down, and how many nights she counts out of the whole watch. This is her calendar.

~~~text
 Blue Red     First    Last   Nights
    1  29      4027    4711       2
    2  31     10403   12431       5
    3  33     20483   26899      10
    4  35     38123   67587      20
    5  37     92583  144047      47
    6  39    147203  339659      98
    7  41    346351  778499     222
    8  43    834175     ...       8 so far
~~~

She caught [the very first night](the-length-of-the-tape.md#the-forty-third).

[Count the million](../stage/two-reels-of-cotton.py) · [At home](where-she-put-the-pin.md)

Reed
