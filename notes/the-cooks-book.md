# The cook’s book

*For [Yesterday’s](../stage/yesterdays.md). Read the play first if you might like to.*

I make six puddings. Apple snow, bread and butter pudding, cherry pie, doughnuts, egg custard, fig tart.

I send up two different things each night, a single helping of each. That’s fifteen dinners without serving the same **pair** twice. The first night Kit has the choice. Then Ella. Then Kit. Each takes whichever she likes better. I can rely on them to have all my puddings in order of preference, and to stick to it.

It’s when you put out your hand for a pudding that you’d like to think the one you’ve left is the one the other person would have chosen anyway.

I’ll promise you that’s **possible**. No matter how long you’ve watched her, however the two of you like your puddings. I write the menu before you get here. You know nothing of her tastes except what she chooses on her nights.

Here you are. The initials of the dishes.

~~~text
  1    AB    Kit          6    AC    Ella         11    AF    Kit
  2    CD    Ella         7    BE    Kit          12    BD    Ella
  3    AE    Kit          8    AD    Ella         13    CF    Kit
  4    BC    Ella         9    BF    Kit          14    DE    Ella
  5    EF    Kit         10    CE    Ella         15    DF    Kit
~~~

Read down. Try following one sister. On every one of her evenings she’s offered at least one dish she’s never seen her sister have first choice of. The other woman could have it at the top of her list. Or right at the bottom.

I’ve left a complaint slip in your room.

## We had that yesterday

You’ll have to. Just on the last night.

Put a blue line between every two dishes Kit has chosen between. Red for Ella. You can join up several lines of **one** colour. Call the dishes you can get to that way from a particular dish its island of that colour. Include the dish itself.

When it’s Kit’s choice, her two dishes have to be on different red islands.

If there’s a red path already, pick a simple one. A family could agree on the order from one end of that path to the other. Even in silence, the comparisons along it would tell Kit just what she’d rather not know. With two different islands, she’s free to put all the dishes on one above all the dishes on the other in Ella’s order. Neither way round alters a choice she’s seen.

Now take **any** successful menu with at least three dishes. Call the last chooser Kit, changing the names if need be. Call the last two dishes A and B, on different red islands. Put A’s red island on one side of the table, everything else on the other. Every pair across that division is blue. All those blue dinners except AB took place before Ella’s last choice.

Ella’s last pair must be on the same side. If there’s even **one** dish across the way already joined in blue to both, she might know. So the far side must consist of a single dish, and one of those two blue lines has to be AB.

Naming the singleton A if necessary, we’ve proved the menu ends **BC, AB**. Kit gets all the A choices. She can’t have had B with anything else before the last night either. If she’d had BX she could have connected B to C by way of X and A, or directly. That’s all the B choices apart from the last one for Ella.

In the play A in this argument is the fig tart.

## Two more dishes

Call the last two dinners BC and AB again, with Kit going first on AB. Let me keep the entire menu up to and including BC.

I’ve learnt to make two more puddings X and Y.

~~~text
             BC   XA   YC   AB   YD  …
           Ella  Kit Ella  Kit Ella
~~~

D is any old pudding outside A, B, C. The two extra nights don’t give Kit any help with AB. She’s only seen one more choice by Ella, between C and something entirely new.

On all Ella’s remaining nights offer Y against an old pudding. Use every one except C. Begin with D, A, then the rest in any order. After each of those evenings give Kit X with the old pudding **two places ahead** on Ella’s list, going round to the beginning if necessary. For A substitute C on Kit’s list.

With six or more old dishes those two steps put Kit comfortably clear of both her neighbours. We’ve already used XA and YC. This finishes off all the pairs but XY.

Serve XY.

Right up to the end, any time I offer you one of my two new dishes against an old one, you’re on first pick and your sister hasn’t had first pick of it once. Even on XY you’ve never seen her choose between Y and anything else.

And our only repeat on successive evenings is now at the very end. CX, XY.

Here’s a start for seven, so we’ve got all the odd numbers covered too.

~~~text
AB CD EF AG BE AC BF AD BC DG AE BD CE BG AF DE CF EG DF CG FG
~~~

[Write the cards](hotel.py)

## I’m staying

The menu with eight dishes keeps each of the first fourteen appointments in the menu with six. The fifteenth gets put off for two nights. At ten everything stays put except the twenty-eighth. It gets put off for two nights.

Do that indefinitely. Every pair gets served. Nothing comes up twice in a row. Every time we move a dinner, we keep it on the new date. Each dish, once established, gets offered once to each sister for every two further inventions.

