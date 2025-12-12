import sys
import os
import numpy as np
from scipy.optimize import minimize
import time

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.polynomials import get_determinant_tensor, get_permanent_tensor
from src.entropy import calculate_entropy
from src.group_action import apply_group_action

def objective_function(flat_matrix, tensor, cut_index, N):
    matrix = flat_matrix.reshape((N, N))
    transformed_tensor = apply_group_action(tensor, matrix)
    
    # Check norm
    norm = np.linalg.norm(transformed_tensor)
    if norm < 1e-6:
        # Penalize zero tensor heavily
        return 10.0 + (1.0 - norm)**2
        
    # Calculate entropy
    ent = calculate_entropy(transformed_tensor, cut_index)
    
    # Optional: Regularize the matrix to keep it close to unitary or SL(N)
    # But strictly speaking, we just want to avoid 0.
    # Entropy is scale invariant.
    # But if the optimizer drives it to 0, it exploits the "return 0.0" check.
    
    return ent

def run_optimization(n, poly_type='det', max_iter=100):
    print(f"Optimizing {poly_type} for n={n} (N={n*n})...")
    
    if poly_type == 'det':
        initial_tensor = get_determinant_tensor(n)
    else:
        initial_tensor = get_permanent_tensor(n)
        
    N = n * n
    cut = n // 2
    
    best_entropy = float('inf')
    
    # We constrain the determinant of the matrix to be 1 to avoid scaling issues?
    # Or just start with Identity and let it roam, trusting the penalty.
    
    # Let's try 3 restarts
    for i in range(3):
        noise_scale = 0.1 * (i + 1)
        initial_matrix = np.eye(N) + noise_scale * np.random.randn(N, N)
        x0 = initial_matrix.flatten()
        
        start_time = time.time()
        
        # Using L-BFGS-B
        result = minimize(
            objective_function, 
            x0, 
            args=(initial_tensor, cut, N),
            method='L-BFGS-B',
            options={'maxiter': max_iter, 'disp': False}
        )
        
        end_time = time.time()
        
        # Recalculate entropy properly to verify
        final_matrix = result.x.reshape((N, N))
        final_tensor = apply_group_action(initial_tensor, final_matrix)
        final_norm = np.linalg.norm(final_tensor)
        
        if final_norm > 1e-6:
            final_ent = calculate_entropy(final_tensor, cut)
            print(f"  Run {i+1}: Time={end_time - start_time:.2f}s, Entropy={final_ent:.4f}, Norm={final_norm:.2e}")
            if final_ent < best_entropy:
                best_entropy = final_ent
        else:
            print(f"  Run {i+1}: Converged to Zero Tensor (Norm={final_norm:.2e})")

    return best_entropy

if __name__ == "__main__":
    
    results = {}
    
    # n=2
    print("\n--- Testing n=2 ---")
    results['det_2'] = run_optimization(2, 'det', max_iter=50)
    results['perm_2'] = run_optimization(2, 'perm', max_iter=50)
    
    # n=3
    print("\n--- Testing n=3 ---")
    results['det_3'] = run_optimization(3, 'det', max_iter=100)
    results['perm_3'] = run_optimization(3, 'perm', max_iter=100)
    
    print("\n=== FINAL SUMMARY ===")
    print(f"n=2: Det={results['det_2']:.4f}, Perm={results['perm_2']:.4f}")
    print(f"n=3: Det={results['det_3']:.4f}, Perm={results['perm_3']:.4f}")
