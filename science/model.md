# How many Bell pairs can a Fermi sea deliver?

Consider the pure, half-filled, infinite hopping chain. Alice owns L consecutive sites, Bob the full complement. The one-body density matrix restricted to the block is

```math
 C_{ij}=\frac{\sin(\pi(i-j)/2)}{\pi(i-j)},\qquad C_{ii}=1/2 .
```

Use local orthogonal transformations of Majoranas, independent local Gaussian auxiliary modes and discards. These deterministic channels can mix particles and holes. Shared classical randomization does not improve a linear score. There is no selected measurement branch or communication. Nonlocal modes within a party are allowed. For the infinite complement it suffices to handle the finite span of partner orbitals, or approximate these in one-particle norm.

The target consists of m disjoint delocalized single fermions, each in the equal superposition of its Alice and Bob modes. We ask for their joint pure-state overlap (squared fidelity), in a fixed fermionic ordering. These are mode pairs. Converting them to freely usable spin qubits under a parity superselection rule is a separate task.

Let $`p_j`$ be eigenvalues of C ordered by increasing distance to one half. For $`1\le m\le L`$ the exact maximum is

```math
 F_m=\prod_{j=1}^m\left(\tfrac12+\sqrt{p_j(1-p_j)}\right).
```

For $`m/(\ln L)^{2/3}\to c\ge0`$ it converges to $`\exp(-\pi^4 c^3/192)`$. Above that scale the overlap vanishes. For example the limit at c = 1 is approximately 0.602. The parameter is the natural logarithm of the number of sites.

[Proof and interpretation](result.md) · [Sources](../references/README.md)
