# How many Bell pairs can a Fermi sea deliver?

The first 12 steps build the model. Before moving to the proof, answer the question in step 12. **Which operations are allowed?** The remaining 18 steps work through the argument and its physical implications.

## Background

Start with the [source guide](BRIDGE.md) and [model](../science/model.md).

1. **What is occupied?** Represent a zero-temperature sea by a projection.
2. **Where does the sine come from?** Integrate plane waves over the occupied arc.
3. **What is the cut?** Restrict the projection to L sites.
4. **Why are occupations fractional?** Trace out a delocalized orbital's partner.
5. **What is a mode pair?** Normalize the one-particle superposition.
6. **Which overlap is measured?** Square the amplitude for all retained pairs at once.
7. **What does parity constrain?** Separate mode entanglement from spin Bell resources.
8. **Why Majoranas?** Convert complex amplitudes to real quadratures.
9. **How is a covariance bounded?** Use positivity of the two-point matrix.
10. **How do auxiliary modes enter?** Adjoin independent local blocks before rotation.
11. **How does discarding act?** Select rows and columns with contractions.
12. **Which operations are allowed?** Distinguish a deterministic local channel from a selected branch.

## From the model to the result

Use the [proof](../science/result.md) and [finite examples](../verification/README.md).

13. **How is a partner found?** Project a block eigenvector into the occupied space.
14. **Why are partners orthogonal?** Use idempotence of the global projection.
15. **What is the attainable overlap?** Multiply squared two-mode overlaps.
16. **How does the cut encode a pair?** Identify the repeated cross singular value.
17. **Why can mixing be tested globally?** Write the pure target as commuting quadratic factors.
18. **What does Wick expansion produce?** Recover the squared Pfaffian determinant.
19. **Which rotations keep the target?** Rotate both real lists together.
20. **How large is each row?** Bound the squared norm by twice one plus the diagonal correlation.
21. **Why diagonalize the symmetric part?** Use its ordered eigenvalues in a row bound.
22. **Which ordering is valid?** Apply the variational principle to right singular subspaces.
23. **Where is equality attained?** Keep entire orbital pairs.
24. **Which eigenvalues matter?** Select occupations closest to a half.
25. **How is the symbol matched?** Translate the arc step to the Toeplitz theorem.
26. **What spaces the logits?** Read the slope of the cosine phase.
27. **Why count both sides?** Relate absolute rank to half the index.
28. **What is the single-pair penalty?** Expand the negative logarithm at zero.
29. **Why a cubic exponent?** Sum the squared logit spacings.
30. **Which yield survives?** Invert the limiting overlap at fixed fidelity.

## Applying the final milestone to [balanced pairs across a discarded interval](../science/separated-windows.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (Cambridge, 2018) for the operational meaning of trace distance and fidelity. Turn the sum of edge deficits into a joint fidelity bound. Use both parity rectangles in the converse. Compare your calculation with the [finite check](../verification/check_separated_windows.py).
