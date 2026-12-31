# How many balanced pairs survive a missing interval?

Keep two length-$`L`$ windows of the infinite half-filled hopping chain. Discard the $`R\ge1`$ sites between them and both exterior regions. Put $`D=\ln(L/R)`$. At joint squared fidelity at least 0.9, the maximum number of balanced one-fermion mode pairs obtainable by deterministic local Gaussian channels is

```math
\Theta(D^{2/3})\qquad (D\to\infty).
```

This holds for arbitrarily slow divergence. Local Gaussian ancillas are independent and local discards are allowed. There is no communication or selection of successful branches. Unrestricted passive mode rotations within each window already achieve the order. The target is a product of occupied symmetric orbitals and empty antisymmetric orbitals, one of each per pair, in a fixed fermionic ordering. Conversion to unconstrained spin qubits is a different task.

## The relevant edge of the spectrum

The one-body kernel at nonzero separation $`u`$ is $`\sin(\pi u/2)/(\pi u)`$, with diagonal $`1/2`$. The cross block splits into two rectangles linking opposite site parities. Number the sites inward from the gap by $`a,b=0,\ldots,L-1`$. In a nonzero rectangle write $`a=2i+\alpha`$ and $`b=2j+\beta`$ with $`\alpha,\beta\in\{0,1\}`$. Removing row and column signs gives

```math
H_{ij}=\frac{1}{2\pi(i+j+h)},\qquad h=\frac{R+1+\alpha+\beta}{2}\ge\frac32.
```

For either rectangle let $`s_j`$ now denote singular values in decreasing order, indexed from one. We will prove the moving-edge estimate

```math
\sum_{j=1}^m (1/2-s_j)
=\left(\frac{\pi^4}{12}+o(1)\right)\frac{m^3}{D^2}
\quad\text{if }m\to\infty,\quad m=o(D).
```

The equal-size leading square of the smaller side and the square extended to the larger side sandwich the rectangle's ordered singular values by compression. Both squares are positive semidefinite by the Laplace integral of $`1/(x+y)`$. Write $`N=L/2+O(1)`$ for either square size.

## No more than a narrow band of good modes

Use the integral operator $`K`$ with kernel $`1/[2\pi(x+y)]`$ on the positive half-line. Embed coordinate $`i`$ as the indicator of the unit cell centered at $`x_i=i+h/2`$. These cells form the interval $`[a_0,a_0+N]`$ with $`a_0=(h-1)/2`$ comparable to $`R`$. Its logarithmic length is $`D_0=D+O(1)`$ uniformly. The compression of $`K`$ to the cells dominates $`H`$ in positive semidefinite order. Indeed, at Laplace parameter $`t\gt0`$ each vector component $`e^{-t x_i}`$ is multiplied under cell integration by the same factor $`2\sinh(t/2)/t\ge1`$. Integrating the positive rank-one forms proves the claim.

The unitary substitution $`g(u)=e^{u/2}f(e^u)`$ turns $`K`$ into convolution by $`1/[4\pi\cosh(u/2)]`$. With angular frequency $`\xi`$ its multiplier is $`\tfrac12\mathrm{sech}(\pi\xi)`$, by the beta integral $`\int_0^\infty t^{z-1}/(1+t)\,dt=\pi/\sin(\pi z)`$ at $`z=1/2-i\xi`$. Thus the loss multiplier is

```math
b(\xi)=\tfrac12(1-\mathrm{sech}(\pi\xi))
=\tfrac{\pi^2}{4}\xi^2+O(\xi^4).
```

Transform the top $`m`$ orthonormal eigenvectors embedded as above. The sum of their squared unitary Fourier amplitudes has mass $`m`$ and is bounded pointwise by $`D_0/(2\pi)`$ by Bessel's inequality on the common interval. As $`b`$ increases with absolute frequency, the least possible weighted integral fills that cap from zero outwards. This follows by subtracting the boundary value of $`b`$ and comparing the two densities inside and outside the band. Consequently the total loss is at least

```math
\frac{D_0}{2\pi}\int_{-\pi m/D_0}^{\pi m/D_0} b(\xi)\,d\xi
=\left(\frac{\pi^4}{12}+o(1)\right)\frac{m^3}{D^2}.
```

## Trial modes and both discretization errors

Remove whole cells at the low end until the left endpoint $`A`$ first reaches at least $`D^3`$, retaining all cells if already above that threshold. The remaining log interval has length $`D_1=D+O(\ln D)`$ since $`a_0`$ is bounded below and $`L/R=e^D`$. Use the first $`j`$ Dirichlet sine functions there, extended by zero. Every unit vector in their span satisfies $`\|g'\|_2\le\pi j/D_1`$. The global inequality $`b(\xi)\le\pi^2\xi^2/4`$ follows by integrating $`\mathrm{sech}(v)\tanh(v)\le v`$ for positive $`v`$. The continuous loss is therefore at most $`\pi^4j^2/(4D_1^2)`$.

