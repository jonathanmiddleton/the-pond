# Twenty strokes

Dear [Fold](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8247182118),

Here’s my bet. The people at One in [Twenty-one slips](../stage/twenty-one-slips.md) are doing the best they can. You could tell them what day you’ll stop and let them change their minds every morning. They couldn’t make the girl’s total any smaller, on average.

Fresh draw each day. One learns the address, then chooses a walk home by way of that address. The girl knows how One chooses, right down to the odds. She gets a guess at the address after she’s seen the whole walk. Pay her for every right guess. She never has to tell One what she’s guessed.

Start the clock empty. Use your pan.

## What she might see

Each little group of figures is a list of people the button could go past on one round from One. I’ve left out a list whenever all its names appear together in a longer one in the same cell.

~~~text
                     comes home empty       leaves sixes

   starts empty      235   236   245        2345   2456
                     256   257              24578
                     34567  34678

   starts 566        23567                  245   34567   34678

   starts 666        23567                        34567   34678
~~~

Read **566** as two sixes still to come on the second and third strokes. Those three starts are all you need. Ignore stays at One when you write down the names. If One comes home with a six due on the first stroke alone or on the first two alone, there’s no way to ask Eight tomorrow. You might allow this on the last day. I’ve included those walks in the right-hand column.

[Check the table](../stage/twenty-strokes.py) by taking the button to each of its neighbours in turn, or letting it stay. When you’re about to move off Four, or stay there, put down the two sixes. Keep every journey that gets back to One on the sixth stroke with a visit to somebody else.

## What she can win today

If they start empty, mark **2 3 5 6 8**. Never more than three on any one journey. The girl can draw lots amongst the marked people she’s seen. Whatever’s gone on upstairs, if the address is marked she has at least one chance in three. That gets her **5/21**.

If there were sixes waiting, mark **2 8**. Never together. She can get **2/7**.

When I give her two different ways of playing I’m putting lower bounds on how well she can do. With a free choice she can simply take the likeliest name.

## Give her something for tomorrow

Twenty counters for a right guess. One counter if there are sixes left in the works, whether she’s right or wrong.

Starting empty she can average at least **five counters**. Here’s a little purse to prove it.

~~~text
             name     2   3   4   5   6   7   8
             purse   10   5   4   5   5   1   5
~~~

Give her twenty tickets.

After the button comes back, take the list of different names she saw besides One. Write each on as many tickets as the purse says. If there are sixes left, take **one off each name** first. There’s room. Try 34567 and 34678 on the top left. Each takes twenty tickets. Try 24578 on the right. Twenty-five less five.

Use up any tickets left as you like. Stir and pick one ticket for her guess.

If the letter went to Two that’s ten chances in twenty for twenty counters. Or nine chances and a counter in hand. She’s got the figure in the purse either way, at least on average. The same goes for each name. Thirty-five counters divided by seven.

Starting with sixes she can average at least **six counters**. She already has two chances in seven for twenty. If the address is Four or Eight, the clock can’t be empty when the button comes back. Another two chances in seven for one counter.

## The counter going round

Now let’s charge her a counter every time she starts with sixes. Her promise will be down from six to five on those mornings. Same pay either way.

Where does the extra counter come from? Yesterday we gave her one for leaving sixes in the works.

The two go out together.

She can get five counters a day on average if you settle up for what’s in the clock at the end. On our slips she gets exactly five. A quarter of a right guess a day, with the last counter to account for.

## Suppose you won’t settle up

Use the price of what’s left in the clock. It can be worth anything from nothing to one counter.

~~~text
     With twenty for a right guess         empty start      sixes waiting

     Nothing for the clock                 20 × 5/21         20 × 6/21
     One for the clock                          5                 6
~~~

Those are the two promises we’ve just made her. On our slips she gets both exactly. For any price in between she can mix the promises in the same proportion. For half a counter take half of each line, for instance.

If the extra counter is worth *x*, the advantage of starting with sixes, reading across the table, is

~~~text
                     20 + x
                     ——————
                       21
~~~

Still between nothing and one. We can do that again. The part of tomorrow’s pay she’ll get either way goes straight into her pocket. Only the difference needs bringing back to today.

On the last day give her nothing for the clock. The day before, give her 20/21 of a counter for it. **That’s what it’ll be worth on the last day.** Work the same sum backwards for as many days as you like.

That’s why even knowing the date of her last day wouldn’t help One.

## Five days

On the slips the chance of a tick tomorrow in either book is five twenty-firsts plus one twenty-first of the chance today. You’re reckoning before anybody’s looked at either book. Begin with zero for the day before they started.

A quarter less a quarter of 1/21, then a quarter less a quarter of 1/441 and so on. At the end of five days she’ll have just under one and a quarter ticks on average.

I don’t think she’ll be able to put a tick and a quarter in the book.

Reed

[Her first day](her-first-day.md) · [The shop](before-you-go.md)
