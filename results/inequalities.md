# Candidate Asymptotic Inequalities for Complexity Separation

*(Note: This document records the "Sign-Stability" hypothesis formulated during Phase 1. See `capacity_conjecture.md` for the current Phase 2 direction.)*

Following the analysis of the "Raw Row Encoding" and "RowEnt" functional, we established that:
1.  **Single-Marginal Identity**: The rank and entropy of row blocks are identical for $|\det_n\rangle$ and $|\mathrm{perm}_n\rangle$ in the raw basis.
2.  **Orbit Closure Degeneration**: Both classes degenerate to product states (monomials) in their orbit closures, rendering "Minimal Entropy" invariants trivial.

Therefore, a valid separation must target the **global phase structure** (symmetry vs. antisymmetry) which cannot be locally washed out by $GL(n)^{\otimes n}$ actions.

## Candidate 1: The "Positive Cone" Distance (Sign-Stability)

The Permanent state $|\mathrm{perm}_n\rangle$ lies in the **Positive Cone** of the computational basis (all coefficients are non-negative).
The Determinant state $|\det_n\rangle$ has coefficients $\pm 1$ determined by permutation parity.

**Hypothesis**: The Determinant cannot be transformed into a strictly non-negative state (in the standard basis) via local group actions $g_1 \otimes \dots \otimes g_n$.

Define the distance to the positive cone modulo GL action:
$$ \delta(P) = \inf_{g \in G_n} \mathrm{dist}_{L^2}( \frac{g \cdot P}{\|g \cdot P\|}, \mathcal{K}_+ ) $$
where $\mathcal{K}_+$ is the cone of non-negative tensors.

*   **Conjecture**: $\delta(\mathrm{perm}_n) = 0$.
*   **Conjecture**: $\delta(\det_n) \ge c > 0$ for all $n$.

This captures the intuition that the "sign problem" of the Determinant is robust against local basis changes.

## Candidate 2: Representation-Theoretic Support

Let the group $S_n$ act on the state by permuting the rows.
*   $|\det_n\rangle$ transforms under the **Sign Representation**.
*   $|\mathrm{perm}_n\rangle$ transforms under the **Trivial Representation**.

While local operations $g_1 \otimes \dots \otimes g_n$ break this global symmetry, they map the state to a superposition of representations.
However, if we consider the **Geometric Measure of Entanglement (GME)** with respect to the "Symmetric Subspace" embedding:

**Conjecture**: The overlap of the orbit closure of Determinant with the symmetric subspace $Sym^n(\mathbb{C}^n)$ is "exponentially small" compared to the Permanent.
$$ \sup_{g \in G_n} \frac{\| P_{Sym} (g \cdot \det_n) \|}{\| g \cdot \det_n \|} \ll \sup_{g \in G_n} \frac{\| P_{Sym} (g \cdot \mathrm{perm}_n) \|}{\| g \cdot \mathrm{perm}_n \|} = 1 $$

## Candidate 3: Multi-Cut Mutual Information rigidity

While single-cut entropies are identical for the raw states, the **conditional** correlations might differ under optimization.
For the Permanent, the "Bosonic" nature might allow correlations to be "concentrated" into specific patterns (clustering), whereas the "Fermionic" repulsion of the Determinant forces correlations to be more diffuse.

**Conjecture**: Maximize the sum of pairwise Mutual Informations $\sum I(R_i : R_j)$ over the orbit.
The Permanent (being able to mimic Bosonic bunching) might achieve higher total correlation concentration than the Determinant (which is Pauli-blocked).
