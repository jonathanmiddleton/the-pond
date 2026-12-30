# Four questions

[The street](come-in-with-me.md#the-street) · [Come in](come-in.md)

## Thirteen names

The stars all stay as they were. Tell me the thirteen people you’d like at tea. I can give you all thirteen. And we’ll still read COME every time.

Look first at the houses where you’ve got an **even** number of dark buttons in the address. Eight houses, two people in each. Think of I and N as the colour of your door and ? as a pin you wear.

* Two houses of each colour. All four answers opposite.
* Two different pins in each house.

So at any of the **odd** houses, if you walk a single step you can get to all four colours. Try it. Change C, O, M or E. Every one of the eight badges IN? lives next door.

And all the empty chairs are in the odd houses. Here’s whom we can put in them.

1. If there’s anybody living in the house, you can give them tea there. Change the pin on the invitation.
2. Or you can bring somebody from next door, changing one of C O M E. Just don’t bring anybody with the same badge as somebody who lives there. The three people living alone have **different badges**, so nobody next door is turned away twice.

Anybody who comes in by one of these two rules can be told from whoever’s in the other chair in **one look** at I, N or ?.

### Is there always room?

Choose some of the odd houses. Count the empty chairs in them. I’ll show you **that many people and six over** who could sit down in one or other of those chairs.

Six over because there are just six names you haven’t asked.

Take one house. Four neighbours, two people in each. Take two houses. They can’t share more than two neighbours so that’s at least six different houses next door.

For an even house, its four odd neighbours are the addresses one change away. The four odd houses it misses are the ones **three** changes away. Those are exactly the neighbours of the house of the same colour at the other end of the street.

If two even houses missed the same **three** odd houses we’d have two houses at the other end of the street with three neighbours in common. We’ve just seen that’s impossible. So three or four odd houses have at least seven neighbours. Five or more have all eight.

~~~text
    Houses    At most this      At least this many
               many chairs        people next door
      1             2                     8
      2             4                    12
      3             6                    14
      4             8                    14
      5            10                    16
~~~

Allow one person turned away for each house where somebody already lives. That’s quite all right. The person living there can take a seat at home. We still have six over.

**Six, seven or eight houses.** Everybody next door has at least two ways in. Even if one’s shut, we’ve got all sixteen. Add the people who live in the houses we’ve taken. At least one in the six, two in the seven and three in the eight. At most eleven, twelve and thirteen empty seats. Six over again.

### A way to do the seating

Any lot of empty chairs will do. Take the houses they’re in. People who can take a seat in a house can take either empty seat there. So we’ve got at least as many people on our invitation list who could sit in one or other of these chairs as there are chairs.

Give one seat at a time to a name on the list. Suppose we got stuck. There’s a seat with nobody in it. Go and get everybody we could give it to. If they’ve all got seats, add those seats to the one we started with and go and get everybody we could give **any** of those seats to. Keep going.

There can’t be an end to this where everybody we’ve found already has a seat. We’d have more chairs than people who could sit in one. So we find somebody without a seat. Follow the way we came back, moving each person along one, filling one more vacancy.

It’s as well to do that **before** we give anybody their invitations.

[The boy’s copy](../stage/come_in.py). Python 3.10 or later. Give him the numbers of the six you’re leaving out, like this.

~~~text
    python3 come_in.py 1 4 11 14 16 19
~~~

He’ll print the sewing, and the question to ask last in each of the sixteen houses, and the two possible answers, with a plus for a cup. With no numbers he’ll try all 27,132 parties, changing the buttons and checking all thirty-two readings each time.

## Could we do it in six?

Give me six buttons and a free hand with the nineteen stars. Let me write the first four questions any way I like, even a different one at every turn depending on the answers so far. I only have to do that part **before** I hear the names. I can wait till I know all thirteen before I say which button to change on each invitation or what question to ask last at each address.

**I can’t do it.**

There are five looks, thirty-two things to tell apart. We need both answers every time. We can’t stop early or ask about the same button twice.

As before the sixteen addresses are the sixteen ways to answer the first four questions. Two places at each address. Put the stars in. The thirteen seats left must take all the cups.

A person who lives elsewhere can only come to a house on their invitation by changing **one of their first four answers**. Follow the address till the first answer that’s different. That’s the button you’ll have to turn. You might be asked different questions after that. Whichever way, you’ve got just one way of visiting that particular house and at most four visits you could pay altogether.

### How many different visitors does a house need?

**One empty chair.** At least six possible visitors besides the person living there. Otherwise I could leave all the possible visitors *and* the person at home off the list.

**Two empty chairs.** At least **ten** possible visitors.

Why ten? There are only two questions left to choose from once you’ve got here. Put the possible visitors into four piles by the answers they’d give to those two. Two from the same pile couldn’t come together. If we had nine people or fewer, leave the biggest pile and cross off all the others. At most six to cross off. We can still make up a party of thirteen but we can’t fill the house.

### Where to look

Ask the very first question. Take the side with fewer stars. Call it white. Nine at most.

Each of those nine can come to at most three **other** houses on white. Each star on dark can come to just one on white, by changing the very first answer.

If there were only eight stars on white that would make at most

~~~text
           3 × 8  +  11  =  35
~~~

ways to pay a visit. We’ve at least eight empty chairs, needing at least five ways apiece. Fewer stars on white would only make matters worse.

So nine and ten.

~~~text
           3 × 9  +  10  =  37
~~~

Seven empty chairs. If we could take them two at a time they’d need thirty-five ways in. Every chair on its own costs an extra one. So there’s just **one** chair on its own. Three empty houses and one with a single person living there. The other four houses full. Thirty-six ways wanted and thirty-seven to be had.

We can waste one.

### The one we waste

Put the houses in pairs at the fourth question. Anyone can go across to the other house in their pair by changing the answer to that question. If the house is full that’s a wasted journey.

Four full houses and three empty ones. Pair two full houses and we’ve wasted four journeys. So pair one full house with each empty one, and the fourth with the single. The one journey we can waste is from the single to the full house in that pair.

### Three people

Look at that last pair. Two sisters in one house and a man on his own in the other.

All three must be able to go across on the **third** question. There’s a full house and an empty one over there. We can’t waste another journey so all three must get to the empty one.

What’s the fourth question **over there**?

It can’t be any of the first three. They’ve just been asked. It can’t be the fourth question in our pair. The sisters and the man give different answers to that. So on **one of the two buttons** nobody in our pair has yet been asked about, all three give the same answer.

One button left.

Look at the two sisters. They’ve got the same four answers, that’s their address. They agree with the man on a fifth button. And both must be able to come and visit the man at his house, changing just the fourth button. So both must be different from him on the last button. Otherwise we couldn’t tell the visitor’s cup from the man’s star.

We’ve given the two sisters the very same mat.

Reed
