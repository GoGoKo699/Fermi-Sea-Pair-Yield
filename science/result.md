# A bound that allows local discards

## A single cut

A pure Slater state has an occupied-space projection P. For a block eigenvector a with eigenvalue p between zero and one, the component of Pa outside the block has norm $`\sqrt{p(1-p)}`$ since P is a projection. These components for orthogonal eigenvectors are mutually orthogonal. Normalizing them gives partner orbitals b and occupied modes $`\sqrt p\,a+\sqrt{1-p}\,b`$. Selecting the m best pairs and matching phases therefore attains the product in the [claim](model.md). The rest factors out. The interval eigenvalues are interior since a nonzero trigonometric polynomial cannot vanish throughout either spectral arc.

## Why no other Gaussian output does better

Use real Majorana covariance $`G_{jk}=i\langle[c_j,c_k]\rangle/2`$ with $`\{c_j,c_k\}=2\delta_{jk}`$. Its norm is at most one. Each pair above contributes the singular value $`2\sqrt{p(1-p)}`$ twice to the cross block, by taking the two real quadratures of the orbitals. Independent local dilations multiply the input cross block on both sides by contractions. Its ordered singular values cannot increase, by the min–max principle.

Choose output coordinates so the target covariance has upper cross block I and diagonal blocks zero. Write X for the actual upper cross block. The pure-target overlap is

```math
 2^{-2m}\sqrt{\det(I-G_0 G)} .
```

Indeed, in target canonical pairs the target projector is a product of $`2m`$ commuting factors $`(1\pm i c_j c_k)/2`$. Wick expansion is the Pfaffian expansion of $`G_0+G`$ up to the target orientation and the normalization above. Squaring gives the determinant since $`G_0^2=-I`$.

Rotate both Majorana lists by the same orthogonal matrix diagonalizing $`(X+X^T)/2`$, preserving the target. Denote its eigenvalues in descending order by $`x_i`$. In $`I-G_0G`$ each row from coordinate i, on either side, has squared norm at most $`2+2x_i`$ by expanding the norm and using contractivity. Hadamard's determinant inequality gives

```math
 F\le\prod_{i=1}^{2m}\sqrt{(1+x_i)/2}.
```

On the subspace orthogonal to the first i−1 right singular vectors of X, the quadratic form of its symmetric part is bounded above by the ith singular value. Thus every factor is bounded by its ordered input counterpart. The two equal singular values per orbital give exactly the attainable product. This argument handles impure reduced outputs and rotations that mix several Schmidt modes.

## From spectral spacings to a whole bank of pairs

Write $`u=\ln((1-p)/p)`$. Under the affine symbol transformation $`1+(e^{2\pi\gamma}-1)C`$ for fixed positive γ, the half-circle symbol meets Theorem 1.3 of Deift, Its and Krasovsky. In their equations (5.3), (5.9)–(5.11), the phase is

```math
 L\pi/2 + u\ln(2L)/\pi -2\arg\Gamma(1/2+iu/(2\pi)).
```

The cosine of this phase has a uniform vanishing remainder on a compact central interval. Every interior zero of the cosine has a nearby eigenvalue by the sign change. The spacing lower bound in that theorem precludes two in a vanishing fraction of one period. The final gamma term is smooth and zero at the origin. Consequently the jth smallest absolute logit is $`(\pi^2/\ln L)(j/2+O(1))`$ uniformly for j up to a fixed multiple of $`(\ln L)^{2/3}`$. The bounded offset includes parity and the two sides of the spectrum.

The negative log of one factor is $`-\ln[(1+\mathrm{sech}(u/2))/2]=u^2/16+O(u^4)`$. Summing squares gives $`\pi^4 m^3/(192\ln^2 L)+o(1)`$ for the negative log of the product. The fourth-order error is bounded by a constant times $`m^5/\ln^4 L`$ and tends to zero. Monotonicity in m gives the supercritical conclusion. The joint cost comes from many small deviations from half occupation.

[Assumptions and claim](model.md) · [Finite tests](../verification/README.md) · [Sources](../references/README.md)
