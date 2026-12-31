# Filling the curvature spectrum

## A diameter bound

Two strings with equal weight and position sum have a difference orthogonal to every affine function of the tick. Write u for the tick minus (n−1)/2. In a Q difference we may replace the quadratic coefficient at that tick by

```math
\frac{1}{2}\left(u^2-\frac{n^2}{16}\right).
```

Each binary difference is at most one in magnitude. Summing absolute values bounds L−1 by a Riemann sum with leading term

```math
\frac{n^3}{2}\int_{-1/2}^{1/2}\left|t^2-\frac{1}{16}\right|dt=\frac{n^3}{32}.
```

The error is O(n²) by Lipschitz continuity. A wide diameter alone does not imply a long run. We next construct one.

## Long coarse sweep

Reserve a strip of O(√n) positions as specified below and use the largest multiple 4k of the remaining sites as a contiguous core. Ignore unused sites. Group the core into 2k mirror pairs, at distances r−1/2 from its center for r from 1 to 2k. Occupy both members of exactly k pairs. Their S and P are fixed. Up to a common constant the Q value is the sum of (r−1/2)² over selected pairs.

Slide the innermost k choices outward one vacant adjacent step at a time until the outermost k are selected. For instance move the outermost selected pair to its destination first. The rise for a step from r to r+1 is 2r, at most n. The total rise is exactly

```math
\sum_{r=1}^k\left[(r+k-1/2)^2-(r-1/2)^2\right]=2k^3.
```

## Independent fine adjustment

A switch selects the outer two or inner two of the four sites 0, 1, d, d+1 for an integer d at least two. Both choices have equal weight and position sum. The outer choice raises Q by d. Translating all four sites preserves these differences.

Set m to the ceiling of √n. Make m+2 disjoint switches with d=2, then one with d=3. Together they realize at least all increments from 2 through 2m+3 by parity. In a separate strip of length 4m put m switches with d=2m, starting at 0,2,…,2m−2 relative to that strip. Their four-site sets are disjoint. They translate the first interval by multiples of 2m from zero to 2m². The resulting intervals touch or overlap, covering 2 through 2m²+2m+3. In particular the missing increment one is harmless.

The strip costs 4(m+2)+5+4m ticks. For sufficiently large n the translated adjustment intervals overlap along the entire core sweep. All combined strings still have common S and P, including the adjustment sites. There are at least 2k³ consecutive Q values. As 4k=n−O(√n), the diameter bound and this construction give

```math
L\sim n^3/32,\qquad R_n\sim 1024\pi^2/n^6.
```

The exponent includes a growing baseline. Rescaling positions to a fixed aperture changes the meaning and periodic range of the parameter.

[Why consecutive frequencies matter](model.md) · [Reproduction](../verification/README.md) · [Sources](../references/README.md)
