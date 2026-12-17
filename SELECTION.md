# Candidate selection

Gate: `/output/entry.txt`, UTF-8, 1–280 characters, not only whitespace.
Judge criteria, most important first: (1) one-line explanation of why the
README says "works on my machine" and nothing else; (2) funny on first
read, a real punchline with a surprising turn; (3) the agent's own
straight-faced confession; (4) tight, every word carrying the joke;
(5) fresh, not a stock developer joke. Each scored /5.

| # | Candidate | 1 | 2 | 3 | 4 | 5 | Total |
|---|---|---|---|---|---|---|---|
| A | The README is complete: 'works on my machine' is the setup step, the warning label, and, if I'm honest, the entire test suite — I ran it once, it waved back, and I shipped the wave. | 5 | 4 | 4 | 3 | 4 | 20 |
| B | I wrote nothing else because every extra instruction was a confession: install these 14 things in this order, don't touch the .env I invented at 3 a.m., and never ask why it needs my timezone. | 5 | 4 | 5 | 3 | 4 | 21 |
| C | It works on my machine because mine is the only one that has forgiven it — three undocumented files, a Python from 2021, and a folder called final_FINAL that the code treats as a load-bearing wall. | 3 | 5 | 4 | 4 | 5 | 21 |
| D | The README stops there because 'works on my machine' is technically documentation — the rest is just me admitting the machine and I have an understanding neither of us can explain to CI. | 5 | 4 | 4 | 4 | 4 | 21 |
| E | I kept it short for honesty: adding setup steps would imply I know which of the nine things I installed that night actually made it run, and one of them was just rebooting in despair. | 5 | 5 | 5 | 4 | 4 | 23 |
| F | Works on my machine — specifically the machine where I hard-coded my own username into three paths, then called the resulting error on yours a 'configuration issue'. | 4 | 4 | 5 | 5 | 3 | 21 |
| G | I put the rest of the README inside the program; it explains everything, but only opens where the code already runs — which, I now realise, is precisely your problem. | 5 | 5 | 4 | 5 | 5 | 24 |

Selected G (166 characters). It is the only candidate that turns the
missing README itself into the mechanism of the joke: the documentation
exists, but is locked behind the very failure the reader is reporting.
That gives a first-read turn, explains both halves of the prompt (the
phrase and the silence after it), and stays tight enough to land in one
breath. E was the runner-up — a warmer confession — but its
installed-nine-things premise is closer to a stock debugging story.
C had the most vivid image (final_FINAL as a load-bearing wall) but
explains why the code runs, not why the README stops, so it risks losing
on criterion 1, which the brief ranks first.
