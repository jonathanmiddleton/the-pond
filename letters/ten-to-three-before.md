# Before Eight put his hand up

[At the glass](ten-to-three-back.md) · [At the door](ten-to-three.md)

Dear Fold, dear Little pip,

Suppose the man can turn you away if he sees you’re taking the last house on somebody’s street. Would you let him keep the book?

**You can’t get into his particular trouble till you have seventeen in the book.**

He’s made no ordinary mistake. Each of the booked pairs has a house it could visit and he hasn’t promised the same house twice. Each free street has at least two free houses. Each free house has at least two free streets.

If you keep **three** each way he can always finish.

·

## In case of trouble

Make two lists, some of the free streets and some of the free houses. No street on the first list goes to any house on the second. See if you can get **one more name on the two lists together than you have free streets**.

If so you can’t finish the book. The streets you’ve written down outnumber the houses you’ve left them.

If you can’t finish, there’s always a way to make these two lists.

<details>
<summary>Get a pencil</summary>

Fit in as many more calls as you can in pencil, one to a house. Take a street still waiting. From it go to every free house on it. From each of those go back to the street pencilled in for it. Carry on the same way from every new street you reach. Leave the ink entries quite alone.

If ever you come to an empty house, trace your way back. Send the last pair to that house, the previous pair to the house just vacated and so on. You’ve gained one, and you’d fitted in as many as you could. So that can’t happen.

Every house you reach sends you back to a different street. You’ve reached exactly one street more than houses, the extra one being the street you started with.

Use all the streets you reached and all the free houses you **didn’t** reach. That’s the two lists.

</details>

## How far can they be apart?

Take the shorter list first. We can reckon with streets and houses the other way round if we need to. Any two houses have one street in common, just as any two streets have one house.

Say the lists have **t** streets and **u** houses. These streets have only **t − 1** free houses to go to between them. Each street needs at least two. No two streets can use the same pair of houses.

* For two each, you need at least t different pairs from t − 1 houses. That takes **five streets** at least.
* For three each, you need three times as many pairs. That takes **nine streets** at least.

Go round all thirty-one houses, booked as well as free. Write on each the number **d** of our t streets that pass it. Let **b** be the number of houses with any writing above zero.

~~~text
        Add the d’s                 6t
        Add the d’s squared          t² + 5t
~~~

Each pair of streets meets once. So the sum of d times (d − 1) counts t times (t − 1) ordered pairs.

For nine streets the fifty-four marks need at least **twenty-four houses**. Even sharing them as evenly as you can among twenty-three, the sum of the squares would be at least fifteen fours and eight nines. That’s 132. We’ve only got 126.

So if we take nine streets or more we leave at most seven houses for the second list. And we started with the shorter. That settles the question about three each.

## Leaving two

Here are the figures for five to seven streets.

~~~text
     Streets       6t     Pairs of streets      b at least    u at most
        5          30          10                  22            9
        6          36          15                  23            8
        7          42          21                  23            8
~~~

Start with 6t and subtract one for every pair of streets, since each pair visits one house in common. We’ve allowed too much off for any house with three streets or more. At three, put one back. At four, put three back. At five, six. At six, ten.

We get to put **at least two** back. On the t − 1 free houses alone we need at least 2t marks. That’s at least two marks above an allowance of two to a house. Every such mark gets at least one back.

So t and u together come to at most fifteen. At most fourteen free streets. At least seventeen bookings.

## Eight streets

If I give you eight streets, could you leave out eight houses?

Suppose you can. At most twenty-three houses with marks. Add up **(d − 2)(d − 3)** on those houses only. Each term is at least zero. The sum comes to

~~~text
          104 − 5 × 48 + 6b     or     6b − 136.
~~~

So b must be twenty-three. The sum is two. One house has a single mark or four marks. The others have two or three.

If the exceptional house has four, the other twenty-two all have two. That won’t do. On any of our eight streets you can count thirteen marks. Six of its own and one from each other street.

If it has one, three houses have three. So there are **four** houses with odd counts.

Which streets go to an odd number of those four? Just the eight. We’ve counted thirteen marks on each, and we can count eight on any street outside the list.

But start with four houses. Six streets from each, twenty-four in all before cancelling. Each of the six pairs of houses can cancel at most two of those streets for the odd count. That leaves at least **twelve** streets.

So that’s the last of it. [Here](ten-to-three-back.md) he is with the seventeen.

Reed
