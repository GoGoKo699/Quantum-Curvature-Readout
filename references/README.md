# Sources and comparison

## Field sensing

- [Sekatski et al., Optimal distributed sensing in noisy environments](https://arxiv.org/abs/1905.06765) isolate spatial profiles using noise-insensitive superpositions. Their single-event discussion explains the importance of intermediate eigenvalues. Here every binary coupling and location is fixed. The adjustment strip proves that a nearly maximal diameter actually becomes a consecutive spectrum.
- [Altenburg et al., Estimation of gradients in quantum metrology](https://arxiv.org/abs/1703.09123) analyze gradient precision including unknown uniform offsets. Local sensitivity need not exclude global aliases.

## Occupation constraints

- [Quantum Detuning Coding](https://github.com/GoGoKo699/Quantum-Detuning-Coding/tree/28999ad111a99fb99f2d506616b9889460507a11) uses binomial moments to protect a message from polynomial drift. Here the second moment carries the desired signal.
- [Kerr Phase Query Thresholds](https://github.com/GoGoKo699/Kerr-Phase-Query-Thresholds/tree/7ce356380876cad5fc34028478680ec799166fd7) uses adaptive Fourier histories and a uniform nuisance average for bosonic Kerr phases. Its quadratic function acts on the occupation at each call. Here the occupation is binary and the quadratic function acts on position. The fixed-array filling argument is different.

The comparison covers these specific results. It is not a claim of exhaustive priority.

[Scientific guide](../science/README.md) · [Educational source](../learning/README.md)
