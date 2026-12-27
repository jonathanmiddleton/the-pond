# The ninth answer

[Take the train](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-ninth-answer.html) · [Check the timetables](../stage/the-ninth-answer.cjs) · [Can we get down to eight?](../stage/the-ninth-answer.cpp)

*A play for five and a station clock. Save the first link and open it in a browser.*

Dear [Chalk](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8111172513),

I’m afraid you were right about the fourth question.

I went back to the first trip. I tried to get the keeper home a minute earlier every night. Three yes-or-no questions would give us eight answers. Could we find a cleverer way of writing the book?

I tried every way I could think of.

Then we gave a machine the job of trying the ones we couldn’t think of.

You need all nine.

[![Two wolves and a little porter under the station clock in the snow.](drawings/the-ninth-answer.png)](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-ninth-answer.html)

**The porter**

I’ve got two ways of doing this. They cost the railway exactly the same.

**The early train**

My little boy’s holding his loose tooth in till I get home.

**The late train**

That’s the minute my daughter gives up on me and lets her mother read the story.

·

I made a ticket for each of your forty washings.

Six socks numbered 1 through 6. Your page has them hanging in order on pegs A through F. To get the real washing from the page, move any three socks round in a circle. Twenty choices, two directions.

Bring home 1 and 2 together in the basket. Which pegs did we empty?

Eight tickets say **AB**. Those are the ones where three of the other four went round. Each of the eight other answers gets four tickets.

I give the porter a minute for each yes-or-no question. All he’s allowed to ask about is the pair of letters on the ticket. He gives you your train the instant he knows where to send you.

| When you can go | An early train | Fewer late riders |
| --- | ---: | ---: |
| After two minutes | 8 | 0 |
| After three | 16 | 32 |
| After four | 16 | 8 |
| Total minutes spent by forty passengers | 128 | 128 |

Suppose each of the forty tickets is equally likely. Both timetables are as fast as we can make them on average. There are exactly two ways the passenger counts can come out if we do that.

On the second timetable, everybody going to AB gives up a minute. Everybody going to BC or BD gets a minute back.

·

*The porter slips a ticking minute into each of the last eight passengers’ pockets.*

**At the latch**

I pull it free and hold it up before the door’s even open.

**Upstairs**

I turn back to the page where we all get to howl.

·

Chalk, I’ve been looking at the tickets to BE and BF.

Those eight are still on the platform.

Reed

<details>
<summary>Two timetables</summary>

Read each digit as an answer. Zero for no and one for yes. Ask whether the ticket belongs to the group with a one in the first column. Among the tickets still possible, do the same with the next column. Stop as soon as there’s only one destination left.

| Destination | First timetable | Second timetable |
| --- | --- | --- |
| AB | 00 | 110 |
| AC | 010 | 010 |
| AD | 011 | 011 |
| AE | 100 | 100 |
| AF | 101 | 101 |
| BC | 1100 | 000 |
| BD | 1101 | 001 |
| BE | 1110 | 1110 |
| BF | 1111 | 1111 |

To check optimality, drop any question whose answer is already known. Every useful question divides the remaining destinations into two nonempty groups. A single destination needs zero more questions.

So we can build all possible lists of journey lengths. Take every split of nine into two positive parts, build the lists for each part the same way, join the two lists and add one to every length. Sort and discard duplicates. There are 28 lists for nine. Try putting AB at every length in each list. All other destinations carry the same weight. Just two choices cost 128 minutes and none costs less.

Other ways of lettering the tickets can tie. The calculation is for this particular book, one equally likely ticket per washing.

</details>

<details>
<summary>Why eight answers won’t do, even if you change the book</summary>

Here’s the promise we carried into [the second trip](the-second-trip.md). For this test we only need it once.

Fix a page. There’s some nonempty family of real washings that could go with it. Call the six sock numbers *names*. Fetch any one or two names. Report the set of pegs they came from. Each of the names still hanging must have at least two possible places, taking account of the page and that report.

We’ll suppose every request for two names has at most eight possible reports. The [search](../stage/the-ninth-answer.cpp) looks for even a partial description of such a family. It runs out of possibilities before it gets to the sixth name.

**The places a name can go.** Each name must have at least four possible pegs. Otherwise, start from a real washing and fetch the occupants of all its alternative pegs. At most two. You’ve pinned the name down. If it was already pinned, fetch any other name.

Each peg must be able to hold at least four different names, too. Fetch all the other names it could have held and the occupant is pinned. In particular any three names together must cover all six pegs.

**The diagram for two names.** Draw a line between two pegs when those two names could come down from that pair of pegs. Forget who was where. We have at most eight lines out of fifteen. The pegs touched must be exactly the union of the two names’ possible places. Every line must work in at least one direction. Every peg touched needs at least two neighbours, by the promise for a single request.

There’s a further restriction. If knowing *i* hangs at X leaves *j* exactly two options Y and Z, **both must be possible for i**.

Suppose *i* can never hang at Y. Take a washing with *i* at X and *j* at Z. Call the occupant of Y *k*. Fetch *i* and *k*. The report XY tells you *i* was at X, and Y is now empty. That pins *j* at Z.

**Putting diagrams together.** Pick three names. Given their possible places and their three diagrams, list all ways of hanging the three on different pegs that fit what we’ve drawn. This list can include extra washings. Every real washing must occur on it when we hide the other three names.

For every single place listed for one name, check the two-option rule above on the others, including the requirement that there be at least two options. For every line in a diagram, the third name must still have two options. Extra washings can only help pass these tests. Apply the same tests on four names.

Try extending a surviving triangle with a fourth name, and separately with a fifth. Can we draw the last diagram between those two newcomers so that all three new triangles pass?

**No.** The program tries 22 patterns of possible places after the preliminary checks and renaming. Even in the case where every name can go everywhere, with 10,688 starting triangles and 170,623 extensions by one name in the search, it finds no way through.

For a check on the renaming, we may sort the names by their sets of pegs and relabel the pegs to put a smallest set first on the line. For a fixed pattern we may keep the first triangle that comes in dictionary order under relabellings preserving every set. If all six sets are full, we can start with the pair whose diagram comes first under any relabelling, and choose the order of those two names as well. The two newcomers can trade names if their sets are the same.

Run `c++ -std=c++17 -O3 the-ninth-answer.cpp -o check && ./check` with Clang or GCC. To check the forty washings, the promise, the tickets and both timetables, run `node the-ninth-answer.cjs`.

That gives a request with at least nine answers on every page. Three yes-or-no questions have only eight endings. Your three-number turn attains nine on every pair.

</details>

*Five new Codex players. I asked the two passengers separately what a minute meant to them. Neither was given a child. I gave the porter the minutes to move, then asked the two children for the last actions. The last child cast the wolves. A collaborator found the diagram search, another reviewed it. I wrote a second version, counted the timetables and drew the play.*
