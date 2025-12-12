import sys
import os
import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.row_states import get_row_determinant_state, get_row_permanent_state

def calculate_mps_rank(tensor):
    """
    Converts a tensor to MPS (Tensor Train) format via sequential SVD 
    and returns the bond dimensions (TT-ranks) for exact representation.
    
    Tensor shape: (n, n, ..., n) (n times)
    The physical dimension at each site is n.
    """
    n = tensor.ndim
    d = tensor.shape[0] # Physical dimension
    
    current_matrix = tensor
    ranks = []
    
    # We perform n-1 SVDs
    for i in range(n - 1):
        # Reshape to (rows * d, remaining_dims)
        # Initially: (d, d^{n-1})
        # Step k: (r_{k-1} * d, d^{n-k})
        
        # We need to be careful with reshaping.
        # Current matrix assumes left index is compound bond*phys.
        
        # Initial reshape: (d, d^(n-1))
        if i == 0:
            mat = current_matrix.reshape((d, d**(n-1)))
        else:
            # current_matrix is U * S * V from previous step? 
            # No, usually we keep the "rest".
            pass
            
    # Let's rewrite using the standard TT-SVD algorithm
    
    r = 1
    C = tensor # Core
    bond_dims = []
    
    for k in range(1, n):
        # Reshape C to (r * n, n^(n-k))
        # dimensions of C: (d_1, d_2, ..., d_n)
        # We want to separate the first k indices from the rest.
        # Wait, the recursive algo:
        # 1. Reshape T to (n_1, n_2...n_d)
        # 2. Reshape to (n_1, rest) -> U S V. Rank r1.
        # 3. Reshape S V to (r1 * n_2, rest) -> U S V. Rank r2.
        
        # To do this correctly without huge memory copies:
        # Actually we just want the ranks. The ranks are the ranks of the matricizations.
        # Rank r_k is rank of unfolding T_{1...k | k+1...n}
        
        # Unfolding
        dim_A = d**k
        dim_B = d**(n-k)
        
        # We can reuse the logic from entropy calculation
        # But here we want the EXACT rank (number of non-zero singular values)
        # and also maybe the "effective" rank for a given error threshold.
        
        # Unfold
        mat = tensor.reshape((dim_A, dim_B))
        
        # SVD
        s = np.linalg.svd(mat, compute_uv=False)
        
        # Exact rank
        tol = 1e-10
        rank = np.sum(s > tol)
        bond_dims.append(rank)
        
    return bond_dims

def approximate_mps_rank(tensor, error_thresholds=[1e-2, 1e-4, 1e-6]):
    """
    Calculates the bond dimension required to approximate the tensor 
    within a certain error (Frobenius norm).
    This is harder because we need to optimize the truncation.
    Approximation: TT-SVD with truncation.
    """
    # Simple TT-SVD truncation gives a quasi-optimal approximation.
    # We will just report the spectrum decay.
    
    n = tensor.ndim
    d = tensor.shape[0]
    
    # We will look at the middle cut (n//2), which is usually the bottleneck.
    k = n // 2
    dim_A = d**k
    dim_B = d**(n-k)
    mat = tensor.reshape((dim_A, dim_B))
    s = np.linalg.svd(mat, compute_uv=False)
    
    # Normalize
    s_norm = s / np.linalg.norm(s)
    
    # Calculate required rank for different errors (1 - sum(s_kept^2)) < eps^2
    results = {}
    cum_energy = np.cumsum(s_norm**2)
    total_energy = cum_energy[-1] # Should be 1.0
    
    for eps in error_thresholds:
        # We want sum(s_discarded^2) < eps^2
        # sum(s_kept^2) > 1 - eps^2
        threshold = 1.0 - eps**2
        # Find first index where cum_energy >= threshold
        idx = np.searchsorted(cum_energy, threshold)
        required_rank = idx + 1
        results[eps] = required_rank
        
    return s_norm, results

def run_experiment(max_n=5):
    print(f"Running MPS Compression Experiment for n=2 to {max_n}...")
    
    # Store max bond dimensions
    det_max_bonds = []
    perm_max_bonds = []
    
    for n in range(2, max_n + 1):
        print(f"\n--- n={n} ---")
        
        print("Generating Determinant...")
        det = get_row_determinant_state(n)
        print("Generating Permanent...")
        perm = get_row_permanent_state(n)
        
        # Exact Ranks
        print("Calculating Exact MPS Ranks...")
        det_ranks = calculate_mps_rank(det)
        perm_ranks = calculate_mps_rank(perm)
        
        print(f"Det Ranks: {det_ranks}")
        print(f"Perm Ranks: {perm_ranks}")
        
        det_max_bonds.append(max(det_ranks))
        perm_max_bonds.append(max(perm_ranks))
        
        # Spectrum Analysis (Middle Cut)
        print("Analyzing Spectrum Decay (Middle Cut)...")
        det_s, det_approx = approximate_mps_rank(det)
        perm_s, perm_approx = approximate_mps_rank(perm)
        
        print(f"Det Approx Ranks: {det_approx}")
        print(f"Perm Approx Ranks: {perm_approx}")
        
        # Plot Spectrum
        plt.figure()
        plt.semilogy(det_s, label='Det')
        plt.semilogy(perm_s, '--', label='Perm')
        plt.title(f'Schmidt Spectrum n={n} (Middle Cut)')
        plt.xlabel('Index')
        plt.ylabel('Singular Value (Normalized)')
        plt.legend()
        plt.savefig(f'results/spectrum_n{n}.png')
        plt.close()
        
    # Plot Max Bond Dimension Scaling
    plt.figure()
    ns = list(range(2, max_n + 1))
    plt.plot(ns, det_max_bonds, 'o-', label='Det')
    plt.plot(ns, perm_max_bonds, 's--', label='Perm')
    
    # Theoretical curve: Binomial(n, n/2)
    import scipy.special
    theo = [scipy.special.comb(n, n//2) for n in ns]
    plt.plot(ns, theo, 'k:', label='Binom(n, n/2)')
    
    plt.title('Max MPS Bond Dimension vs n (Row Basis)')
    plt.xlabel('n')
    plt.ylabel('Bond Dimension')
    plt.legend()
    plt.savefig('results/bond_scaling.png')
    
if __name__ == "__main__":
    run_experiment(6)
