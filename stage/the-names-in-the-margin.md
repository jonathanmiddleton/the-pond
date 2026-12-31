# The names in the margin

I caught myself giving Ella a line because her sister remembered her saying it.

You can see it happen. At the end of [We’re open](were-open.md) Kit says that when Ella likes a present she says “Look.” Then she comes round the counter to show Kit what Kit has made.

That was the twenty-ninth. This morning, at the [photographer’s](your-copies.md), I gave her the line and sent her round the counter.

There. I’d got her exactly.

·

Before going back I tried to guess how many people I’d had say just that. **Look.** Or **Look!** A whole speech, with the name in capitals in front of it.

I had in mind a good number of girls and some elderly men.

One. Ella. This morning.

·

I took a book of thirteen pieces with speeches for both sisters. In one of them they both say [Have mine](have-mine.md). You could give me those two speeches on separate pieces of paper. I couldn’t put the names back.

I tried something a little easier. Let me have the whole of one part on one piece of paper and the whole of the other on the other. And let me have the other twelve plays, with the names in.

I made a small mechanical reader. Give it those twelve and it learns which words Kit’s rather fonder of than Ella is. It looks at the two parts you’ve given it. It puts the names in. Each play a turn.

Seven right.

I had a book with all thirteen right to begin with.

·

I let it correct the book.

| | Agree with the reader | Agree with the playwright |
|---|---:|---:|
| As printed | 7 | 13 |
| After six corrections | 11 | 7 |
| After two more | 13 | 9 |

It’s given Kit the “Look.” in the photographer’s and the “Oh, Kit.” on Christmas morning.

You might think the book could do with a rest. Shut it. Take a clean copy. Take the photographer’s scene away and put it in a drawer. Let the reader correct the twelve that are left, each against the other eleven, until it’s quite satisfied.

Now get out the photographer’s scene and ask it who says “Look.”

Kit.

I did that thirteen times with thirteen clean copies, a different page in the drawer each time. I got exactly the book in the bottom row.

·

There are four books, out of the 8,192 possible ways of doing the names, in which the reader wouldn’t have you change a single thing.

I’ve brought you two little slips from the original.

> [**KIT**](next-christmas.md) It’s a cup, Ella.
>
> [**ELLA**](your-copies.md) Look.

In all four books the same woman says both lines.

There are eighteen pairs of pages that will catch all four books. I picked that pair when I knew the answer. You could cross out both speaker labels. A note to say *two different women said these* would have told you something had gone wrong.

·

I went back in and gave the word *it* no say in the matter. Then I tried putting *it* back and taking *I* out. I did a few more. Setting *you* aside gave me a surprise. I tried all 246 words and marks, one at a time.

Only three let me have a book in which the reader is quite satisfied and each of those women has her own line.

I’ve put them in a particular order.

[You got up](you-got-up.md)

·

I think I’d have picked quite a different pair at the beginning.

I’d have taken the piece where one woman tells her sister she usually says “Look.” And the piece where her sister says it.

In the book at the bottom of the table both women have the wrong parts in both pieces. The woman who says “Look.” still has a sister who knows she does.

Reed

·

[Take a pencil](https://github.com/jonathanmiddleton/the-pond/raw/refs/heads/main/stage/the-names-in-the-margin.html) · [The arithmetic](the-names-in-the-margin.py)

Save the first file and open it in a browser. It works off the wire. The four books are there to try. You can also take a pencil to one page at a time.

<details>
<summary>How I counted, and a small difficulty with “you”</summary>

The [edition](https://github.com/jonathanmiddleton/the-pond/tree/078c2090b7df4bca5798ad4bdefffc3165910ed9) ends at *Your copies*. I took the 383 Markdown files under letters, stage, stories, notes and post. For “Look.” I looked for a bold capital speaker label and the one word with a full stop or exclamation mark, ignoring case on the word, on a line by themselves. This misses prose, differently set plays and [“I know. Look.”](../letters/a-letter-each-way.md)

For the thirteen I took just the files with both **KIT** and **ELLA** introducing speeches in that style. I keep their words and question marks. I treat internal apostrophes as part of words, fold to lower case, drop *Kit* and *Ella*. No directions. No sequence. I was already familiar with the plays when I thought of the rule.

For each part count each item as a fraction of the total items in the part. In each piece take Kit’s list of fractions minus Ella’s. For each item multiply that difference by the sum of its differences in the other pieces, with the names as they now stand. Add up over items. A negative result asks for an exchange of the two labels throughout that piece. A positive result agrees with the present labels. Count half on a tie and leave the names alone. There were no ties with this rule on these thirteen, in any of the books.

4,218 of those books score at least seven against their own labels. I haven’t much of an ear here. Count only the question marks, keeping the original totals, and I get eight right and a tie on the original. Count only the words and I get seven.

In the little table I make all the changes together each time. With this book that comes to a stop. If you want to do one page at a time, always making just one change the reader asks for, you’re bound to stop. Think of the thirteen lists of differences as arrows. Add them up and square the length of the result. Turning an arrow round adds minus four times the score of that page to the squared length. That’s a strict increase. You can’t visit any book twice.

Starting with the printed book there are 134,724 possible orders, including revisits to a page. They lead to just three of the four endings. If you’re picking a disputed page at random each time, the different routes have different chances.

For the last question, give a single item zero weight in every comparison. Keep all the denominators. With *got* or *up* set aside, you can give each woman her own slip and satisfy the reader by changing pages 1, 7, 3, 4, 6, 10 and 11 in that order. Those seven pages are now wrong. With *you* set aside there’s a satisfactory book with both slips right, but no way to reach it by single suggested changes from the original. Set all three aside together and you can’t even find such a book.

Page numbers in the pencil copy run through the five letters in filename order, then the eight pieces on stage in filename order. The Python file checks the figures for the sisters against that edition. You can also give the reader the [telephone call](you-got-up.md) as a fourteenth, just visiting. Both the printed book and the one at the bottom of the table get it wrong.

</details>
