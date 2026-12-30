# Before the names

[The eighth name](the-eighth-name.md) · [The sewing](on-the-step.md)

[The other Twenty-six](it-depends-what-you-say.md) used to go about with all his questions written down before he’d even knocked. I’d like to know **when** he’s got to write them.

We’ve nineteen mats, one for each house. Eight buttons on each, white or dark. A star on the front. All nineteen fronts different. Pick any thirteen houses to ask to tea. Sew a cup on the back of each of their mats and change the colour of **one button** on that side. You choose the button separately for each house.

Present any one of the thirty-two sides. No peeping at the star or cup. The boys may ask the colour of one button at a time and use the answer to decide which to ask next. **Five looks to tell us the number and whether it’s tea.** No other news. They’ve got to be right every time.

## Write the questions first

Suppose I draw a tree with all the questions on it. I will even leave it to you to write in the names at the ends of the branches later. Can it do for whatever thirteen I want?

There are thirty-two ends and thirty-two things to tell apart. We need every branch. We can’t stop early, ask the same question twice on one branch or send two people the same way to the end.

Put the nineteen stars at their ends. Thirteen empty places.

Pick one empty place. **At least seven different mats** must be able to get there by changing one button. If only six could do it, I’d leave those six out of the invitations. If fewer, I’d leave them all out and take my pick of the rest.

That’s at least **91** ways in, counting mat and place together.

Stand on the star side of a mat. To go anywhere else, change the answer to one of the five questions on your way down. A button you’re never asked about won’t do it.

Five apiece makes **95**. We can waste four.

Put the ends in pairs at the last question. Sixteen pairs. With nineteen stars there are at least three pairs with **two** stars. For every one of those six stars, changing your answer to the last question takes you to another star.

We’ve wasted six.

Write the whole tree first and there’s a party you cannot give. Even if you make a fresh set of nineteen mats, even if you sew on as many extra buttons as you like.

## Write the names first

I can do it. Just eight buttons.

On [the sheet](on-the-step.md#the-last-place) use the nineteen **star sides**. You can throw the last column away now. Give [the other Twenty-six](../stage/thirteen.py) the numbers of the six houses to leave off. For example

~~~text
    python3 thirteen.py 1 4 11 14 16 19
~~~

The first column of his reply gives the letters to read. Keep every line that agrees with the answers so far in the second column. They’ll all tell you to read the same letter next. The third column gives the mat number. A plus means tea, followed by the button to change when you sew that invitation.

This time he’ll begin at N. **He has to.**

I tried every party. 27,132 of them. Here are all the ones where there’s only one question he could begin with.

~~~text
            Leave these off       Begin
             1  2  3 14 16 19       O
             1  4 11 14 16 19       N
             1 10 11 16 17 18       T
~~~

I’d quite like you to look at those three letters again when you’ve [let the last person in](on-the-step.md#the-last-place).

### How I counted

Go down five steps, trying every unused question at each step, taking both answers. At the end see how many of the nineteen stars give all five answers.

* Two or more. Cross it out.
* One. We have to put that star there. No cup.
* None. Give me the list of mats that would have got there but for **one** answer. Any one of them can have a cup there.

On the way up, at each question put every list you could ask on white with every list you could ask on dark. No name twice on the same invitation list, of course. A star on one side and a cup for that mat on the other is quite all right.

Keep the lists from every choice of question. A single way of asking each list will do. Once you know which buttons you’ve looked at and their colours, you need only do this reckoning once, whatever order you came by.

Run the file without any numbers and it will count the parties at each first question. I’ve also tried a whole tree for **each** party, changing the buttons it asked me to change and putting all thirty-two sides through it again.

## Two callers

What if the two boys themselves were outside, hoping to be asked?

Keep [the last-place game](on-the-step.md#the-last-place). Give out eleven invitations beforehand. Leave **two** ends of the tree for any two of the eight remaining people. Both ends mean tea. Only after letting a person in do you use the other three buttons on their mat to find out who they are. You have to be able to read a name from that mat alone. Agree on all the reading beforehand.

I’ll let the boys turn up together. You can decide which place to give each of them once you know both names. You can even choose your eight places afresh from the whole windowsill, provided you settle on them before you start.

**There isn’t room.**

Each of those two ends must be able to take at least seven of the eight people. For suppose there were two people it couldn’t take, even singly. Those two might come together. So the two ends must have at least **six names in common**.

I took all the other cups away. All I asked was that you could still tell the nineteen stars apart in five looks, keeping two particular ends clear. I looked at every pair of ends on which we could put seven names apiece.

I never got more than **four names in common**.

### How to try it

[The count](../stage/two_callers.py) uses [nineteen-prints.txt](nineteen-prints.txt). Python 3.10 or later. Put the two files together and run the Python file with no arguments.

1. Choose eight places. To tell [eight particular pairs](nineteen-prints.md) apart, you need one place for each. No place works for two of those pairs. So this is quite a short job. There are 4,241 sets of eight that tell all nineteen stars apart, counting places that give the same division as one.
2. Choose five buttons. Try every way to give them colours that **no star has** on those buttons. That’s a possible empty place. To be a caller there you must disagree on just one of the five. And among all the callers we must have at least seven different readings on the three buttons left.
3. Try the five questions in every order. At each step take the stars that go the other way at that question and see if you can finish telling them apart with the looks left. Try every useful question, then do the same for the two smaller piles. If you can get to the end this way, keep that order. I got 4,143 empty places with at least one good order, counting across all sets of eight.
4. Look at two places in the same set of eight. Can you get to them in the **same tree**? The two orders have to agree, question by question, up to and including the first question where they get different answers. After that each can go its own way. Try all their good orders.

I got 77 pairs. I counted **every** name that could come to both places, even where the last three buttons wouldn’t have let me keep them all.

~~~text
          Names in common     Pairs
                  1             29
                  2             14
                  3             27
                  4              7
~~~

I haven’t been able to set two places for the boys. I can certainly give them one.

Reed
