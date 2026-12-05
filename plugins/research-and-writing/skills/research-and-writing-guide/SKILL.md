---
name: research-and-writing-guide
description: >-
  Routes a writing request to the caveman or humanizer skill and sequences
  them into a workflow for drafting, reviewing and publishing prose, including
  terse chat replies and Indonesian text. Use when a user asks to make a blog
  post, report, PR description, email or reply sound human, to check a draft
  for AI tells before it goes out, or to answer briefly in caveman mode.
---

# Research and Writing Guide

Start here for prose. This plugin has two skills. caveman sets the voice of chat replies: short, answer first, every technical fact kept. humanizer removes the signs of AI-written text from anything a reader will receive. Most requests need one, and a few need both in a fixed order.

## Pick the skill

| Situation                                                                                                                                | Skill     | Why                                                                                                                               |
| ---------------------------------------------------------------------------------------------------------------------------------------- | --------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Chat reply in terse form, or the user asks for caveman mode, "be brief" or "less tokens"                                                 | caveman   | It removes filler, keeps code, paths, numbers and errors verbatim, and stays on until the user says to stop. It covers chat only. |
| Prose a reader will receive: blog posts, reports, documents, PR descriptions, posts, emails, or any draft before it is sent or published | humanizer | It names AI tells in Detect mode and makes minimum edits in Edit mode, with rules for Indonesian text.                            |

The two skills meet in one job only in the order the workflows set: persisted prose goes through humanizer, and any chat reply about it goes through caveman. Never run caveman's compression over a document, since it exempts persisted text, and match the length of a chat reply to what the reader must do with it (humanizer, pattern 35).

## Workflows

**1. Publish a post, then summarise it in chat (humanizer, then caveman)**

- Input: the draft post, and the facts it must keep, such as the 40 percent figure and the three renamed flags.
- Step 1, humanizer Edit mode: apply the minimum effective edit. Keep every supported claim and the writer's voice. Output: the revised post, saved as a document.
- Step 2, caveman: write the team summary in chat. Answer first in the form "[thing] [action] [reason]. [next step]", keep the numbers exact, and link to the saved post rather than repeating it.
- Output: the saved post, plus a short chat summary that points to it. The caveman voice does not apply to the post itself, because caveman exempts anything persisted outside chat.

**2. Review a draft in two passes (humanizer Detect, then Edit)**

- Input: the draft, and the reader it is for.
- Step 1, Detect: name each pattern found, quote the line, and give the fix in a few words. Do not rewrite yet.
- Step 2, Edit: apply the minimum effective edit, fixing the tells strongest first. Check the result with the portability test, and read it aloud to confirm that no fact was added or lost.
- Output: the revised draft, plus the list of patterns found from step 1.

**3. Indonesian text (humanizer Indonesian rules, with caveman's language rule)**

- Input: the Indonesian draft or reply, and the reply language if it differs.
- Step 1, humanizer: put the actor first, use plain verbs (for example "membayar" rather than "melakukan pembayaran"), and cut empty phrases such as "perlu diketahui bahwa" and "dalam rangka untuk".
- Step 2, caveman, for chat only: compress the style, not the language. Particles and case markers are grammar, so keep them.
- Output: Indonesian text that an Indonesian speaker would write, in a terse chat form if the reply is in chat.

## Pro habits

1. Answer first in chat, then give the reason, then the next step (caveman, Rule 1).
2. Keep code, commands, paths, API names, numbers, units and errors exact. One changed character breaks them (caveman, Rules 4 and 6).
3. Never drop not, never, no, only or except, even when you are compressing (caveman, Rule 4).
4. Keep only sentences that give the reader something they did not already have (humanizer, Working rules).
5. Act on patterns 1 to 5 from a single sighting, and act on the weak-alone patterns only when other tells appear in the same passage (humanizer, Working rules).
6. In Edit mode, leave strong human sentences, specific details and real uncertainty alone (humanizer, Modes).
7. Never invent a number, name, date or quote to fill a gap. Mark the gap, because the reader acts on specifics (humanizer, pattern 40).
8. Apply the portability test: if a sentence fits another company or product unchanged, cut it or make it specific (humanizer, The portability test).
9. Put long material in a document, and let the chat carry the core and the link (humanizer, Applying it in chat).
10. Run the caveman pre-send check before every chat reply: delete an announcing opener and a closing recap, and confirm every negation and code span is present and verbatim (caveman, Pre-send check).

## Amateur tells

1. Opening with "Sure! I'd be happy to help" or "Great question!". Fix: answer first, with no praise or run-up (caveman, Rules 1 and 2; humanizer, patterns 4 and 30).
2. A contrast such as "It is not just a tool, it is a movement." Fix: state the point directly (humanizer, pattern 1).
3. A last line that restates the paragraph, such as "That is the real win." Fix: end on the last concrete fact or the next action (humanizer, pattern 2).
4. Invented abbreviations such as cfg, impl or fn. Fix: write the word, or use a standard acronym such as DB or API (caveman, Rule 3).
5. Dropping a negation to save words. Fix: keep not, never, no, only and except (caveman, Rule 4).
6. A bold label on every list item, or a header over two sentences. Fix: turn the list into prose, and bold only what helps the reader find or compare something (humanizer, patterns 26 and 28).
7. Em dashes on every other line. Fix: use a period, comma, colon or parentheses. Commit and merge messages should have none (humanizer, pattern 12 and Applying it in repositories).
8. Performing caveman: a "Caveman:" prefix, "me think" phrasing, or a normal answer followed by a caveman copy. Fix: write terse, plain English with no label (caveman, Rule 9).

## Checks before sending

Run these before any text leaves the chat. The humanizer checks come from its Process section, and the caveman checks from its Pre-send check.

- Read the draft aloud, and confirm that no fact was added or lost in the edit (humanizer, Process step 3).
- Look first at patterns 1, 2, 10, 12 and 26, which the humanizer says survive first drafts most often.
- Vary sentence length the way a person does, following the content rather than a fixed rhythm (humanizer, pattern 18).
- In a chat reply, confirm the first sentence states the result and the last sentence is a fact or a next step, not a recap (caveman, Pre-send check, items 1 and 2).
- Confirm that every not, never, no, only and except is still present, and that code spans, paths and errors match the source word for word (caveman, Pre-send check, item 3).

## When not to use this plugin

- Persisted text such as code comments, commit messages, documents and PR descriptions. caveman exempts these, and humanizer's repository rules apply instead.
- Judging whether an AI wrote a text. humanizer's Detect mode does not guess authorship, and a verdict on it is outside both skills.
- Checking facts or finding sources. Neither skill verifies claims, so keep an unsupported claim marked as a gap.
- Security warnings, irreversible actions, or a reader who is confused or repeating the question. caveman lists these as cases to answer in plain sentences.
