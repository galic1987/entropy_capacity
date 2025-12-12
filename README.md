# Research Proposal: Quantum-Geometric Separation of Complexity Classes

## Title: Entropic Obstructions to Orbit Closure: A Quantum-Geometric Approach to VP vs. VNP

### Phase 2 Pivot: The Capacity Obstruction

**Update:** Initial simulations (see `results/report.md`) revealed that the original "Stability Gap" and "Minimal Entropy" conjectures are insufficient because the $\mathrm{GL}(N)$ orbit closure contains product states (monomials), causing entropic invariants to collapse to zero.

We have therefore pivoted to a **Capacity Obstruction** framework (see `results/capacity_conjecture.md`), which leverages the robust connection between **Algebraic Branching Programs (ABPs)** and **Tensor Networks (MPS)**.

*   **VP (Determinant):** Lives in the manifold of **Low-Bond-Dimension** tensor networks (Area Law), even under projections.
*   **VNP (Permanent):** Conjectured to require **Exponential Bond Dimension** (Volume Law) for any tensor network representation.

---

### Video Explanation: Entropic Capacity - Extended Edition

A comprehensive video explaining the core concepts of this research is available. The video uses rich associative metaphors to make the abstract algebraic geometry and quantum information theory accessible.

[![Entropic Capacity Explanation](https://img.youtube.com/vi/npg4h6BInVw/0.jpg)](https://www.youtube.com/watch?v=npg4h6BInVw)

**Visual Metaphors:**
*   **🛣️ ABP:** Visualized as a highway system with toll plazas.
*   **🏭 MPS:** Visualized as a factory assembly line with conveyor belts (bonds).
*   **🎲 Entropy:** Visualized as weather forecast certainty and dice probability distributions.
*   **🚰 Capacity:** Visualized as a pipe bottleneck or traffic jam.
*   **📸 Monotonicity:** Visualized as "blurring" an image (simplifying operations).
*   **❄️ Findings:** Visualized as the "Stability Gap" between a rigid ice crystal (Determinant) and a fluid water droplet (Permanent).
*   **🩻 SPD:** Visualized as an X-ray scanner revealing hidden compartments (complexity).

**Generating the Video:**
The video is generated programmatically using [Manim](https://www.manim.community/). The script is located at `scripts/entropic_capacity_extended.py`.

**Requirements:**
*   `manim` (requires system dependencies: `ffmpeg`, `cairo`, `pango`, `latex`)
*   Optional: ElevenLabs API key for AI voiceover (`export ELEVENLABS_KEY="your-key"`). If not provided, it runs without voiceover.

**Command:**
```bash
manim -pqh scripts/entropic_capacity_extended.py FullPresentation
```

---

### Phase 1: Original Theoretical Framework

#### 1. The Objects

Let $P_n$ be a homogeneous polynomial of degree $n$. We identify $P_n$ with its coefficient tensor $T_n \in (\mathbb{C}^d)^{\otimes n}$. The geometric object of study is the orbit closure under the action of the general linear group:

$$
\overline{\mathcal{O}_P} = \overline{\mathrm{GL}(N) \cdot P_n} \subseteq \mathbb{P}(\text{Sym}^n(\mathbb{C}^N))
$$

Standard GCT asks if $\mathrm{perm}_m \in \overline{\mathcal{O}_{\det_n}}$. We attack this by analyzing the entanglement geometry of states within this closure.

#### 2. The Invariant: $\mathsf{TNEnt}$

To avoid the triviality where the orbit closure contains the zero tensor (which has zero entanglement), we anchor our definition to a specific tensor network graph structure.

**Definition 1 (Graph-Relative Tensor Network Entropy).**
Let $\mathcal{G}_n$ be a family of graphs (e.g., planar grids or interaction graphs of algebraic circuits) with cut-set $\mathcal{C}$. For a polynomial $P$, we define:

$$
\mathsf{TNEnt}_{\mathcal{G}}(P) = \inf_{\psi \in \overline{\mathcal{O}_P}} \left( \sup_{(A:B) \in \mathcal{C}} \frac{S(\rho_A^\psi)}{|\partial A|} \right)
$$

*   **The Infimum:** Searches for the "most efficient" representation in the orbit closure.
*   **The Supremum:** Identifies the "bottleneck" cut in that representation.
*   **The Ratio:** Normalizes entanglement by the cut size (Area Law constant).

---

### II. The Three Conjectures (Original Phase 1)

The program rests on proving three specific properties of this invariant.

#### Conjecture A: The VP Area Law (The Easy Bound)

For the determinant family, there exists a graph family $\mathcal{G}_{grid}$ such that:

$$
\mathsf{TNEnt}_{\mathcal{G}}(\det_n) \leq O(1) \quad (\text{or } O(\log n))
$$

*Rationale:* The determinant can be computed by Arithmetic Branching Programs (ABPs) of polynomial size. These map directly to Matrix Product States (MPS) or Projected Entangled Pair States (PEPS) with polynomial bond dimension $D$. Since $S(\rho) \approx \log D$, the entanglement density is bounded.

#### Conjecture B: The VNP Volume Law (The Hard Bound)

For the permanent, relative to the same graph family $\mathcal{G}_{grid}$:

$$
\mathsf{TNEnt}_{\mathcal{G}}(\mathrm{perm}_n) \geq \Omega(n)
$$

*Rationale:* This is the quantum-geometric analog of standard circuit lower bounds. It asserts that any tensor network approximating the permanent must possess long-range entanglement that cannot be compressed into the boundary of a cut (Volume Law).

#### Conjecture C: Monotonicity (The Bridge)

The invariant is monotone under degeneration. If $Q$ is in the orbit closure of $P$, then:

$$
Q \in \overline{\mathrm{GL} \cdot P} \implies \mathsf{TNEnt}_{\mathcal{G}}(Q) \leq \mathsf{TNEnt}_{\mathcal{G}}(P)
$$

*Rationale:* You cannot generate "complex" volume-law entanglement from a closure of "simple" area-law states using only local linear operations and limits.

---

### III. Proof Sketch for Conjecture C (Monotonicity)

**Theorem:** If $Q \in \overline{\mathrm{GL} \cdot P}$, then $\Delta(Q) \subseteq \Delta(P)$, where $\Delta$ denotes the Moment Polytope. Consequently, "Max-Entanglement" functionals are monotone.

**Proof Sketch:**

1.  **Moment Polytopes:** The moment map $\mu: \mathbb{P}V \to \mathfrak{k}^*$ maps a tensor to the spectrum of its local marginals (reduced density matrices). The image of the orbit closure, intersected with the positive Weyl chamber, is the Moment Polytope $\Delta(P)$.
2.  **Inclusion Lemma:** A fundamental result in Geometric Invariant Theory (Brion, Knop) states that if $Q$ lies in the orbit closure of $P$, the moment polytope of $Q$ is a subset (specifically, a face or union of faces) of the moment polytope of $P$:
    $$Q \in \overline{\mathrm{GL} \cdot P} \implies \Delta(Q) \subseteq \Delta(P)$$
3.  **Entropic Functionals:** We can re-express $\mathsf{TNEnt}$ (or a closely related capacity) as a supremum of the Shannon entropy $H(x)$ over the moment polytope $\Delta(P)$. Let $\Phi(P) = \sup_{x \in \Delta(P)} H(x)$.
4.  **Monotonicity:** Since $\Delta(Q) \subseteq \Delta(P)$, the supremum over the smaller set must be less than or equal to the supremum over the larger set:
    $$\sup_{x \in \Delta(Q)} H(x) \leq \sup_{x \in \Delta(P)} H(x) \implies \Phi(Q) \leq \Phi(P)$$

**Conclusion:** If $\det_n$ degenerates to $\mathrm{perm}_n$, then $\Phi(\mathrm{perm}) \leq \Phi(\det)$.
But Conjecture A implies $\Phi(\det)$ is small (Area Law).
And Conjecture B implies $\Phi(\mathrm{perm})$ is large (Volume Law).
This yields the contradiction $\text{Large} \leq \text{Small}$, proving separation. $\blacksquare$

---

### IV. The "Silent Zero" Verification Protocol

**Protocol Name:** Zero-Knowledge Proof of Computational Supremacy (ZKP-CS)

To prove the result without dangerous disclosure, we utilize a three-phase protocol.

#### Phase 1: The Logic Commit
*   **Action:** Prover publishes $h = \text{SHA3}(M \| \pi)$.
*   **Proof:** Prover runs a ZK-SNARK for the relation: "I know $(M, \pi)$ such that $\text{SHA3}(M\|\pi) = h$ and $\text{VerifyProof}_{\text{ZFC}}(\pi) = \text{True}$."
*   **Result:** Proves mathematical existence of the solution without revealing code.

#### Phase 2: The Shadow Witness
*   **Action:** Prover commits to $C = \text{Commit}(\mathrm{Perm}(A))$ for a random $8000 \times 8000$ matrix $A$.
*   **Trusted Ceremony:** Generates a fresh modulus $N_{shadow} = p \cdot q$.
*   **Prover reveals via ZK Proof:** that $\mathrm{Perm}(A) = p$.
*   **Result:** Proves the algorithm is not just a math trick, but a computational engine capable of deriving prime factors from permanent matrices.

#### Phase 3: The Safety Cage
*   **Action:** Verifiers send 100 fresh, never-used challenge moduli $N_i$.
*   **Proof:** Prover returns ZK Proofs of Factors (Guillou-Quisquater) for all $N_i$ within a strict polynomial time budget (e.g., $< 1$ second per key).
*   **Safety:** Proofs are signed with a Designated Verifier scheme.
*   **Effect:** The Verifier is convinced. However, if the Verifier shows the transcript to a third party (e.g., The New York Times), the third party cannot trust it, because the Verifier could have forged it themselves. This prevents the proof from acting as a global destabilizing signal.

### V. Visualization

A `manim` script is provided in `scripts/visualize_capacity.py` to visualize the concept of Entropic Capacity and the separation gap.

**Requirements:**
*   `manim` (requires system dependencies: `ffmpeg`, `cairo`, `pango`)

**Usage:**
```bash
manim -pql scripts/visualize_capacity.py EntropicCapacity
```

### Advanced Visualization: "The Shape of Complexity"

A more advanced, cognitive-load-optimized visualization script is available in `scripts/shape_of_complexity.py`.
This script walks through the levels of abstraction from Order/Chaos to ABPs, MPS, and Monotonicity.

**Usage:**
```bash
manim -pql scripts/shape_of_complexity.py ShapeOfComplexity
```

### Static Visualizations

Additional static visualizations are generated in `results/`:
*   `trajectory_n3.png`: Optimization path of the Schmidt spectrum for $n=3$, showing the collapse to product states.
*   `tensor_structure_*.png`: 3D voxel plots of the Determinant and Permanent coefficient tensors.
