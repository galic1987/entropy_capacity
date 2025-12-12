import sys
import os
import numpy as np
import scipy.special

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.row_states import get_row_determinant_state, get_row_permanent_state

def get_entropy(state, cut_rows, n):
    """
    Calculates entropy of the subsystem defined by cut_rows.
    state: tensor of shape (n, n, ..., n)
    cut_rows: list/tuple of row indices (0-based) to keep in subsystem A.
    """
    k = len(cut_rows)
    all_rows = set(range(n))
    keep_set = set(cut_rows)
    trace_set = all_rows - keep_set
    
    # Permute to put kept rows first
    perm = list(cut_rows) + list(trace_set)
    transposed = np.transpose(state, perm)
    
    # Reshape to (n^k, n^(n-k))
    dim_A = n**k
    dim_B = n**(n-k)
    matrix = transposed.reshape((dim_A, dim_B))
    
    # SVD
    s = np.linalg.svd(matrix, compute_uv=False)
    
    # Normalize and compute entropy
    norm = np.linalg.norm(s)
    if norm < 1e-9:
        return 0.0
    
    s = s / norm
    probs = s**2
    probs = probs[probs > 1e-15]
    return -np.sum(probs * np.log(probs))

def analyze_mutual_info(n):
    print(f"--- Analyzing Mutual Information for n={n} ---")
    
    det_state = get_row_determinant_state(n)
    perm_state = get_row_permanent_state(n)
    
    # Define regions
    # R1 = Row 0
    # R2 = Row 1
    # R12 = Rows {0, 1}
    
    R1 = [0]
    R2 = [1]
    R12 = [0, 1]
    
    def calc_mi(state):
        s1 = get_entropy(state, R1, n)
        s2 = get_entropy(state, R2, n)
        s12 = get_entropy(state, R12, n)
        return s1 + s2 - s12, s1, s2, s12
    
    d_mi, d1, d2, d12 = calc_mi(det_state)
    p_mi, p1, p2, p12 = calc_mi(perm_state)
    
    # Theory: S_k = log binom(n, k)
    t1 = np.log(scipy.special.comb(n, 1))
    t2 = np.log(scipy.special.comb(n, 1))
    t12 = np.log(scipy.special.comb(n, 2))
    t_mi = t1 + t2 - t12
    
    print(f"Theory MI: {t_mi:.4f}")
    print(f"Det MI:    {d_mi:.4f} (S1={d1:.4f}, S2={d2:.4f}, S12={d12:.4f})")
    print(f"Perm MI:   {p_mi:.4f} (S1={p1:.4f}, S2={p2:.4f}, S12={p12:.4f})")
    
    if np.isclose(d_mi, p_mi):
        print("Result: IDENTICAL")
    else:
        print("Result: DIFFERENT")
    print("")

if __name__ == "__main__":
    for n in [3, 4, 5, 6]:
        analyze_mutual_info(n)
