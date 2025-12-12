# Row-Partition Entropic Functional Analysis

We implemented the "Separation Machine" based on the `RowEnt` functional:
$$ \mathsf{RowEnt}_n^{(\alpha)}(P_n) = \inf_{g \in G_n} \sup_{R \subset [n], |R|=\lfloor \alpha n \rfloor} \frac{1}{|R|} S_R(g \cdot |P_n\rangle) $$

## Results

We ran the optimization for small system sizes using the L-BFGS-B algorithm to find the infimum over the orbit $GL(n)^{\otimes n}$.

| $n$ | Cut $k$ | Poly | Initial Entropy (Standard Basis) | Optimized Entropy ($\mathsf{RowEnt}$) |
|---|---|---|---|---|
| 3 | 1 | Det | 1.0986 ($\approx \log 3$) | **0.0000** |
| 3 | 1 | Perm | 1.0986 ($\approx \log 3$) | **0.0000** |
| 4 | 2 | Det | 0.8959 ($\approx \frac{1}{2}\log 6$) | **0.0000** |
| 4 | 2 | Perm | 0.8959 ($\approx \frac{1}{2}\log 6$) | **0.0000** |

## Analysis

### 1. Standard Basis Behavior
In the standard "Row vs Row" basis (where basis states are $|\text{column indices}\rangle$), both the Determinant and Permanent states correspond to superpositions over permutations.
The reduced density matrix for a block of $k$ rows is block-diagonal, where each block corresponds to a *set* of $k$ chosen columns.
The rank of the reduced density matrix is effectively the number of such sets, $\binom{n}{k}$.
Thus, the initial entropy is $S \approx \log \binom{n}{k}$, which scales linearly with $n$ (Volume Law).
*   Result: Both Det and Perm start with Volume Law entanglement.

### 2. Orbit Closure Collapse
The optimization successfully reduced the entropy to **zero** for both polynomials.
This confirms that the orbit closure $\overline{GL(n)^{\otimes n} \cdot P}$ contains **Product States** for both classes.
Specifically, both polynomials can degenerate to a monomial (e.g., $x_{11} x_{22} \dots x_{nn}$) via diagonal scaling (projection).
Since a monomial corresponds to a product state $|1\rangle_1 \otimes |2\rangle_2 \otimes \dots \otimes |n\rangle_n$, its entanglement across any row cut is zero.

### 3. Conclusion
The proposed functional $\mathsf{RowEnt}$ is **trivial** (identically zero) for any polynomial that supports a monomial in its orbit closure.
Consequently, the "Perm Volume Law" conjecture is **false** under the definition involving the infimum over the closure.
To separate VP and VNP, one must either:
1.  Exclude degenerations from the set of allowed transformations (e.g., restrict to Unitary orbit).
2.  Use a functional that is not minimized by simple monomials (e.g., one that requires "non-vanishing" of certain invariants).
3.  Target fine-grained spectral properties that differ between the symmetric and antisymmetric subspaces, rather than just the minimum entropy.
