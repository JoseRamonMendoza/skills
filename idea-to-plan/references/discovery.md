# Discovery

The goal is to learn what the owner actually wants and why, before anything is specified. When you know the
why, you make the hundred small decisions they never mention the way they would have made them.

## Look before you ask

In an existing project, read first: the files and documents they pointed at, the code the request touches, the
project's own instructions and docs. Keep reading until you can explain how the relevant part works today and
what this request would touch. If the project has a tracker, read its decisions too, including the ones an
agent made. Never ask what the project or the record already answers, and never reopen something the owner has
already decided.

## Open with what you understood

The first message of discovery is short (about 200 words):

1. The request in your own words: what they want, who it is for, and why, as far as they have said.
2. What you found that bears on it: how the relevant part works today and what the change would touch.
3. Anything they may not have considered that changes what to build: a constraint, a conflict, a cheaper path.
4. **Assumptions.** List what you are assuming and ask them to correct it:

   ```
   I'm assuming:
   1. This is for players on mobile only, not the editor tools.
   2. Saved data stays in the existing format.
   3. No new server call is acceptable on the loading path.
   Correct any of these, otherwise I'll proceed with them.
   ```

   Silent assumptions are the most dangerous kind of misunderstanding, because nobody had the chance to reject
   them.
5. One question: the one whose answer would change the most.

## The conversation

- Until you know why they want it, ask open questions with no example answers attached. Their own words carry
  intent that your options cannot.
- Once you know why, and a decision has choices you can name, sketch each concretely with what it trades off
  and which you would pick.
- Build each question on their last answer or on something you found, the way a sharp colleague would: "Voting
  closes before the meeting, and two members joined this month. Does someone who joins mid-round get a vote?"
- When they say "just guess" or "what do you think", propose something concrete.
- Someone who talks about outcomes is handing you the technical choices: make them and state each in a line.
  Someone who raises the how wants the options with your pick.

Ground to cover, as territory and not as a script to read out:

- what kind of thing this is and what makes it worth doing now
- what success looks like to them
- goals, non-goals, and anti-goals (what would make it a failure even if it technically works)
- what exists today and what they have already tried
- what they have seen elsewhere and liked or disliked
- the details they care about

## Play it back

As soon as you understand one part well enough to describe it, describe it back in a short paragraph and ask
what is wrong or missing. Alternate playback and questions until nothing is left. If the thing is something they
will look at (a screen, a flow, a schedule), put a small text sketch next to the description.

## Spikes

A quick throwaway build is sometimes the cheapest way to learn whether something works or what they want. Offer
one when it would settle a question. A spike is labelled throwaway, needs no approval beyond the owner's yes to
trying it, and its findings come back into discovery. Keeping what a spike produced is a new request that goes
through the process.

## Bug route

For a bug or a complaint, do this before writing any requirement, and change no product code while doing it:

1. **Request card.** Fill five lines from what was reported; ask for any line you cannot fill, never invent it.

   ```
   Who asks:      <person, role or system>
   What happens:  <the observed behaviour>
   Expected:      <what should happen instead>
   Where:         <screen, endpoint, file, environment>
   Urgency:       <blocking | this week | whenever>
   ```

2. **Reproduce** it, or state exactly what prevented you.
3. **Locate** the code responsible, down to file and lines.
4. **Explain** the cause in one sentence that predicts the symptom, and try once to disprove it.
5. Add `Cause:` and `Evidence:` lines to the card. The requirement is then written against the cause.

If the cause turns out to be a design flaw and not a slip, say so: the fix is a change to the design
(`change.md`), not a patch.

## What discovery hands to the agreement

A short brief, saved to the tracker as the cycle's brief document. It is the record of the why for later
sessions; the owner has already heard it in the conversation and is not asked to read it again.

- intent and the why
- the goal in one sentence: what is true for whom when this is finished
- non-goals and anti-goals
- constraints found in the project
- the assumptions the owner accepted, and the ones still unconfirmed
- for a bug: the request card with cause and evidence
