import sys
import os
import numpy as np
import scipy.special

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.row_states import get_row_determinant_state, get_row_permanent_state

def analyze_raw_state(n, k, poly_type):
    if poly_type == 'det':
        state = get_row_determinant_state(n)
    else:
        state = get_row_permanent_state(n)
        
    # State shape (n, n, ..., n)
    # Cut: first k rows vs rest
    
    # Transpose not needed if we just reshape (n^k, n^(n-k))
    # because first k axes are already 0..k-1
    
    dim_A = n**k
    dim_B = n**(n-k)
    
    matrix = state.reshape((dim_A, dim_B))
    
    # SVD
    # We want exact rank, so we need to be careful with float precision.
    # But since coefficients are integers (-1, 0, 1), we can trust SVD for rank if we use a threshold.
    
    s = np.linalg.svd(matrix, compute_uv=False)
    
    # Count nonzero singular values
    tol = 1e-10
    rank = np.sum(s > tol)
    
    # Entropy
    norm = np.linalg.norm(s)
    s_norm = s / norm
    probs = s_norm**2
    probs = probs[probs > tol]
    entropy = -np.sum(probs * np.log(probs))
    
    # Theoretical prediction
    # Rank = Binomial(n, k)
    # Entropy = log(Rank)
    theo_rank = scipy.special.comb(n, k, exact=True)
    theo_ent = np.log(theo_rank)
    
    return rank, entropy, theo_rank, theo_ent

if __name__ == "__main__":
    print("Comparing Raw Spectra for Det vs Perm in Row Encoding\n")
    
    for n in [3, 4, 5, 6]:
        for k in range(1, n // 2 + 1):
            print(f"--- n={n}, k={k} ---")
            
            d_rank, d_ent, d_tr, d_te = analyze_raw_state(n, k, 'det')
            p_rank, p_ent, p_tr, p_te = analyze_raw_state(n, k, 'perm')
            
            print(f"Theory: Rank={d_tr}, Ent={d_te:.4f}")
            print(f"Det:    Rank={d_rank}, Ent={d_ent:.4f}")
            print(f"Perm:   Rank={p_rank}, Ent={p_ent:.4f}")
            
            if d_rank == p_rank and np.isclose(d_ent, p_ent):
                print("Result: IDENTICAL")
            else:
                print("Result: DIFFERENT")
            print("")
