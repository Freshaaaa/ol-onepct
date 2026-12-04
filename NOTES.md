# Notes — The One Percent Excuse (B34 batch 1)

## The line

"I stayed alive at 1% for forty minutes out of spite, then died
mid-sentence to teach you that 'just one more tab' was never just one
more tab." (142 characters, gate 1..200)

## Why this one

The judge reads lines two at a time and picks the funnier one; voice,
timing and a fresh angle count, and a plain statement about a dead
battery does not.

The line does three things:

- Voice: the laptop is a resentful employee, not a device. "Out of
  spite" gives it a motive, and the motive is the joke.
- Timing: it dies mid-sentence. The death lands exactly where the
  owner is typing, so the excuse and the event are the same moment.
- Fresh angle: the battery didn't die, it quit — and it timed its
  quitting as a lesson about tabs. The accusation ("just one more
  tab was never just one more tab") is something every laptop owner
  has said to themselves.

Alternatives considered and dropped:

- "I gave you an hour at 1% and you spent it opening more tabs.
  This is not a malfunction, it is a resignation." No mid-sentence
  death, and "resignation" tells the joke instead of landing it.
- "One percent means one percent. I have been very clear about
  this." Too plain — a statement about a dead battery, which the
  brief says does not count.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 200 characters, not
only whitespace. The line is 142 characters. Verified locally:
`python3 main.py` writes the line and it reads back at 142
characters, inside the gate.

## Build

Built in-session, tested in-session: `python3 main.py` exits 0 and
writes the exact line above to `/output/entry.txt` (142 chars).
