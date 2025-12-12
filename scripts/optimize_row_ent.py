import sys
import os
import numpy as np
from scipy.optimize import minimize
import itertools
import time

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.row_states import get_row_determinant_state, get_row_permanent_state
from src.group_action import apply_local_filters

def get_all_cuts(n, k):
    """Returns list of all subsets of size k."""
    return list(itertools.combinations(range(n), k))

def calculate_max_block_entropy(tensor, cuts):
    """
    Calculates the maximum entropy over the given cuts.
    """
    max_ent = -1.0
    
    # Tensor shape (n, n, ..., n)
    n_dim = tensor.ndim
    all_indices = set(range(n_dim))
    
    for cut in cuts:
        cut_set = set(cut)
        rest_set = all_indices - cut_set
        
        # Transpose tensor to put cut indices first
        perm = list(cut) + list(rest_set)
        
        transposed = np.transpose(tensor, perm)
        
        # Reshape
        dim_A = tensor.shape[0] ** len(cut)
        dim_B = tensor.shape[0] ** len(rest_set)
        
        matrix = transposed.reshape((dim_A, dim_B))
        
        # SVD
        s = np.linalg.svd(matrix, compute_uv=False)
        
        norm = np.linalg.norm(s)
        if norm < 1e-9:
            ent = 0.0
        else:
            s = s / norm
            probs = s**2
            probs = probs[probs > 1e-15]
            ent = -np.sum(probs * np.log(probs))
            
        if ent > max_ent:
            max_ent = ent
            
    return max_ent

def objective_function(flat_params, tensor, n, cuts):
    # Unpack params: n matrices of size n*n
    matrices = []
    step = n * n
    for i in range(n):
        mat_flat = flat_params[i*step : (i+1)*step]
        mat = mat_flat.reshape((n, n))
        matrices.append(mat)
        
    transformed = apply_local_filters(tensor, matrices)
    
    # Check norm
    norm = np.linalg.norm(transformed)
    if norm < 1e-6:
        return 10.0 + (1.0 - norm)**2
        
    max_ent = calculate_max_block_entropy(transformed, cuts)
    
    # Normalize by block size k
    k = len(cuts[0])
    return max_ent / k

def run_optimization(n, k, poly_type='det', max_iter=100):
    print(f"Optimizing {poly_type} for n={n}, k={k}...")
    
    if poly_type == 'det':
        state = get_row_determinant_state(n)
    else:
        state = get_row_permanent_state(n)
        
    cuts = get_all_cuts(n, k)
    
    # Initial entropy
    cuts_ent = calculate_max_block_entropy(state, cuts) / k
    print(f"  Initial Max Entropy/Row: {cuts_ent:.4f}")
    
    # Params
    num_params = n * n * n
    x0 = np.tile(np.eye(n).flatten(), n)
    
    # Add noise
    x0 += 0.1 * np.random.randn(num_params)
    
    start_time = time.time()
    
    result = minimize(
        objective_function,
        x0,
        args=(state, n, cuts),
        method='L-BFGS-B',
        options={'maxiter': max_iter, 'disp': False}
    )
    
    end_time = time.time()
    
    print(f"  Final Max Entropy/Row: {result.fun:.4f}")
    print(f"  Time: {end_time - start_time:.2f}s")
    
    return result.fun

if __name__ == "__main__":
    # n=3, k=1
    run_optimization(3, 1, 'det', max_iter=100)
    run_optimization(3, 1, 'perm', max_iter=100)
    
    # n=4, k=2
    run_optimization(4, 2, 'det', max_iter=100)
    run_optimization(4, 2, 'perm', max_iter=100)
