import sys
import os
import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.row_states import get_row_determinant_state, get_row_permanent_state

def sample_spectrum(n, k_cut, num_samples=1000):
    print(f"Generating states for n={n}...")
    det_state = get_row_determinant_state(n)
    perm_state = get_row_permanent_state(n)
    
    dim_A = n**k_cut
    dim_B = n**(n - k_cut)
    
    det_samples = []
    perm_samples = []
    
    print(f"Sampling {num_samples} points...")
    for _ in tqdm(range(num_samples)):
        filters = []
        for _ in range(n):
            A = np.random.randn(n, n) + 1j * np.random.randn(n, n)
            filters.append(A)
            
        curr_det = det_state
        curr_perm = perm_state
        
        for i in range(n):
            G = filters[i]
            # Apply G to mode i
            res_det = np.tensordot(curr_det, G, axes=([i], [1]))
            res_perm = np.tensordot(curr_perm, G, axes=([i], [1]))
            
            # Transpose back
            # Indices: 0...i-1, i+1...n-1, new_i
            # Order to: 0...i-1, new_i, i+1...n-1
            perm_order = list(range(i)) + [n-1] + list(range(i, n-1))
            
            curr_det = np.transpose(res_det, perm_order)
            curr_perm = np.transpose(res_perm, perm_order)

        # Compute Reduced Density Matrix Eigenvalues
        mat_det = curr_det.reshape((dim_A, dim_B))
        mat_perm = curr_perm.reshape((dim_A, dim_B))
        
        s_det = np.linalg.svd(mat_det, compute_uv=False)
        s_perm = np.linalg.svd(mat_perm, compute_uv=False)
        
        norm_det = np.linalg.norm(s_det)
        if norm_det > 1e-9:
            s_det = (s_det / norm_det)**2
        else:
            s_det = np.zeros_like(s_det)
            
        norm_perm = np.linalg.norm(s_perm)
        if norm_perm > 1e-9:
            s_perm = (s_perm / norm_perm)**2
        else:
            s_perm = np.zeros_like(s_perm)
            
        det_samples.append(s_det)
        perm_samples.append(s_perm)
        
    return np.array(det_samples), np.array(perm_samples)

def visualize_spectra(det_samples, perm_samples, n, k_cut):
    dim = det_samples.shape[1]
    
    plt.figure(figsize=(10, 8))
    
    if dim == 2:
        plt.hist(det_samples[:, 0], bins=50, alpha=0.5, label='Det', density=True)
        plt.hist(perm_samples[:, 0], bins=50, alpha=0.5, label='Perm', density=True)
        plt.xlabel('Largest Eigenvalue')
        plt.title(f'Spectrum Distribution n={n}, cut={k_cut}')
        
    elif dim >= 3:
        # Plot first 2 eigenvalues
        plt.scatter(det_samples[:, 0], det_samples[:, 1], s=5, alpha=0.5, label='Det', c='blue')
        plt.scatter(perm_samples[:, 0], perm_samples[:, 1], s=5, alpha=0.5, label='Perm', c='red')
        plt.xlabel('$\lambda_1$')
        plt.ylabel('$\lambda_2$')
        plt.title(f'Moment Polytope Projection (n={n}, cut={k_cut})')
        
    plt.legend()
    plt.grid(True, alpha=0.3)
    output_path = f'results/polytope_n{n}_k{k_cut}.png'
    plt.savefig(output_path)
    print(f"Plot saved to {output_path}")

if __name__ == "__main__":
    
    # Run for n=3, k=1
    n = 3
    k = 1
    d, p = sample_spectrum(n, k, num_samples=500)
    visualize_spectra(d, p, n, k)
    
    # Run for n=4, k=2
    n = 4
    k = 2
    d, p = sample_spectrum(n, k, num_samples=500)
    visualize_spectra(d, p, n, k)
    
    # Run for n=4, k=1
    n = 4
    k = 1
    d, p = sample_spectrum(n, k, num_samples=500)
    visualize_spectra(d, p, n, k)
    
    # Run for n=5, k=2
    n = 5
    k = 2
    d, p = sample_spectrum(n, k, num_samples=500)
    visualize_spectra(d, p, n, k)