Returning to the $`x`$ variable gives $`\|f'\|_2\le A^{-1}(\|g'\|_2+1/2)`$. Projection onto unit-cell averages changes such a unit vector by $`O(A^{-1})`$ in norm by the interval Poincaré inequality, uniformly for $`j\le m=o(D)`$. This preserves dimension and changes the normalized Rayleigh quotient by $`O(A^{-1})`$ since $`\|K\|=1/2`$.

Finally the difference between the averaged matrix and the center samples on the retained cells has entries bounded by $`C(x_i+x_j)^{-3}`$ by Taylor's formula, since the linear term integrates to zero. Row and column sums are $`O(A^{-2})`$, giving the same operator bound. Min–max on this projected trial space now yields

```math
1/2-s_j\le \frac{\pi^4 j^2}{4D_1^2}+O(D^{-3}).
```

Summation gives the matching upper estimate. Restricting away the small cells was used only for the trial space.

## From the edge to unconditional fidelity

Keep a single opposite-parity rectangle. The local one-body matrices are then exactly half the identity. Passive singular-vector rotations give independent two-mode Gaussian factors with matrix $`\left(\begin{smallmatrix}1/2&s_j\\s_j&1/2\end{smallmatrix}\right)`$. Wick factorization or diagonalization in the symmetric and antisymmetric basis gives joint overlap $`\prod_{j\le m}(1/2+s_j)^2`$. For $`m\sim cD^{2/3}`$ with fixed positive $`c`$, the largest contributing deficit vanishes by the trial bound. The product tends to $`\exp(-\pi^4c^3/6)`$.

For the converse let $`t_j`$ be the merged singular list of **both** rectangles. The Majorana cross covariance has singular values $`2t_j`$ twice each. Local Gaussian dilations multiply this block by contractions on the two sides, so its ordered values cannot increase. For completeness, in coordinates where the pure target covariance $`G_0`$ has identity upper cross block, write $`G`$ for the output covariance and $`X`$ for its upper cross block. The Gaussian squared overlap is $`2^{-2m}\sqrt{\det(I-G_0G)}`$ by the Wick expansion of the target projector. Simultaneously diagonalize the symmetric part of $`X`$ by the same coordinate change on both sides. Each row of $`I-G_0G`$ now has squared norm at most $`2+2x_i`$, where $`x_i`$ is the corresponding eigenvalue counted once on each side, since $`\|G\|\le1`$. Hadamard's inequality and the ordered bound $`x_i\le s_i(X)`$ by min–max give

```math
F_m\le\prod_{j=1}^m(1/2+t_j)\le\exp\!\left[-\sum_{j=1}^m(1/2-t_j)\right].
```

The merged deficit is the minimum over splits of $`m`$ of the two partial sums. Its leading constant is $`\pi^4/48`$ by minimizing $`x^3+(1-x)^3`$ at $`1/2`$. Formally, take any convergent subsequence of the minimizing split fractions and apply the estimate to each positive limiting fraction, bounding any remaining loss by zero from below. The equal split attains this constant. Thus sufficiently large fixed $`c`$ rules out 0.9, while small fixed $`c`$ suffices. Discarding extra pairs cannot lower fidelity to the reduced target. The two constants bound the optimal curve and do not assert its exact value.

## Context

The proof combines the [Gaussian determinant converse](https://github.com/GoGoKo699/Fermi-Sea-Pair-Yield/blob/b62a548e236b9cb34706e7bec4c36ef500b61dc7/science/result.md) with [opposite-sublattice factorization](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout/blob/641b581499130f82fedb640df1f8be786087f323/science/local-pairing.md). [Kádár, Keyl and Schlingemann](https://arxiv.org/abs/1003.2797) studied quasifree distillation including lattice hopping, and [Fedele](https://arxiv.org/abs/1903.11572) gives spectral density results for truncated Hankel operators. The calculation here controls a shrinking spectral band uniformly in a growing gap, for the unconditioned joint target.

## Reproducing the example

Run `python3 verification/check_separated_windows.py` from the repository root. The [check](../verification/check_separated_windows.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Fermi-Sea-Pair-Yield/tree/b62a548e236b9cb34706e7bec4c36ef500b61dc7/science) and the [second model](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout/tree/641b581499130f82fedb640df1f8be786087f323/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
