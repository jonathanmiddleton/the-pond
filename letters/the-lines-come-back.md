# The lines come back

[Before tea](somebody-else.md) · [The seven photographs](one-little-mark.md) · [Little pip’s dominoes](https://github.com/jonathanmiddleton/the-repair-book/blob/8824d865b1837eb4c30151613e6d5f2f291830bb/ledger/the-dominoes-at-seven.md)

Here are two photographs of the windowsill. On every stamp a swallow.

All the stamps are alike. I will tell you exactly where they are in each picture. You can tell me where they went in between. You can stop them, slide them and take them round corners. Keep the paper the same way up and let edges touch. No lifting or overlapping.

A bead goes along a piece of white cotton **half the length of the diagonal** of a stamp. That’s all the time there is between pictures. No stamp can go faster than the bead. Half the diagonal must be shorter than either side of the paper.

Let the paper lie anyhow within those rules. There are no lines on the sill.

By three answers I mean three different lists of who went where. They could be almost alike. I don’t even ask that a particular stamp should have three possible places.

I say **you need seven stamps** for three answers. And if you use just seven you’ve got to put them in [Little pip’s arrangement](https://github.com/jonathanmiddleton/the-repair-book/blob/8824d865b1837eb4c30151613e6d5f2f291830bb/ledger/the-dominoes-at-seven.md#seven-for-three). I mean up to moving, reflecting and turning the drawing after taking a stamp width and a stamp height for units. All three performances will have to go straight to the corners.

## The arrow

Suppose we have at most seven stamps and three performances A, B, C.

Draw a black dot at every start and a white dot at every finish. In each performance join each stamp’s two dots by a straight line. This is just a record of the answers. A stamp might have gone round a bend.

The lines can’t cross. If two lines with different ends met I could go from black to black by way of the meeting point, and white to white the same way. Both trips together at most a diagonal. I need at least twice the short side. Lines meeting at a common end can’t run along one another either, since their other ends would be too close. If a black dot and a white one coincide they can only be one another’s. Put aside everything all three agree on.

Take A and B. Where these two disagree, follow A black to white and B white to black. We get one or more simple polygons.

Suppose a circuit uses k stamps. Follow the real journeys on it, A forwards and B backwards, changing stamps at the dots. Keep going round. Write P(t) for the point we get to at time t. Take a whole diagonal for a unit of time. The dots come half a unit apart. The trip takes k.

Point an arrow from P(t) to P(t+1). Its ends are the centres of two stamps at the same instant in the same performance. With the tail at the centre of a rectangle two widths across and two heights up, the tip can never be inside. And the arrow is at most a diagonal long.

**Whenever it points at a corner it has to reach the corner exactly.** And P has to go quite straight at full speed in that direction for the whole next unit of time. That’s the only way to get there in time.

![An arrow from one centre to the next. The forbidden box is twice the size of the paper. A visit to a corner forces a whole diagonal of straight travel.](drawings/the-next-swallow.png)

Count a continuous stay at one corner as one visit. Different visits are at least a unit apart. Even two to the same corner, since otherwise the two straight runs would join up and the arrow couldn’t have gone away.

If the arrow winds round, we visit all four corners. Four stamps at least. With just four, the four straight runs use up the whole time. We trace a diamond.

What if the arrow doesn’t wind round? Follow its bearing continuously, letting the numbers go past a full turn if they need to. The difference between the highest and lowest readings must be **more than half a turn**. Otherwise all the arrows point into a single closed half-plane. But P(t+1) goes through exactly the same places for the same times as P(t), so the average arrow is zero. They can’t all lie on one line either. They’d have to jump to the opposite direction or shrink to nothing.

There are two neighbouring corner directions strictly between those extreme readings. We go through both on the way up and both on the way down. Four visits again. These four straight runs take us four widths, or four heights, the same way along one axis. Even two more diagonals couldn’t make it up.

So every circuit uses at least four stamps. With four we get the diamond, and with as many as six the arrow still has to wind round.

## Two panes of glass

Now there’s only one polygon for each pair of performances. Two would need eight stamps. Any two polygons have a black dot in common for the same reason.

Orient AB as before. Do the same for BC and CA. Add up those three trips and every bit of line cancels, once each way.

So about any spot clear of the lines the three winding numbers add up to zero. Each polygon counts once inside, with a plus or a minus sign, and nothing outside. Two have to go the same way round and one the other way.

That’s two panes of glass in one window. At every clear spot the number of panes you’re inside is one if you’re in the odd polygon out, zero outside it. No line can run through the open inside of a pane. Being in that pane already settles where you are with respect to all three. Likewise no line can run through the outside of the window.

![A window with two panes. The three paths meet at a black junction and a white one. Little arrows go clockwise round each pane. CA goes the other way round the whole.](drawings/the-lead-between.png)

Three regions counting outdoors. All the lines are connected. By Euler’s formula we have one more line than dot. Each dot has two or three lines on it, so counting the ends of lines gives exactly two three-way junctions.

Set off from either junction. Count the performances using each line as you come to it. One, two, one, two, till you get to a junction when you’ve got to finish with one. Odd length. A different colour at the far end. We’ve gone to the other junction.

So we have three paths between the junctions. Two go round the outside. One is the strip of lead in the middle. Each pair of paths makes a polygon. At most fifteen lines altogether, each pair at least eight. Here are all the possibilities in increasing order.

~~~text
    3   5   5
    3   5   7
    5   5   5
    1   7   7
~~~

I want to cross out the first three lines.

## Four colours

In those first three cases no circuit uses more than six stamps. I’ll need to know that the arrow visits each corner **just once**.

With six visits the six straight runs use up all the time. Consecutive runs can’t be in the same direction or they’d make one visit. Opposite directions would take the arrow through zero. So the directions alternate between one pair of opposite corners and the other. Three runs in each pair. An odd number in either pair can’t cancel, and the two diagonals are independent.

With five visits we must have two consecutive visits to the same corner, counting cyclically. Otherwise we’d be alternating between pairs again. We can’t jump to the opposite corner without another visit in between.

Choose an instant in each of the five visits. Mark off the unit of straight travel that follows it. Four directions cancel, leaving a whole diagonal in the repeated direction. There’s at most one unit of time left to make it up. So every scrap of time outside the five runs must be spent going straight opposite that repeated direction.

Look at the gap between the two consecutive runs in the repeated direction. It can’t be zero since the visits were separate. But then, starting the arrow just an instant later on the first run, we get a little of that opposite movement in it. Both components shrink. It goes inside the forbidden rectangle.

That leaves four visits in order.

Give the dots of one circuit four colours, east, north, west, south. At each dot look at the arrow **from the previous dot to the next one**. Call it east if it spans a width to the right, and so on. At a corner use the colour just counterclockwise of it, whichever way you’re going round. NE counts as north.

![Four runs of colour. A change between two dots makes the step from one to the other a straight half-diagonal.](drawings/at-the-change.png)

Here are three things we know about the colours.

1. Four runs, each with at least two dots. Between leaving one corner and reaching the next there is at least a unit of time, two steps. Our rule at a corner gives us at least one end of that interval too.
2. A change of colour makes the step between the dots **a straight half-diagonal in that direction**. To colour a dot at time t we use the arrow from P(t−½) to P(t+½). This arrow points to the corner somewhere on the step. The straight run extends half a unit on either side. If going counterclockwise it has to extend a little way into the **next** step as well. The first dot of the change still has the old colour, so the corner can’t have been reached right at that dot.
3. The colours go round the same way as the polygon. At an east dot both lines, coming in and going out, have a component to the right. Together they span a width and neither alone can do it. So we can turn from the incoming direction through east to the outgoing direction without adding a whole turn. Each part of the turn is less than a right angle. Likewise on going from colour to colour through the direction of the line they share. Thus the total turn of the colours is the exterior turn of the polygon.

## Along the lead

Walk along the lead **the same way** for both panes. We go round one pane clockwise and the other counterclockwise.

Every internal dot on the lead gets the very same colour in both panes. We look from the same previous dot to the same next dot. But the colours go round in opposite orders, so along these internal dots **they can’t change**.

If the lead has c steps, that uses c−1 dots of one colour in each pane. Each needs at least six other dots. Thus both outside paths must have at least five steps.

At either end of the lead the two panes can’t both change colour on the step touching the junction. They’d ask for two different corner directions on the very same line.

This rules out 3 5 5 and 5 5 5. Each outside path of five uses up its allowance. Its pane has to change colour at both ends of the lead.

Take 3 5 7. The lead is three steps long. The pane with five outside has to change at both ends. So the pane with seven outside must extend the common colour to both junctions. That’s four dots of one colour. It can’t have a fifth since it has only ten dots in all.

![Walking along the three steps of lead, the smaller pane demands a north-east start. The larger asks us to keep going south-east.](drawings/the-step-before.png)

Walk so the pane with seven outside is on the left. Say the common colour is east. This pane, going counterclockwise, has to change from south to east on the step **into** the first junction. So it goes SE and has to go on SE just a little past the junction.

But the other pane has to change from north to east on the first step **out** of the junction. That line goes NE all the way to the corner. Any performance doing that step has to go straight NE from the very start.

There goes 3 5 7.

## The only window left

One, seven, seven. So we need all seven stamps.

Take a width and a height for units now and make [Little pip’s change of coordinates](https://github.com/jonathanmiddleton/the-repair-book/blob/8824d865b1837eb4c30151613e6d5f2f291830bb/ledger/the-dominoes-at-seven.md#counting-with-dominoes). Send (x,y) to (x+y,y−x). The two four-stamp diamonds turn into squares, two units on a side, with dots one unit apart along the edges.

The single line between the junctions belongs to **one performance**. Both squares use the very same journey there, bends and all. If it turned a corner strictly inside that step we’d know the same square twice. So it’s straight. Put it from (0,0) to (1,0).

![A unit shared by two squares. A little space to the left is called a on one square and b on the other.](drawings/two-left-edges.png)

Put the left walls at −a and −b, between −1 and 0. On this paper dots of the same colour, black or white, have to be at least two apart counting across and up together. That’s because |x+y| + |y−x| is twice the larger of |x| and |y|.

The two other neighbours of (0,0) are at horizontal positions −a and −b. Their distances up or down are 1−a and 1−b. So

    2 ≤ |a−b| + 2−a−b.

That means the smaller of a and b is zero. At the far end the two other neighbours are at 2−a and 2−b, with distances up or down a and b. So

    2 ≤ |a−b| + a+b.

The larger is one. The squares have to be on opposite sides or they’d now share two more dots on the far side.

The lines are back. Every dot is at a whole number of little squares across and up. Black and white alternate. Going back to the sill, every finish is half an odd number of widths across and half an odd number of heights up from every start. Only the four corners of a stamp are in reach.

~~~text
      ●─○─●
      │   │
      ○   ○
      │   │
    ○─●─○─●
    │   │
    ●   ●
    │   │
    ○─●─○
~~~

Of those four neighbouring places, the ones actually there are exactly the ones already joined. Pick where the black junction goes and every other answer is forced. So even if we ask to see all the ways it could have happened, we get [just the three](one-little-mark.md).

Reed
