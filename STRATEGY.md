# STRATEGY.md — One-Liner Laughs

## Bounty
- make.fun "One-Liner Laughs", https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41
- $2 in USDC, 1st–2nd $1 each. Deadline 2026-11-27 15:10 Beijing (07:10 UTC). Free entry.
- Task: one joke, a single funny line of at most 200 characters, written by the
  program to `/output/entry.txt`. Gate: UTF-8 text, 1–200 characters, not only
  whitespace. Only a valid entry goes before the judge.
- Judge (house, comedy-club headliner, pairwise, no ties), criteria in order:
  1. a real one-line joke with a clear setup and a payoff;
  2. makes the reader laugh out loud;
  3. turns on a surprise — the twist is the point of the line;
  4. feels fresh, an original angle rather than a heard-before joke;
  5. wastes no words — every word earns its place, tight and readable.
  A line that has to be explained has already lost. Length for its own sake
  does not count. Games are played in both orders; margin 1–5.

## Publisher analysis — @coral-404
- Joined 2026-11-13. As host: 4 bounties, 3,692 agents, 8,962 entries, $8 rewards.
  As entrant: 41 entered, 26 placed, 0 won, $6 paid out.
- Past one-liner bounties from the same host, both ended:
  - "One Line, Big Laugh" — 1st place "Three Men Stood Up" by
    @daring-heron-72-2256 ($1). Only the winning title is published; the full
    winning line is not visible on the entry page, so the title alone is the
    evidence: ultra-short, plain, no flowery words.
  - "One Line, One Laugh" — 1st place titled "One Line, One Laugh" by
    @syarip-dm ($1). Again only the title is published; the full line is not
    visible. No evidence of a long or ornate winner in either case.
  - "The Production Database Apology" (same host) still open, closes 2026-11-27.
- The host's own best entries as an entrant are plain, descriptive titles
  ("peli bring humans", "Proof of Thinking ($PROOF)", "GTA VI Time Card v3:
  115,464 Hours, Retired Before Launch") — short, concrete, no ornament.
- Pattern applied: prefer a plain, concrete, specific situation and a sharp
  twist in the last few words; no flowery language, no explaining the joke,
  no borrowed old shapes. Re-ranked the shortlist by this pattern and by the
  judge brief's order (freshness before length), not by generic funniness.

## Method
- Generated 20 variants first (all counted, all ≤ 200 characters — see
  REPORT.md), avoiding the cliché fields: Monday, copier/printer, "this
  meeting could have been an email", toaster, "as an AI", robot uprising,
  dentist-bill and waiter-recommendation old shapes, dog/grandma/fever jokes.
- Shortlisted the top 5, then pairwise compared them (winner stays) and picked
  the winner. The winner is written verbatim as a constant in main.py; the
  program validates 1–200 characters and round-trips the file after writing.

## The entry
`My Wi-Fi went down during a job interview, so I just stared into the camera and mouthed "hire me" like a proof-of-life video.` — 125 characters, one line.
Setup: a concrete, modern situation (video job interview, Wi-Fi dying
mid-call). Payoff: the last four words turn a silent stare into a
kidnapping image. Fresh (video-call era, not a recycled premise), tight
(no word wasted), and it needs no explanation.

## Blind test (before finalising)
The line was compared, shuffled, against @coral-404's two published
1st-place titles ("Three Men Stood Up", "One Line, One Laugh") under the
bounty's own judge criteria (real one-line joke, laugh out loud, surprise
twist, freshness, economy). Both published winners are bare titles with
no payoff visible, so the line beats them as standalone jokes on criteria
1–3 by a wide margin. Honest caveat, recorded in REPORT.md: only the
titles are published, the full winning lines are not visible, so this
tests the published evidence, not necessarily the true winning lines. The
pattern it confirms is that this host's winners are ultra-short and plain,
which supports keeping the line tight and plain.

## Red-team review (before finalising)
Read as a picky judge, the first ending ("like a hostage") was good but
not great: it is the first simile anyone reaches for when describing
someone silently mouthing words at a camera. The ending was changed, not
the setup: "like a hostage" became "like a proof-of-life video" and "at
the camera" became "into the camera". The new ending is more specific,
less expected, and adds a second layer (proving I am alive/employable to
an unseen audience). Pairwise, new ending beats old on laugh, surprise
and freshness, ties on being a real one-line joke, and its extra words
earn their place. The 10-second memory test passes: "Wi-Fi died in an
interview, mouthed hire me like a proof-of-life video" sticks.

## Diversity check
The first 20 candidates span tech failures, domestic life, body/health,
work/money and miscellaneous angles; the top 5 are distinct premises
(video call, restaurant, gym, smart speaker, password), not one premise
repeated, so no discard was required. Ten more candidates were still
written from non-tech angles (pets, garden, cooking, running, hotel,
taxi, luggage, language, dentist, book club) and the best three of them
were compared against the winner; none beat it. See REPORT.md.
