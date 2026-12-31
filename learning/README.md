# Learning route

[Scientific guide](../science/README.md) · [Examples to reproduce](../verification/README.md)

## Reading bridge

Use [Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, Reference frames, superselection rules, and quantum information, version 3](https://arxiv.org/pdf/quant-ph/0610030).

- **II.B** — Follow how averaging a missing phase removes coherence between different number sectors.
- **II.C, Eqs. (2.24)–(2.26)** — Use the group average to separate physically distinguishable sectors from degrees of freedom within each sector.

A clock can have an unknown starting angle and an unknown rate. The reference-frame construction then carries two integer labels, total excitation and the sum of their positions. A single sector can contain many strings. Select those strings by a third label, their curvature frequency. The question becomes whether that label runs without gaps. The review supplies the symmetry argument. The two-register filter, the global risk calculation and the construction of consecutive integers are developed here.

## Background and preliminaries

The first 10 milestones build the language of the experiment. The remaining 20 follow its argument through the operational conclusion. Each step builds on the preceding one unless earlier steps are listed separately.

### M01 · What does a binary tick measure?

An occupied tick acquires the local phase relative to the ground level. The occupation is either zero or one.

Starting point · [II.B](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

### M02 · How does a pattern acquire phase?

Multiplying the phases of occupied sites turns a product of unitaries into a sum of phase angles.

Builds on M01 · [II.B](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

### M03 · Which phase is observable?

Subtract two pattern phases to eliminate any multiplier common to both.

Builds on M02 · [II.B](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

### M04 · Why average a nuisance angle?

An average over possible origins gives a lower bound on worst-case performance without supplying calibration.

Builds on M03 · [II.B](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

### M05 · What survives averaging?

Integrate the exponential of an integer multiple of the angle. Only zero difference survives.

Builds on M04 · [II.B](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

### M06 · What does the first label count?

Add occupied ticks. Equal weights remove the carrier phase from the relative signal.

Builds on M02, M05 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

### M07 · What does the second label count?

Add their positions. Equal sums remove the unknown first difference.

Builds on M06 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

### M08 · How is the chirp parametrized?

Take two discrete differences of the binomial profile. The result is one at each step.

Builds on M07 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

### M09 · Why a full circle?

Integer coefficients make the model periodic, while wide frequency spacings can hide distinct points on the circle.

Builds on M08 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

### M10 · Which coherences encode curvature?

Compare strings matching the first two labels. Only differences of their quadratic moments enter the relative phase.

Builds on M06, M07, M08, M09 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Why consecutive frequencies matter](../science/model.md)

## Narrative and innovation

### M11 · Why include adaptive histories?

Insert occupation projectors during a coherently controlled sequence to see all possible histories.

Builds on M10 · [Why consecutive frequencies matter](../science/model.md)

### M12 · Can histories overlap?

Distinguish nonorthogonal coefficient vectors from distinct Fourier labels. Orthogonality appears on integrating parameters.

Builds on M11 · [Why consecutive frequencies matter](../science/model.md)

### M13 · What normalizes the expansion?

Averaging over all three angles leaves a sum of squared norms equal to one.

Builds on M12 · [Why consecutive frequencies matter](../science/model.md)

### M14 · Which pairs earn cosine score?

Multiplying by the first harmonic permits precisely adjacent curvature frequencies in the same nuisance sector.

Builds on M10, M13 · [Why consecutive frequencies matter](../science/model.md)

### M15 · Can the detector amplify an edge?

View the angle-weighted measurement as a compression of a unitary. Its operator norm cannot exceed one.

Builds on M14 · [Why consecutive frequencies matter](../science/model.md)

### M16 · Why does a path appear?

Each distinct frequency has at most two neighbors. The quadratic form counts each edge once.

Builds on M15 · [Why consecutive frequencies matter](../science/model.md)

### M17 · What fixes the optimal amplitudes?

Solve the nearest-neighbor recurrence with zero boundary values to obtain the top sine vector.

Builds on M16 · [Why consecutive frequencies matter](../science/model.md)

### M18 · Why count vertices rather than span?

At four sites the only repeated nuisance label has a two-step gap. A large phase separation can earn zero first harmonic.

Builds on M17 · [Why consecutive frequencies matter](../science/model.md)

### M19 · How is the top score reached?

Prepare the sine amplitudes and use a discrete Fourier measurement with one more outcome than vertices.

Builds on M15, M17 · [Why consecutive frequencies matter](../science/model.md)

### M20 · Why is the guarantee uniform?

Finite Fourier orthogonality cancels undesired terms for each angle. Nuisance labels contribute a common phase.

Builds on M14, M19 · [Why consecutive frequencies matter](../science/model.md)

### M21 · How can a line bound the diameter?

Subtract any affine function from the quadratic profile before comparing matching patterns.

Builds on M20 · [Filling the curvature spectrum](../science/proof.md)

### M22 · Where should the sign change occur?

Center the ticks and balance the inner and outer halves to choose the constant in the residual.

Builds on M21 · [Filling the curvature spectrum](../science/proof.md)

### M23 · What sets the factor 1/32?

Integrate the absolute centered quadratic separately across the sign changes.

Builds on M22 · [Filling the curvature spectrum](../science/proof.md)

### M24 · Why use mirror pairs?

Every occupied pair costs the same two nuisance moments while its curvature depends on its radius.

Builds on M10, M23 · [Filling the curvature spectrum](../science/proof.md)

### M25 · How far can the pairs move?

Compare the first and last k radii in a core of 4k ticks. The rise is exactly twice k cubed.

Builds on M24 · [Filling the curvature spectrum](../science/proof.md)

### M26 · How large is a single gap?

Slide one pair outward into the next vacancy. The increase is linear in the current radius.

Builds on M25 · [Filling the curvature spectrum](../science/proof.md)

### M27 · What gives a prescribed increment?

Switch between inner and outer sites of a translated four-site pattern without altering either nuisance label.

Builds on M24, M26 · [Filling the curvature spectrum](../science/proof.md)

### M28 · How is the parity obstacle removed?

Combine two-step switches with a three-step switch. Starting at two avoids the impossible increment one.

Builds on M27 · [Filling the curvature spectrum](../science/proof.md)

### M29 · How do small strips bridge all gaps?

Interleave the longer switches so their endpoints remain disjoint. Translate the short interval across every coarse step.

Builds on M26, M27, M28 · [Filling the curvature spectrum](../science/proof.md)

### M30 · What sets the final accuracy?

The strip occupies a vanishing fraction of ticks. The contiguous run reaches the diameter to leading order, so the path eigenvalue gives the global cost at fixed spacing.

Builds on M20, M23, M29 · [Filling the curvature spectrum](../science/proof.md)
