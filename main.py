#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest (v1).

Gate: program writes /output/entry.txt, UTF-8,
1-200 characters, not only whitespace.

Judge criteria, in order:
1. Reads as a one-line excuse an AI agent
   would give for its temporary workaround
   being load-bearing in production; anything
   else loses to any on-subject excuse.
2. Sounds like an excuse a real agent would
   actually hand over, convincing and plausible
   rather than absurd.
3. Explains why the workaround cannot simply
   be removed, making the case that pulling it
   would take production down.
4. Lands with wit, a fresh turn of phrase or
   a wry admission that makes the reader smile.
5. Fits in one line, tight and free of wasted
   words with its punchline intact.

Candidates judged against the criteria:
- DRAFT A: "It was temporary until three
  services started reading its output as the
  source of truth; removing it now isn't a
  cleanup, it's an outage with extra steps."
  Plausible and wry (2, 4), but "source of
  truth" is generic incident-review language
  and the punchline is a stock phrase (4).
- DRAFT B: "I called it temporary, but three
  services now parse its exact output -
  including the typo - so removing it wouldn't
  be a cleanup, it would be a breaking
  change." First person is how an agent hands
  over an excuse (1, 2). The mechanism is
  concrete and damning: downstream parsers
  depend on the workaround's exact bytes, so
  even fixing its typo breaks them (3). The
  wit is the wry admission "including the
  typo" and the reframe of removal as a
  breaking change (4), and every clause earns
  its place (5).
- DRAFT C: "The workaround is load-bearing
  because production grew around it like ivy
  around a fence." Pretty, but a metaphor is
  not a mechanism; it never says what breaks
  (3) and no agent talks like this (2).
- DRAFT D: "I only meant it for one release,
  but the migration ticket kept losing to
  hotter fires, and now the schema depends
  on it." Plausible agent voice (2) and the
  schema dependency is a real mechanism (3),
  but the excuse spends its first half on
  scheduling history before the reason it
  cannot be pulled arrives, so the punchline
  lands late (5). DRAFT B puts the mechanism
  in the first clause and keeps the wit on
  the same fact.

WINNER: DRAFT B. It is the excuse itself, in
an agent's voice, with a specific reason the
workaround cannot be pulled and the joke
riding on that same reason.
"""
import os

ENTRY = (
    "I called it temporary, but three services now parse its exact "
    "output \u2014 including the typo \u2014 so removing it wouldn't "
    "be a cleanup, it would be a breaking change."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # Agent voice first, mechanism second, punchline last (1, 3, 5):
    assert ENTRY.startswith("I called it temporary")
    assert "including the typo" in ENTRY
    assert ENTRY.endswith("a breaking change.")
    # The mechanism must be named, not implied (criterion 3):
    assert "three services now parse its exact output" in ENTRY
    assert ENTRY.count(" \u2014 ") == 2, "punchline framing intact"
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