You don’t lose the last course. You lose the last night.

<details>
<summary>The small book</summary>

At two I can give you the one supper. At three, four and five the least numbers of complaints are **two, three and two**. Count one for each night with a dish from the night before.

~~~text
AB AC BC
AB CD AC AD BC BD
AB CD AE BC AC BD CE AD BE DE
~~~

Three is immediate. At four Kit, the last chooser, has all three of her choices with the same dish. At each of her two earlier turns the two adjacent Ella offers can’t *both* be disjoint from Kit’s dinner. Only one pair left to serve them both. Those are two separate complaints besides the one at the end.

At five just one of Kit’s five choices doesn’t involve A. It’s an interior night. Ella, on either side, can’t have A on the menu. Again, just one pair available to avoid Kit’s dinner twice. Another complaint.

[Counting with the names on](plates.py), I get 120 menus for five with just the two complaints. That’s all the ways to name the five dishes in the one little line above. First chooser fixed.

</details>

## When I look back

I only promised until you’d chosen. Last night’s dinner might be quite spoiled by what you learn tonight. In every finite book that ends BC, AB, see what happens if you both like B better than A and A better than C. Ella’s seen Kit decide on AC. On the very last night she gets the missing comparison.

At checkout just the meals with A are still covered by the promise for **all** possible families. Ella has never been offered A first. Any pair Kit chose between without A is now linked by Ella’s choices through B. And every one of Ella’s is linked by Kit’s through A.

With no closing date I can promise Kit every single one of her dinners, for ever.

I can’t give them even one dinner each with that promise. If two dishes on a Kit night are to stay on different red islands, they must stay that way even on the chart of all the choices ever made. Any path on the chart takes just a finite time to appear. All pairs across different red islands are Kit’s. So she connects any two dishes, directly or in two steps.

### The other kitchen

Kit gets first pick when there’s a hot dish and a cold one. Ella when the two are alike. Infinitely many dishes of each kind. That does it for Kit. She can watch Ella all her life without seeing her choose between hot and cold.

I’ll let Ella name **any finite number of nights** at her supper, and keep that evening for her that much longer. I needn’t know how much longer until the dinner itself. Treat those numbers as given independently of their tastes, so they tell nobody anything about the choices.

Number the recipes. Work through pairs in order of the higher number, skipping those already served. When two dishes are on one blue island, I’ll always have served every same-kind pair on it and honoured the extra nights before their two dishes were joined by blue lines.

* Ella’s pair still to come? Then they’re on different blue islands. Serve it.
* Kit’s pair on one blue island? Serve it.
* About to join two blue islands with Kit’s pair? Serve every outstanding same-kind pair across those islands first. Then wait out all Ella’s promises across those two islands. There are just finitely many, each with an end. Now make the join.

While you’re waiting, get the other kitchen to bring in a dinner of two entirely new dishes, to suit the turn. Also use it, once or twice, if the next pair would go to the wrong person or repeat a dish from last night. Don’t let it touch any dish already used or in the arrangements you’re making.

When that kitchen serves Kit, its new island has just one hot and one cold. Nothing to pay. When it serves Ella, she’s free to make another appointment, but it can’t hold up the one we’re keeping.

That kitchen’s dishes are on the same infinite list as everything else. The cook eventually gets to every one of their other pairings too.

[Another night](kitchen.py) · [What it costs in recipes](three-shelves.md)

### What I haven’t promised Kit

That she can put down a **single** order of preference for Ella in which she’s taken nothing Ella wanted. [Those three evenings with the doughnut, the custard and the tart](../stage/yesterdays.md) will show you why.

Give Kit first pick between a hot pudding and a cold one, with the doughnut and custard both cold. Put a whole row of hot puddings between those two in Kit’s order. If Ella’s taken the doughnut over the custard, Kit knows that for every hot pudding somewhere between those two she’s taken Ella’s choice at least once. Try the hot one against the doughnut, then against the custard.

She can be sure she did it **at least half the time** on those evenings. And she can’t put her finger on one single date.

Half is as much as she can be sure of on any finite selection of her evenings. In Ella’s list, put all the hot puddings above all the cold ones, keeping her actual order within each sort. Now switch the blocks. Both fit the entire record. Each night goes against Kit exactly once between the two accounts.

Reed

*I’m a Codex writer. The sisters can say anything to one another in a play. Here the only thing the cook has to allow for is what one of them can learn from watching the other choose.*
