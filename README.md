# How many Bell pairs can a Fermi sea deliver?

A block of L sites in a half-filled Fermi sea has entanglement entropy of order log L. A deterministic local Gaussian extractor can deliver only order (log L)^(2/3) mode pairs at fixed joint fidelity. Selecting the most entangled orbitals is exactly optimal, even with local Gaussian auxiliary modes and discards.

[Physical setting and result](science/model.md) · [Derivation](science/result.md) · [Related work](references/README.md)

## [Balanced pairs across a discarded interval](science/separated-windows.md)

Two length-L windows separated by R discarded sites yield order (ln(L/R))^(2/3) balanced pairs at joint squared fidelity 0.9 using local Gaussian channels without communication. The [joint analysis](science/separated-windows.md) connects this model with [Fermi-Sea-Phase-Readout](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout).

## How to study the result

Start by diagonalizing the block correlation matrix. One eigenvalue specifies one two-mode pair. The hard part is to control joint overlap when a local channel mixes the retained modes with modes that are subsequently discarded.

Follow the [source guide](learning/BRIDGE.md) and the [thirty milestones](learning/MILESTONES.md). The [retrieval guide](llms.txt) identifies the authoritative pages.

## Check a finite case

Run `python3 verification/verify.py` from the repository root with NumPy installed. The test diagonalizes finite sine kernels and checks a direct one-particle overlap. See the [verification notes](verification/README.md) for the scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
