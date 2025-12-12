import sys
import os
import numpy as np
from scipy.optimize import minimize
import time

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.row_states import get_row_determinant_state, get_row_permanent_state
from src.group_action import apply_local_filters

def get_symmetric_projection(tensor):
    """
    Projects the tensor onto the Symmetric Subspace Sym^n(C^n).
    Since the tensor is in (C^n)^(\otimes n) (row basis),
    symmetry corresponds to invariance under permutation of THE SUBSYSTEMS (rows).
    
    P_Sym = (1/n!) sum_{sigma in S_n} sigma_op
    """
    n = tensor.ndim
    # tensor shape (n, n, ..., n)
    
    # We need to sum over all permutations of axes
    import itertools
    
    sym_tensor = np.zeros_like(tensor)
    perms = list(itertools.permutations(range(n)))
    
    for p in perms:
        sym_tensor += np.transpose(tensor, p)
        
    return sym_tensor / len(perms)

def objective_overlap(flat_params, tensor, n):
    # Unpack params
    matrices = []
    step = n * n
    for i in range(n):
        mat_flat = flat_params[i*step : (i+1)*step]
        mat = mat_flat.reshape((n, n))
        matrices.append(mat)
        
    transformed = apply_local_filters(tensor, matrices)
    
    norm = np.linalg.norm(transformed)
    if norm < 1e-6:
        return 1.0 # Penalize zero tensor (overlap 0) -> Min 1-overlap
        
    normalized = transformed / norm
    
    proj = get_symmetric_projection(normalized)
    overlap = np.linalg.norm(proj) # Since normalized, this is cos(theta)
    
    # We want to MAXIMIZE overlap, so minimize negative overlap
    return -overlap

def objective_sign(flat_params, tensor, n):
    # Unpack
    matrices = []
    step = n * n
    for i in range(n):
        mat_flat = flat_params[i*step : (i+1)*step]
        mat = mat_flat.reshape((n, n))
        matrices.append(mat)
        
    transformed = apply_local_filters(tensor, matrices)
    
    norm = np.linalg.norm(transformed)
    if norm < 1e-6:
        return 1.0 # Penalize zero
        
    # We want to check if we can make it positive.
    # Metric: Fraction of mass in negative/complex components?
    # We need to fix the phase first. The global phase is arbitrary.
    # We can rotate the whole tensor by e^{i theta} to maximize real positive part.
    # But optimizing over complex GL takes care of local phases?
    # Let's assume we want coefficients to be Real and Non-Negative.
    
    # distance to Positive Cone
    # d(T, K+) = min_{P >= 0} ||T - P||
    # If T is real, P_i = max(0, T_i).
    # Distance is || min(0, T) ||.
    
    # If T is complex, "Positive Cone" usually refers to R_+^N embedded in C^N.
    # Distance is distance to real axis + distance of real part to positive.
    
    # Let's target: Minimize sum(|Im(x)|^2) + sum(|min(0, Re(x))|^2)
    
    # Normalize
    t = transformed / norm
    
    # Try to rotate global phase to align with real axis?
    # Or let optimizer handle it (it can apply scalars).
    # But norm constraint makes scalars tricky.
    # Let's just minimize distance to K+
    
    # K+ = { v | v_i >= 0 real }
    # dist^2 = sum_i (Im(v_i)^2 + (min(0, Re(v_i)))^2)
    
    dist_sq = np.sum(np.imag(t)**2 + np.minimum(0, np.real(t))**2)
    
    return np.sqrt(dist_sq)

def run_optimization(n, task='overlap', poly_type='det', max_iter=100):
    print(f"Optimizing {task} for {poly_type} n={n}...")
    
    if poly_type == 'det':
        state = get_row_determinant_state(n)
    else:
        state = get_row_permanent_state(n)
        
    num_params = n * n * n * 2 # Complex params (treated as real for scipy?)
    # Scipy minimize L-BFGS-B handles real. 
    # Our tensors are complex. We need complex matrices.
    # Let's generate complex random, pack as real?
    # Simplification: optimize over REAL GL(n) first?
    # Perm and Det are real tensors. Maybe Real GL is enough to test local properties?
    # But Det sign problem might need Complex rotation? 
    # Let's stick to Real GL for stability first.
    
    num_params = n * n * n
    x0 = np.tile(np.eye(n).flatten(), n) + 0.1 * np.random.randn(num_params)
    
    if task == 'overlap':
        func = objective_overlap
    else:
        func = objective_sign
        
    start_time = time.time()
    
    result = minimize(
        func,
        x0,
        args=(state, n),
        method='L-BFGS-B',
        options={'maxiter': max_iter, 'disp': False}
    )
    
    end_time = time.time()
    
    val = result.fun
    if task == 'overlap':
        print(f"  Max Symmetric Overlap: {-val:.4f}")
    else:
        print(f"  Min Dist to Positive: {val:.4f}")
        
    return val

if __name__ == "__main__":
    
    print("--- Symmetric Subspace Overlap ---")
    run_optimization(3, 'overlap', 'perm')
    run_optimization(3, 'overlap', 'det')
    run_optimization(4, 'overlap', 'perm')
    run_optimization(4, 'overlap', 'det')
    
    print("\n--- Positive Cone Distance ---")
    run_optimization(3, 'sign', 'perm')
    run_optimization(3, 'sign', 'det')
    run_optimization(4, 'sign', 'perm')
    run_optimization(4, 'sign', 'det')
