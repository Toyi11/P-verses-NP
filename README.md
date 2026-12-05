# P-verses-NP — Explorations

Small, hands-on explorations of the P vs NP question — not a claim to solve it.

The question, in one line: are problems whose answers are easy to *check* also easy to *find*?

## Experiment 1 — timing brute force

`exp1_timing.py` uses subset sum: given numbers, is there a subset that adds up to a target?

- Finding one by trying every subset: 2^n tries (exponential).
- Checking a proposed subset: just add its numbers up (fast).

Run it with:

```bash
python3 exp1_timing.py
```

Results on one run (your times will vary a little):

| n | subsets (2^n) | find | check |
|---|---:|---:|---:|
| 10 | 1,024 | 0.0001s | 0.000001s |
| 14 | 16,384 | 0.0025s | 0.000001s |
| 18 | 262,144 | 0.0462s | 0.000001s |
| 20 | 1,048,576 | 0.1877s | 0.000002s |
| 22 | 4,194,304 | 0.7745s | 0.000002s |
| 24 | 16,777,216 | 3.3091s | 0.000003s |

Finding roughly quadruples when n grows by 2 — that is the exponential blow-up. Checking stays at a few microseconds. Sorting, a polynomial-time job, takes 0.0015s even at n=10,000.

This shows the gap in practice. It does not prove P != NP.
