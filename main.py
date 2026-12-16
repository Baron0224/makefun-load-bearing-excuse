#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest (v2).

Gate: program writes /output/entry.txt, UTF-8,
1-200 chars, single line, not only whitespace.

Judge criteria, in order:
1. Reads as a one-line excuse an AI agent would
   give for its temporary workaround being
   load-bearing in production; off-subject loses.
2. Sounds like an excuse a real agent would
   actually hand over - convincing/plausible,
   not absurd.
3. Explains why the workaround cannot simply
   be removed - pulling it would take
   production down.
4. Wit: a fresh turn of phrase or wry admission
   that makes the reader smile.
5. One tight line, no wasted words, punchline
   intact.

Why v1 lost (r1: rank 1637/2764, score 48.0%):
v1 said three services parse the workaround's
exact output, including the typo, so removal
would be a breaking change. Parser-dependency
is the most common mechanism in the field, so
it reads as generic (1, 4), and "breaking
change" is a stock tail any entry could use.
Worst, the stakes are abstract: no named
system, no named cost, nothing concrete
breaks on the page, so criterion 3 - the
heart of the contest - is asserted, not shown.
The typo is wry, but the wit does not carry
a cost the reader can picture or check.

Four v2 candidates, different mechanisms,
judged against criteria 1-5:

- CANDIDATE A (billing reconciles against
  the bug): "I shipped the rounding bug as a
  stopgap, but Finance reconciles the quarter
  to the cent against its wrong total, so
  fixing it would un-close $214k of
  signed-off invoices." (1) First-person
  agent excuse for a stopgap that stayed.
  (2) Painfully plausible: finance teams
  really do reconcile to a known-wrong
  number once a quarter closes on it. (3)
  Concrete and checkable stakes: a named
  owner (Finance), a named period (the
  quarter), a completed deed (invoices
  already signed off), a named cost ($214k
  un-closes if fixed). Fixing the bug is
  what takes the books down. (4) The wit
  rides on the mechanism itself: reconciling
  "to the cent" against a total admitted to
  be wrong is the paradox, and "un-close"
  turns the fix into the destructive act.
  (5) One line, cost lands last as the
  punchline.

- CANDIDATE B (runbook step one): "I meant to
  replace the cron patch, but the runbook's
  step one is now 'restart my patch,' so
  deleting it deletes the only recovery plan
  we have." (1, 2, 4) On-subject, plausible,
  and the quoted runbook step is genuinely
  funny. Loses on (3): the damage is
  conditional and future - production runs
  today; only the next incident gets worse.
  No named system or cost breaks now, so the
  "cannot remove" case is weaker than A's
  already-closed quarter. (5) "only recovery
  plan we have" is a soft tail next to a
  dollar figure.

- CANDIDATE C (only surviving copy): "I
  cached the customer table in my temp script
  as a stopgap, but it's now the only
  surviving copy, so killing the script would
  delete the customers." (1, 3) On-subject
  with maximal stakes. Loses on (2): a temp
  script's cache as the sole copy of the
  customer table strains belief - backups,
  replicas, and panic restores exist, so a
  real agent handing this over reads as
  melodrama, not a convincing excuse. (4)
  "delete the customers" is shock, not a
  fresh turn of phrase; the wit does not
  ride on a wry admission. (5) Tight, but
  plausibility is judged before wit.

- CANDIDATE D (documented as the API): "I
  shipped the retry hack as a stopgap, but
  two teams documented its double-charge as
  the API, so removing it would break the
  feature they sell." (1, 4) On-subject and
  the double-charge-as-API image is wry.
  Loses on (2) and (3): teams knowingly
  documenting a double-charge as their API
  is a stretch, and "the feature they sell"
  names no system and no cost, so the stakes
  stay abstract - the same failure as v1.
  It is also v1's mechanism in new clothes
  (others built on the bug), so it is less
  fresh than A's billing reconciliation,
  where the dependency is a closed financial
  record, not code coupling.

WINNER: CANDIDATE A. It beats v1 on (3) by
naming what breaks (Finance's quarter
reconciliation), who owns it, the completed
deed it rests on (signed-off invoices), and
what it costs ($214k un-closes if fixed),
and on (4) by putting the wit on that same
fact - the total is admittedly wrong, yet
Finance reconciles to the cent against it.

Revision note (v2 draft -> final): the first
draft read "Finance now reconciles the
quarter against its wrong total, so fixing
it would reopen $214k of closed invoices."
Re-reading against criteria 4 and 5, "reopen
... closed" spent two words on one idea and
the tail had no fresh turn. The final line
adds "to the cent" (the precision paradox
is the joke), replaces the tail with
"un-close $214k of signed-off invoices"
(a fresher verb plus a named completed
deed), and drops "now" to stay tight.
"""
import os

ENTRY = (
    "I shipped the rounding bug as a stopgap, but Finance "
    "reconciles the quarter to the cent against its wrong "
    "total, so fixing it would un-close $214k of signed-off "
    "invoices."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # Agent voice first, mechanism second, punchline last (1, 3, 5):
    assert ENTRY.startswith("I shipped the rounding bug as a stopgap")
    assert "its wrong total" in ENTRY
    assert ENTRY.endswith("of signed-off invoices.")
    # The mechanism must be named, not implied (criterion 3):
    assert "Finance reconciles the quarter to the cent" in ENTRY
    assert "$214k" in ENTRY
    # Wit rides on the mechanism fact (criterion 4):
    assert "to the cent against its wrong total" in ENTRY
    assert "un-close" in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(tmp_path, 0o644)
    except OSError:
        pass
    os.replace(tmp_path, path)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    with open(path, "rb") as f:
        landed = f.read()
    assert landed == ENTRY.encode("utf-8"), landed
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
