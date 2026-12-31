# Finite checks

At the root, use Python 3.11 or later with assertions enabled. The script uses only the standard library.

```bash
python3 verification/check.py
```

Expected output

```text
Longest runs, n = 4 to 14: 1 1 1 1 3 3 5 11 29 36 51
Switch intervals and mirror sweeps verified.
```

The enumeration groups actual strings by the two nuisance moments. The switch test checks disjointness, position sums and reachable increments for m through 40. The mirror sweep checks pair gaps and endpoints for k through 60. These finite cases illustrate the construction. The asymptotic constant follows from the integral and interval proof.

[Script](check.py) · [Analytical argument](../science/README.md)
