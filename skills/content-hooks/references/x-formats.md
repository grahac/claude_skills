# X post formats

## Check the length

Use X's [weighted character rules](https://docs.x.com/fundamentals/counting-characters). A standard post has a limit of 280 weighted units. Recognized URLs count as 23 units, and emoji and many non-Latin characters have different weights from ASCII letters.

If the JavaScript [`twitter-text` parser](https://github.com/twitter/twitter-text/tree/master/js) is already available locally, call `parseTweet` on the exact draft and use its `weightedLength` and `valid` result. Count each post in a thread on its own, including any numbering, links, and line breaks. If a compatible local counter is unavailable, mark the count as unverified and ask the author to confirm it in the X composer. Keep the draft short enough to leave room for edits.

## Choose a format

Put the main idea early. Use line breaks where they help a reader scan on a small screen. Match the author's tone and keep any qualifiers that materially change the claim.

| Format | What to lead with | How to follow through |
| --- | --- | --- |
| Take | A specific position the author can defend | Give the reason or a concrete example. |
| Field note | Something the author noticed firsthand | Give enough context for readers to judge whether it applies to them. |
| Thread opener | One question the thread answers or one result it explains | Give each post a distinct part of that answer. |
| Short list | What the items help the reader do | Keep each item short and practical. |
| Quote post | The author's contribution to the discussion | Add one fact, implication, or question the source leaves open. |
| Project update | One thing that changed | Explain what prompted it or what the team learned. |
| Question | A decision or tradeoff readers can answer from experience | Include the author's own answer if they supplied one. |

Fictional field note example:

> Our shift handoff got easier when we stopped opening it with the full ticket list. Now it starts with two questions: What changed today? Who needs to act tomorrow?
