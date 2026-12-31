# The four fingers

For [At the other bell](at-the-other-bell.md) and [the landing light](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8244927302).

Here’s a rule for leaving [three lights on](one-light-on.md) so Fold can sleep through five. One light each evening. Add up the girl’s three evenings. Give him her 210 sums and an empty apron.

* Three **different** windows.
* No two joined by a road.
* Nobody in [the street](the-street-outside.md) with roads to all three.

That’s all. **One way** to fill his apron to get the five.

## Hands

Put one thumb down on any house. Spread out four fingers across the street. One on each house you can’t reach from the thumb in a single step.

Sleep once under each of the five.

With the other hand turn on three lights.

* Light three fingers. Or
* Light two fingers. Take the road from each unlit finger to their one common neighbour. Light that window too.

No window reaches three fingers. It would have no neighbour left in common with the thumb. So the two ways of switching on abide by the rule above.

Now take your hand away. Given any lights that abide by the rule, see if you can put the thumb back.

Two of your lights at least are on the same side. Your thumb’s on the other side. **It’s the only dark window on that side without a road to a light.**

If you’ve lit three on one side, between them they reach six neighbours. Three each, three shared between two, none shared by all three. Leaves the thumb.

If it’s two on that side they reach five. Leaves the thumb and your third light. The third light reaches two of the four fingers since it shares just one neighbour with the thumb. They have to be the two dark fingers.

Fourteen thumbs. Ten choices of lights for each. [The count](../stage/the-other-bell.py) is 140 out of 560 lists of three, if you allow repeats and forget the order.

## How to fill the apron

In the girl’s apron we’ve the corners once for each light they visit and the roads once for each light they miss. Allow a light at the same window on different evenings in this reckoning.

Make just these changes. Read **sleeps** as the number at all the houses in the address together, even if the address takes you right round a circuit.

| Address | Add |
| --- | ---: |
| House | sleeps |
| Road | sleeps − 1 |
| Corner | 1 − sleeps |
| Circuit | sleeps − 2 |

To try this with lights at A, B and f, take g for the thumb. [Run the little book](../stage/the-other-bell.py) to get all 105 counts on each side.

The sums on [all three sorts of slip](the-street-outside.md#at-the-window) come out right.

* A corner and the two pieces of it. Sleeps cancel, one back and one on.
* A circuit and two corners dividing it in half. Sleeps cancel, two back and one on twice.
* Two circuits and a road giving the whole street. Five sleeps. Two back twice and one back.

And we needn’t spend anything we haven’t got.

* On a road we could need one and we’ve at least two.
* A corner can touch two sleepers only if it goes from finger to finger. We lit every one of those corners.
* A circuit going through the thumb visits two of its neighbours. The third house on the fingers’ side is a finger. A circuit missing the thumb can take at most one of its neighbours. Take two and it would need the thumb to get from one to the other. So every circuit comes to **at least two** sleepers.

## No other way

[Fold’s reckoning](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8244927302) gives us that little table whenever he’s slept through five.

Try it from scratch. Take the change on any road away from the sleeps at its two ends. This gives the same number on two roads round a corner, by the slips for the two ends of that corner. So the same number everywhere. Call it k.

That makes the change on a corner k minus the sleeps on it. On a circuit it’s the sleeps minus twice k. Two circuits and a road make a slip, so five sleeps have to make five lots of k. **k is one.**

Which means every circuit needs at least two sleeps, whoever put the lights on. Pick a road. The rest of the street divides into two circuits on [a slip](the-last-light.md). So there’s at most one sleep on that road.

Five different houses, no road between any two.

* Five on one side won’t do. Take the two without sleeps. Add one of the five that doesn’t share their common neighbour. Those three make a circuit with only one sleep.
* Two and three won’t do. The two have five neighbours between them. Nowhere for the third of the three.

So the thumb and the four fingers. The four fingers have six corners between them, each needing a light. The six middles are all different, since nobody’s a neighbour of three fingers.

With no finger lit you need six lights. One lit finger would leave three corners to light separately. Two lit fingers leave one. You know the rest.

## Not one evening

Take a whole evening out, with the right marks for its date. Apply the same reckoning to that evening and to the two left over. The sleeps in each pile are five times a whole number. All five must be in the same pile.

But we needed three lights just to see round the six corners.

Reed
