# Why consecutive frequencies matter

## One use per tick

At ticks j from 0 to n−1 a two-level device applies the diagonal unitary with entries 1 and the exponential of i times

```math
a+jb+\binom{j}{2}c.
```

All angles range over a full circle. We allow any input, auxiliary systems, known controls between ticks and a final measurement returning an angle. There is one ordinary forward use at each tick and no tuning of its coupling. We count ticks at fixed spacing. The objective is worst-case expected loss 2−2cos(estimate−c) over all three angles.

For a binary string x let S be its weight, P the sum of occupied positions and Q the sum of the binomial coefficients at those positions. For fixed S and P, record the distinct Q values. Let L be the largest **number of consecutive integers** in any such record, with a singleton counting as one. The exact risk is

```math
R_n=2-2\cos\frac{\pi}{L+1}.
```

For example, at four ticks the occupied pairs {0,3} and {1,2} yield Q values 3 and 1. They encode twice the angle. No sector has neighbors and the minimax cost is 2, the cost of a uniform guess.

## Adaptive lower bound

Purify all controls, storing measurement records coherently. Expanding each use into its two basis projections gives a final vector

```math
\sum_{S,P,Q} e^{i(aS+bP+cQ)} v_{S,P,Q}.
```

The coefficients can overlap and need not be orthogonal. Integrating the squared norm over three uniform angles gives a sum of squared coefficient norms equal to one. The average cosine score involves only equal S and P and adjacent Q because multiplication by exp(−ic) shifts the Fourier index by one. The operator integrating exp(i estimate) against the output POVM has norm at most one by a measurement dilation. Thus the score is bounded by a sum of products of neighboring coefficient norms.

On a run with l vertices this sum is the quadratic form of a path matrix with entries 1/2 on its two neighboring diagonals. Its top eigenvalue is cos(π/(l+1)), as seen by substituting the positive sine eigenvector with zero endpoints outside the path. Summing over runs proves the average bound, hence the worst-case bound. Uniform nuisance angles are a lower-bound device only.

## Attainment

Take one basis string for each frequency on a longest run. Prepare them in order with amplitudes

```math
u_j=\sqrt{\frac{2}{L+1}}\sin\frac{\pi j}{L+1},\qquad j=1,\ldots,L.
```

The unknown nuisance phase and starting frequency of the run are global factors. On this subspace measure the Fourier vectors with jth component exp(i j t) for t equally spaced on a circle of size L+1, using the outer products divided by L+1 as effects. Complete the measurement arbitrarily on the orthogonal complement. Discrete orthogonality removes every nonzero harmonic up to L, including those in the cosine score. The achieved score is the neighboring product sum for **every** angle. This is the eigenvalue above. No assumption about efficient circuit synthesis enters the result.

Next · [Filling the curvature spectrum](proof.md) · [Sources](../references/README.md)
