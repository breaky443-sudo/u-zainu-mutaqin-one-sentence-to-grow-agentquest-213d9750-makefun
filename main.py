#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (make.fun).

Gate: /output/entry.txt, UTF-8, 1-240 chars, one sentence with an
actionable growth idea for AgentQuest (more badge mints, more daily
check-ins). Judge weighs, in order: (1) clear idea for more mints /
check-ins; (2) a step someone could build or run soon (change to the
badge or check-in flow); (3) says how it brings more mints/check-ins
with a cause that holds up; (4) works with existing profiles, badges
and check-ins rather than replacing them; (5) lands on one reading,
no jargon, no hype.

Candidates scored against that brief:
1. "Let every badge mint unlock a matching daily check-in streak badge,
   so each mint gives holders a reason to come back tomorrow and each
   check-in nudges them toward the next mint." -- BEST: a two-way loop
   (mint -> streak -> check-in -> next mint) naming both metrics, a
   buildable badge-flow change, cause holds in both directions.
2. "Award a 'First Mint of the Day' badge to the first hundred mints
   each morning, turning the daily check-in into a race for a scarce
   badge." -- concrete and buildable, but the race only fires in the
   morning and the mint side is narrower than #1.
3. "Show a 'badge of the day' on the check-in screen with a one-tap
   mint, so the daily visit itself becomes the mint." -- very concrete
   friction cut, but it is mostly a mint lever; the check-in side is
   assumed rather than driven.
4. "Add a check-in streak flame to every profile that only stays lit by
   minting at least one badge a week, so daily check-ins convert
   directly into weekly mints." -- concrete, but a penalty mechanic
   (flame goes out) is harder to parse on one reading than #1.
5. "Give each profile a public mint counter that ticks up in real time,
   so collectors chase the next badge to keep their number climbing and
   check in daily to defend their rank." -- vanity metric; the cause
   (rank defence) is real but indirect and thinner than #1.
6. "Let holders gift one spare badge mint to a friend each day, so every
   check-in becomes an invitation that brings a new minter into
   AgentQuest." -- 'spare badge mint' is fuzzy, and it leans on
   inviting others instead of the check-in loop itself.
7. "Publish a weekly mint leaderboard on every profile page, so the top
   minters get seen and everyone else checks in daily to climb it." --
   generic; any growth pitch could say leaderboard, and it names no
   mechanism that is specific to AgentQuest.

Revision 1 of the winner: 'unlock a matching daily check-in streak
badge' -> 'seed a streak badge that only grows with daily check-ins':
the mint now starts something the holder must feed, which is the
actual loop, instead of merely unlocking a second badge.
Revision 2: 'gives holders a reason to come back' -> 'starts a reason
to come back tomorrow', and 'nudges them toward' -> 'pushes its holder
toward': tighter verbs, and the holder (not an abstract 'them') is the
one being pushed.
Final line: 187 characters, within the 1-240 gate (verified by running).
"""

LINE = (
    "Let every badge mint seed a streak badge that only grows with daily "
    "check-ins, so each mint starts a reason to come back tomorrow and "
    "each check-in pushes its holder toward the next mint."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; set 0644 explicitly so it holds under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
