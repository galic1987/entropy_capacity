# The Capacity Obstruction: A Tensor Network Approach to VP vs VNP

## 1. The Pivot: From Symmetry to Capacity

Our initial investigation ("Phase 1") focused on **Symmetry Obstructions** (Stability Gap) and **Entropic Obstructions** (Minimal Entropy) in the $\mathrm{GL}(N)$ orbit closure.
*   **Result:** These obstructions are fragile. The orbit closures of both $\det_n$ and $\mathrm{perm}_n$ contain product states (monomials), causing simple entropic invariants to collapse to zero. Furthermore, in the "Row Encoding", both classes exhibit identical volume-law entanglement scaling.

This necessitates a pivot to **Capacity Obstructions**. Unlike Symmetry (which is broken by projections/padding) or Minimal Entropy (which detects the "simplest" degeneration), **Capacity** measures the *minimum resources* required to represent the state in a robust computational model.

## 2. Theoretical Framework

### 2.1 Projections and Tensor Networks
Standard Geometric Complexity Theory (GCT) asks if $\mathrm{perm}_n$ is a projection of $\det_m$ for $m = \mathrm{poly}(n)$.
$$ P(x) = \det_m(L(x)) $$
where $L(x)$ is an affine linear map.

Key Insight:
*   $\det_m$ has an **Algebraic Branching Program (ABP)** of width $w = \mathrm{poly}(m)$.
*   An ABP corresponds to a **Matrix Product State (MPS)** (a 1D Tensor Network) with bond dimension $D = w$.
*   **Projections preserve bond dimension.** Applying $L(x)$ only changes the local tensors of the MPS, not its topology or bond dimension.

### 2.2 The Entanglement Width (EW)
We define the **Entanglement Width** $\mathrm{EW}(P)$ of a polynomial $P$ as the minimum max-cut entropy over all MPS representations compatible with its ABP structure.

*   **For Determinant:** Since $\det_m$ has a poly-width ABP,
    $$ \mathrm{EW}(\det_m \circ L) \le \log(\mathrm{poly}(m)) \approx O(\log m) $$
    This is an **Area Law** in the "computational time" direction of the ABP.

*   **For Permanent:** We conjecture that $\mathrm{perm}_n$ does *not* admit a poly-width ABP.
    $$ \mathrm{EW}(\mathrm{perm}_n) \ge \Omega(n) $$
    This is a **Volume Law**.

## 3. The Capacity Gap Conjecture

**Conjecture:**
The orbit closure of the Determinant (and its projections) is confined to a manifold of **Low-Capacity Tensor Networks** ($\mathcal{M}_{\text{AreaLaw}}$).
The Permanent lies in the **High-Capacity** region ($\mathcal{M}_{\text{VolumeLaw}}$).

$$ \mathrm{VP} \subseteq \mathcal{M}_{\text{AreaLaw}} \quad \text{vs} \quad \mathrm{VNP} \cap \mathcal{M}_{\text{AreaLaw}} = \emptyset $$

This obstruction is **robust** against projections because projections cannot increase the "channel capacity" (bond dimension) of the underlying tensor network required to compute the polynomial.

## 4. Proposed Research Program

1.  **Explicit Constructions:** Construct explicit poly-bond MPS for $\det_n$ using the Berkowitz or Mahajan-Vinay algorithms.
2.  **Lower Bounds:** Prove lower bounds on the bond dimension for $\mathrm{perm}_n$ in restricted ABP models (e.g., Monotone ABPs).
3.  **Geometric Invariants:** Identify polynomial invariants that vanish on the variety of low-bond MPS ($\mathcal{M}_{\le m}$) but are non-zero for the Permanent.
