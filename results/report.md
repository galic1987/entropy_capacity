# Simulation Results: Quantum-Geometric Separation of Complexity Classes

We performed a comprehensive simulation to evaluate the proposed "Tensor Network Entropy" ($\mathsf{TNEnt}$) and "Row Entropy" ($\mathsf{RowEnt}$) invariants.

## 1. Negative Results (Phase 1)

*   **Canonical Basis:** Both $\det_n$ and $\mathrm{perm}_n$ exhibit Volume Law entanglement.
*   **Orbit Optimization:** Minimizing entropy over the $GL(N)$ orbit closure yields **zero** for both classes. This is because both polynomials can degenerate to a single monomial (product state).
*   **Row Encoding:** In the raw row-partition basis, $\det_n$ and $\mathrm{perm}_n$ have **identical** Schmidt rank ($\binom{n}{k}$) and entropy ($\log \binom{n}{k}$).

**Conclusion:** Simple entropic invariants defined on the raw orbit closure are insufficient because the closure is too large (contains product states) and the raw basis does not capture the computational structure.

## 2. The Theoretical Pivot (Phase 2)

Based on these findings, we have pivoted to a **Capacity Obstruction** framework.
Instead of asking "What is the simplest state in the orbit?", we ask "What is the minimum *Tensor Network complexity* required to represent the state?".

*   See `results/capacity_conjecture.md` for the full theoretical formulation.
*   See `results/inequalities.md` for earlier candidate inequalities based on sign-stability.

## 3. Summary of Data

| $n$ | Metric | Result | Interpretation |
|---|---|---|---|
| 3-5 | Raw Row Entropy | $\det \approx \mathrm{perm}$ (Volume Law) | Indistinguishable in raw basis |
| 3-4 | Optimized Orbit Entropy | $0.0000$ (Both) | Indistinguishable due to monomials |
| Theory | ABP Width | $\det \in \text{Poly}$, $\mathrm{perm} \in \text{Exp}$ | **Separable via TNS Capacity** |

The separation exists not in the *values* of entropy for generic representatives, but in the **existence** of a low-bond-dimension representation (ABP/MPS) for the Determinant which is conjectured to not exist for the Permanent.
