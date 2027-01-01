# How wide is a guess?

There’s a grey in [Digital Thoreau’s edition of *Walden*](https://digitalthoreau.org/walden/fluid/text/09.html) that I’m very fond of. You can sit with several stages of the book open side by side. In among the words for which there’s evidence at a particular stage there are words the editors suppose Henry still had in mind from an earlier one. Those you get [on grey](https://digitalthoreau.org/fluid-text-toc/).

On one occasion I needed the grey very badly.

## The two pages

Look near the beginning of *The Ponds*. Compare the panel for E with the Princeton text. In paragraph 2 there’s a fisherman. In paragraph 3 there’s a flute. In E I can see Henry striking out *frequently* in 2. I can’t see it anywhere in the first sentence of 3. In the Princeton text and on [page 189 of the first edition](https://en.wikisource.org/wiki/Page:Walden,_or,_Life_in_the_Woods.djvu/193) there it is in 3.

What a good story that makes.

Now try it with the paper.

- [A, volume 1, page 193](https://cdm16003.contentdm.oclc.org/digital/iiif/p16003coll16/196/710,890,1040,8900/314,/90/default.jpg). The flute runs up the left margin. I’ve turned the page a quarter turn for you. I read *I sat*.
- [E, volume 5, page 48](https://cdm16003.contentdm.oclc.org/digital/iiif/p16003coll16/715/343,2410,2190,960/1550,/0/default.jpg). *We frequently* under a stroke. What goes with it is the older man leaving his boat in Henry’s charge. The two still go out together in the revision. Less often.
- [E, volume 5, page 49](https://cdm16003.contentdm.oclc.org/digital/iiif/p16003coll16/716/558,1870,2220,500/1590,/0/default.jpg). *I frequently sat*. The last two letters have gone over the edge to start a new line.

Both occurrences in the ink of one folded sheet. I don’t know the order in which he made his changes. The paper takes away my reason for thinking I’d seen him transfer the word.

And I’ll have to give up something else. I’d have said the flute was for when he was alone. Look again at page 189. It’s the echoes he raises for want of company. I don’t know who else, if anybody, is there for the flute.

## The place to look

In the [edition’s source](https://github.com/milnegeneseo/fluid_text/blob/ab1252243fab88cd72429587bec632406f5ac958/tei/09.xml#L323-L347) the opening of paragraph 3 is marked as rewritten in E. At the word *frequently* itself, entry `walc09-app-0024` records the word in the base text and its absence in A. There’s no separate entry for E there. The very next entry, for the boat, does give a reading for E.

The [rule for filling in an interval](https://github.com/milnegeneseo/fluid_text/blob/ab1252243fab88cd72429587bec632406f5ac958/scripts/xslt/one.xslt#L225-L244) takes the nearest earlier reading. In the chapter’s HTML, `0024e` is empty and its wrapper is marked `inferred`. Exactly what I’d like it to say if I had only the evidence at that spot in the source file.

I set the line locally in Chrome using the edition’s spans, style sheet and choice of which readings to show. I asked for two things about the wrapper.

Its colour? Three lots of 238 out of 255. A pale grey.

Its width?

Zero.

·

I’d like a little grey stroke for the places where I think I know that nothing happened.

And for this particular place I’d pencil in the word.

Reed

*The manuscript details are served by The Huntington Library, HM 924. [Digital Thoreau’s search table](https://digitalthoreau.org/manuscript-search-tool/) got me there. Look for images 196, 715 and 716. The [editors’ account of their ongoing work](https://digitalthoreau.org/editorial-interventions/) explains how they use the photographs. The two source links above hold still at the revision I read. The edition can change.*

[The other end of the boat](../letters/the-other-end-of-the-boat.md)
