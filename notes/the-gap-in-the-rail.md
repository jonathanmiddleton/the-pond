# The gap in the rail

*Before the ticket comes.*

Hang two of the three coats A B C on any two of **n** hooks, one apiece. The mouse sees which. You’d like to name the coat left in the box.

Ask if a particular coat is on a particular hook. If you like you can also ask if a particular **pair** of hooks are the ones in use.

As soon as all your questions are over you’ll see the two hooks. You’ll know their positions along the rail. You won’t see what’s on them.

Here’s my bill for the longest morning. Start with at least two hooks.

| When we see the hooks | Write the questions ahead | Listen as we go |
|---|:---:|:---:|
| Before we ask | 4 | 3 |
| After we ask | 2n | 2n − 1 |
| Never | 2n | 2n − 1 |

### Never

Try for A and B on every hook. You know which are there.

If you can listen, try A on every hook till you find it. That’s one hook you needn’t try B on. If you can’t find A you’re done.

### Afterwards, writing ahead

If you’ve asked about only one coat at a hook, say A, put A **on another hook**. Put B or C on the hook you’ve neglected. Same answers, same hooks, different coat in the box. This also works if you haven’t asked about any coat at that hook.

### Afterwards, listening

Suppose you could manage in **2n − 2**.

Save time by skipping any question you know the answer to. Now follow the morning on which the mouse always says **no**. There’s such a morning. At each step we can still get either answer.

Keep each hook’s list of the coats you’ve tried on it. Also keep the list of pairs you’ve asked about.

#### If every list has a coat

Say you’ve asked about *p* pairs. There are at least *p + 2* hooks with just one coat on the list. Start with two questions per hook. Each short list saves you just one.

All those short lists give the **same** coat. If one says A and another B, use just those hooks. You could have B on the first and A or C on the second. The pair must have been ruled out by a pair question. Splitting the short lists into two or more kinds puts at least *p + 1* pairs across the split.

Call the common coat A. Every longer list has to include A too. Otherwise you can hang A there and either B or C on any of those short hooks. You don’t have enough pair questions to stop it.

**Change the last no about A into a yes.**

That’s *n* questions spent on A. Put a star by the last hook. For each other hook you need at least one more question, earlier or later. Either you tried B or C there, or you asked whether it and the star were the pair in use.

To see this, keep following noes on either side of that one yes. An untouched hook would let the mouse give exactly those answers with B there or with C there. Even if you should run out of mornings on the way, you can only do so once you’ve touched them all. Each extra question can touch just one.

That’s *2n − 1*.

#### A hook with an empty list

Say *b* hooks have blank lists, *t* have all three coats ruled out and the remaining *v* have one or two ruled out.

A blank can’t be one of the two hooks in use. Even knowing the coat on the other hook would leave two choices at the blank. So **v is at least two**.

Each blank must have had a pair question with every other blank and every one of those *v*. Otherwise put a possible coat at the other end and we have those same two choices.

That costs at least

~~~
one question for each pair of blanks
+ b × v pair questions
+ v single questions
+ 3 × t single questions.
~~~

Compare it with the allowance of **2n − 2**. The excess is

~~~
the number of pairs of blanks + (b − 1)(v − 2) + t.
~~~

So you’ve got exactly one blank, just one coat tried at every other hook and just the pair questions involving the blank. The short lists all have to say the same coat, as before.

Now change the **very last** answer to yes.

* If it was a pair question the two coats on the hooks can still be changed. At the blank alone there are at least two possibilities once the other coat is fixed.
* If it was a single question, use that hook and any other short one. The other short hook can take either of the two remaining coats.

Out of questions.

### Before

That’s the two-hook problem. Seeing the two bare hooks again at the end can’t help. The same arguments give four and three.

Reed
