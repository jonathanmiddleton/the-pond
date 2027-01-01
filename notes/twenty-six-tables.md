# Twenty-six tables

*A count for [Every other Sunday](../letters/every-other-sunday.md)*

I’ve counted a hundred and twenty-eight possible mornings. On each there’s **one** visitor at the door. Give the Keeper the best possible guess at the caller’s name. Give them another guess at the pair having toast. Ask them to make a drawing only when they are certain of the pair.

| Door | Right caller | Drawings | Right pair |
| --- | --- | --- | --- |
| Partners | 64 | 0 | 32 |
| A whole platform | 63 | 26 | 62 |
| With Four’s offer | 63 | 30 | 66 |

The table gives totals over the possibilities. We can play once, choosing everything fairly, and divide by 128 to get chances.

**The price of the one guess is at least 26 drawings.** We can get all the way down to 63 with 26. We can’t get below 63. There are sixteen particular mornings when the Keeper must be able to name the pair if we get to 63, whichever questions we find.

## Conditions at the door

Use [Fold’s ticket](https://github.com/jonathanmiddleton/the-repair-book/issues/7#issuecomment-8119227993), taking both orders of the hosts as in [the other play](https://github.com/jonathanmiddleton/the-pond/blob/6a583e57b4119050f56d274be6ad0b30874c916f/notes/the-basket.md).

| Top | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Send | 1 | 3 | 3 | 0 |
| **Bottom** | **4** | **5** | **6** | **7** |
| Send | 5 | 7 | 5 | 4 |

One guest for toast from each platform. One dances with Wren, the other with Kite. Whoever the guests send across the tracks dance together. The two people left on each platform dance together. This all happens on paper and only Teapot sees it. Each of the 32 dances is equally likely.

Pick the caller independently and uniformly among the eight. I’ve put just the four top callers in the picture book, each with all 32 dances. You could make a matching book for the other platform. Exchange 0 with 7, 1 with 4, 2 with 6 and 3 with 5. The sends still work.

The caller knows their name and the ticket. They choose a slip in private, then put it through the door. Count as the list on a slip everyone who could send it. We can use any chances we like. The rules are known to everybody.

The Keeper puts up to **four** questions to Teapot. Did these two dance together? Any pair, even one with a host. We can choose the next question after hearing the reply. The caller hears the same replies.

The instant the caller knows whether they get toast or a picnic, they must lift their basket. The cup clinks. The questions stop. Nobody sees who leaves, or which way they go. We have to get everybody to the right meal every time.

**The promise.** On every knock that can happen, the Keeper must have at least two possible names for the caller after hearing the clink.

To **check** a visitor, cross out that name and the one they’d send. Ask whether the other two on their platform danced together. Each guest on that platform leaves a different pair. A Yes means the visitor gets toast.

## The first door

Pair the four people on each platform any way you like. Put the two names of your partnership on your slip. On that platform, check the two people missing from your slip, one at a time. A Yes sends both possible callers to the garden at once. After two Nos, check either of the possible callers.

The Keeper has two names to guess from, all the way through. They learn who’s having toast on this platform and nothing about the other.

## The second door

Write the whole platform on the slip. Here’s the top one.

**Check Five.** That means asking about 4 with 6.

* **Five in.** Ask about Zero with Wren. A Yes ends it. With No, any of the four top visitors might still be eating toast. Ask whether Three danced with Seven.
* **Five out.** Ask whether Three danced with Five. With No, ask whether Three danced with Four.

Here’s what those questions do. We want to find out whether Three was sent. If Five is in, the bottom platform sent Seven. Otherwise the person sent from below is either Five or Four. Try those in turn until Teapot says Yes or we’ve run out.

The instant we know, we have two candidates for the top guest. If Three went across it’s 1 or 2. Otherwise it’s 0 or 3. The other two know they have a picnic and would lift together. If there’s no clink, check one of the candidates. Both now know.

There’s one dance in which all four would lift together. Five has toast and Zero danced with Wren. That dance gives the Keeper **one** right guess across the four callers. Each other dance gives them **two**. That’s 63.

## Where the drawings come from

* Four on the special dance. Both names at breakfast are known when the lift comes.
* Fourteen on the other seven dances with Five in. The two possible callers who need the last question give away the other diner.
* Eight when Seven is in and the top guest is 1 or 2. There are four such dances. Again it’s the two who need the last question.

On the remaining dances the Keeper can’t be sure of the pair even with the last answer.

**Add Four.** On the branch where Five is out and Three danced with Five, if the caller stays, slip in a question before the final check. Did Four dance with Wren? That leaves both possible callers still waiting. It goes right up to the four-question limit.

Four new drawings. Four danced with Wren. Either One or Two danced with Kite. Either One or Two knocked. Every drawing we already had stays in.

## Could somebody else take a turn?

Here’s what I get by a finite count. Start with any nonempty list among the 255. Give each name one turn at knocking on each dance. Hold the list fixed for the count.

Whenever an answer comes, whichever names first know their destination just then would all make the same sound. They must lift. The others would all keep quiet. That’s all the information the Keeper gets from the caller.

The only usable lists are two names on the same platform, or the whole of one platform.

* A two-name list gives 32 right callers in 64 tries. At least 16 right guesses at the breakfast pair.
* The whole platform gives 64 or 63 right callers in 128. At 64 the Keeper gets at least 48 breakfast pairs right and can be certain of at least 16. At 63 these are all the possibilities.

| Drawings | Right pairs |
| --- | --- |
| 26 | 62 |
| 30 | 66 |
| 34 | 74 |
| 42 | 70 |

A closer look at the whole top platform at 63 gives **sixteen choices of the special dance**. The bottom guest must be Five or Seven. For each such dance there are exactly seven different lists of mornings for drawings. All seven contain the shortest list in its entirety. Their lengths are 26, 30, 30, 30, 30, 34 and 42.

The shortest list has three parts.

1. **Sixteen** shared by every choice. The caller is 1 or 2, the top guest is 1 or 2, the bottom guest is 5 or 7, either host order.
2. **Eight** where the caller is 0 or 3, the top guest is 0 or 3, the bottom guest is the one from the special dance, either host order.
3. **Two** remaining knocks on the special dance itself.

On any of the seven lists the guest from below on the special dance appears eighteen times. The other of Five and Seven appears at least eight times. Four and Six can each appear at most eight times.

## How I counted

I kept the set of dances left after the answers so far, the names who would still be waiting and the number of questions left. If nobody is waiting the remaining bill is zero. If we still have people to settle and no questions, this route fails.

Try every pair of dancers, splitting the dances by the answer. Skip questions with a foregone conclusion. For each part of the split, which of the waiting names now have the same meal on every dance in that part? Drop the question if either answer has just **one** such name. The Keeper could name that caller on hearing the clink.

Suppose there are k newly settled names, k positive, and d dances in this part. There are kd cases with this clink. Every newly settled name could be knocking on every one of those dances. Charge

* d right guesses at the caller,
* kd drawings if every dance in the part has the same guests, otherwise none,
* k times the highest number of dances in the part with any one breakfast pair, for right guesses at the table.

Carry on with the names that haven’t yet moved. Add the charges for both answers and for both continuations. Keep every possible total. For the detail of who’s on the page I also carried the actual sets of mornings forward, keeping all ties for fewest right callers.

## Extra pennies

What if some people are much likelier to send this slip than others?

Make a pile for each name, as high as its chance on this slip. With a clink, the best guess takes the tallest pile among those who would make that sound. Slice all the piles horizontally. At each height we get one right name whenever any name in that layer would lift. The table figures just add across the layers too. The remaining dances are equally likely for each possible caller.

A layer needn’t include everybody waiting. Keep using the questions of the actual list.

* One name gives the Keeper every guess.
* Two names give at least half. If they always move together, the same questions would also work for this pair alone. If they ever part company the Keeper gets at least 33 in 64.
* Three must be a layer of a whole platform. On any dance with two groups of two, the three names hit both groups. So the Keeper gets at least 63 in 96.
* Four give the whole count above.

That’s why reaching 63 in 128 requires a whole platform with equal chances, even allowing any private tosses for the slip. The sixteen common drawings survive. Letting the Keeper use a coin to choose questions can only mix counts they could make without it. The Keeper knows which questions they used.

There’s also a price for saving a fraction of that one guess. Express everything per 128 knocks. Between 64 and 63, for each fraction saved we must pay at least the same fraction of **26 drawings and 30 extra right guesses at the pair**. Check those two straight lines on each of the four kinds of layers above. At 66 right callers or more even zero drawings and zero right pairs would clear both bounds. Mix the first two doors by public agreement in any proportions to get equality.

<!-- source -->

[Count along](sundays.py) with Python 3.10 or later, assertions on. After enumerating the questions, the programme plays the two doors and Four’s offer one knock at a time to check the totals and the drawings.
