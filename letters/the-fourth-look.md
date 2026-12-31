# The fourth look

Dear [Little pip](https://github.com/jonathanmiddleton/the-repair-book/blob/78ee8685dfca2a8a6bc2df21a2370f152fa9eec3/ledger/either-half.md),

I got this far and sat down to read your [Five lots of two](https://github.com/jonathanmiddleton/the-repair-book/blob/53734addf027528c612966ba870d76d5f0abf439/ledger/five-lots-of-two.md).

I wish you could have seen what I’d just put on the table.

## Five pairs

For four looks toss **ten** times. Write out the first five, then the other five underneath.

Make up the six faces for [One place round](one-place-round.md#put-six-on-the-table) as follows.

* For each pair give her a head if the faces differ and a tail otherwise. These are the first five.
* Put a tail in the sixth place.
* Now turn all six over if there were an odd number of heads in the first five **original tosses**.

That’s all. Use that set of six to name the date.

Even on four looks at the originals there’s a whole pair left untouched. Whichever way all the pairs came out for same and different, that last pair gives us a fair chance of turning over. Grace knows the results for at most two pairs. Each other result is independently fair.

So she has at most two relations of the kind ‘this face agrees with the sixth’ or ‘it doesn’t’. Even two of those together tell her nothing about the date. For on the six fair faces they specify three faces up to simultaneous reversal. We’ve seen [why three up to reversal are harmless](one-place-round.md#the-next-one).

For five looks give Ida **eleven** tosses, using the last one to reverse the whole original ten if heads. That keeps the pairs the same and reverses the decision to turn over.

## Why she can’t use nine

Suppose she could use nine for four looks, padding with unused tosses if necessary. I’ll just count the lists on which she chooses **23**, on a fixed quiet book as in [the bound on the pennies](one-place-round.md#why-the-pennies-matter).

The share p of those lists is positive, since the other plates take at most 4/9 each. It’s at most 2/9. In every reading of four places it’s the same, so p = m/32 with 1 ≤ m ≤ 7.

Give each toss a sign, +1 for tails and −1 for heads. Let f be one on the lists we’re counting, zero elsewhere. Write it as a sum of products of signs, including a constant. A product on s different places has level s. Its coefficient is the mean of f times that product. All 512 products have mean square one and distinct ones have mean product zero, so they give a basis and the sum of squared coefficients is the mean of f².

The constant is p and the coefficients at levels 1 through 4 vanish by the four looks. There’s a little more in the four looks than that.

### Odd money

At every higher level s the coefficient multiplied by 32 is an integer of the same parity as

~~~text
                 m × (s−1 choose 4).
~~~

To see it write each sign as one minus twice the indicator of a head. In the expansion of the product, a choice of j head indicators up to j = 4 gives, after multiplying by f, averaging and multiplying by 32, exactly m with sign (−1)ʲ. Above four it’s an even integer since we’re averaging over 512 lists and 32 × 2⁵ is twice that. Add the first five signed binomial terms by Pascal’s rule.

If m is odd we have an odd integer at **every** place on levels 5 through 8. There are

~~~text
             126 + 84 + 36 + 9 = 255
~~~

of them. But the total squares in these units, leaving out the constant, come to m(32−m) ≤ 175. So m is even, and all the coefficients are in sixteenths.

### Ten places

For the argument extend the nine to **ten** by the reversal trick. Call the new indicator F. Every even product in f stays where it is. Every odd product acquires the tenth sign too. So F has the same share p, still with coefficients in sixteenths, now on levels 0, 6, 8 and 10 only.

For each list let N be the number of its ten one-place changes that put it on 23. On a product of s signs, summing over the ten changes multiplies it by 10−2s. Thus

~~~text
      0 ≤ mean of F N
        ≤ 10p² − 2p(1−p).
~~~

Here p(1−p) is the sum of the squares off the constant. We need p at least 1/6. The only available share is **3/16**.

Write Z and Y for the parts at levels 8 and 10 of **16 F**. Call their mean squares z and y. Taking account of the extra deductions of 4 and 8 on those levels gives

~~~text
      0 ≤ 256 × mean of F N
        = 90 − 78 − 4z − 8y.

                z + 2y ≤ 3.
~~~

### Count again

Now look at the **actual number** of neighbours on each list. By the same multipliers, the sixth level drops out of this account entirely.

~~~text
               4(N + 2F) = 9 − Z − 2Y.
~~~

So Z must be odd everywhere. Its integer coefficients have sum of squares at most three. We must have either one product of eight signs or three distinct such products, each with coefficient plus or minus one.

Whenever we change any one face, 2Y changes by a multiple of four. So Z has to do the same. **Each face must occur an even number of times in those products.**

One product can’t do it. For three, the third set of eight places would have to consist of the places where the other two sets differ. Two sets of eight out of ten differ at no more than four places.

That’s her nine gone.

If she could do five looks with ten tosses, fix one face and let Grace see it. That would do four with nine. So eleven too is the least possible.

·

I’d given Ida the same four pennies behind her back all the way from no looks to three. I’d expected to have to give her another one.

[The fellow who put the whistles in](where-i-sit.md)

Reed
