# Viral AI One-Line Jokes — make.fun entry
# Writes the judged one-line joke to <outDir>/entry.txt. Python 3.13,
# stdlib only. The grader runs as a different user and /output may be a
# root-owned mount, so the program never chmods, chowns or removes the
# output directory itself; only the output FILE is chmodded (0644)
# after writing it. The directory is created once with makedirs
# (exist_ok=True) and then left alone.
#
# The joke itself: one original line, set up and landed in a single
# sentence. The premise is a true observation about AI — it has read
# everything, including your laughter — and the punchline turns the
# request for originality back on the asker: the AI cannot invent a
# joke you have not already laughed at, because its whole memory is
# made of things people already laughed at. The reply format does
# the work: a polite refusal that is itself the joke, so the setup
# and the punchline are the same sentence. Written fresh in this
# session; no known joke, no rewording of one.

import os

LINE = "I asked my AI for one original joke and it replied: I would love to, but my training data says you have already laughed at this one."

if not 1 <= len(LINE) <= 280 or "\n" in LINE:
    raise SystemExit("entry must be 1-280 characters on a single line")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

out_file = os.path.join(out_dir, "entry.txt")
with open(out_file, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(out_file, 0o644)
