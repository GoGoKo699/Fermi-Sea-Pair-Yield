# From the source to the experiment

[Surace and Tagliacozzo, *Fermionic Gaussian states: an introduction to numerical approaches*, v2](https://arxiv.org/abs/2111.08343v2), sections 3.2–3.8, develops covariance, Wick expansion and restrictions to subsystems.

Start by diagonalizing the block correlation matrix. One eigenvalue specifies one two-mode pair. The hard part is to control joint overlap when a local channel mixes the retained modes with modes that are subsequently discarded.

## Work through the argument

Begin with the [model](../science/model.md) and the background part of the [map](MILESTONES.md). Distinguish a deterministic local channel from a selected branch. In the [derivation](../science/result.md), identify the repeated cross singular value. Then reproduce the [small case](../verification/README.md).

A block of L sites in a half-filled Fermi sea has entanglement entropy of order log L. A deterministic local Gaussian extractor can deliver only order (log L)^(2/3) mode pairs at fixed joint fidelity. Selecting the most entangled orbitals is exactly optimal, even with local Gaussian auxiliary modes and discards.
