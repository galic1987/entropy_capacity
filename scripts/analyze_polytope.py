import numpy as np
import os
import glob

# Load data if I saved it? 
# I didn't save the raw data in the script, only plotted it.
# I should have saved the stats.
# I will rerun a quick analysis script that imports the sampling function and prints stats.

import sys
sys.path.append(os.getcwd())
from scripts.sample_row_polytope import sample_spectrum

def analyze_samples(n, k, samples=500):
    d, p = sample_spectrum(n, k, num_samples=samples)
    
    # Calculate Max Entropy
    # Entropy = - sum p log p
    def ent(spectra):
        # spectra is (N, dim)
        # Avoid log(0)
        s = spectra + 1e-15
        return -np.sum(s * np.log(s), axis=1)
        
    d_ent = ent(d)
    p_ent = ent(p)
    
    print(f"\n--- n={n}, k={k} ---")
    print(f"Det Max Ent: {np.max(d_ent):.4f}")
    print(f"Perm Max Ent: {np.max(p_ent):.4f}")
    print(f"Det Min Ent: {np.min(d_ent):.4f}")
    print(f"Perm Min Ent: {np.min(p_ent):.4f}")
    
    # Check polytope volume/coverage?
    # Simple check: do the means differ?
    print(f"Det Mean Spectrum: {np.mean(d, axis=0)}")
    print(f"Perm Mean Spectrum: {np.mean(p, axis=0)}")

if __name__ == "__main__":
    analyze_samples(3, 1)
    analyze_samples(4, 2)
    analyze_samples(4, 1)
    analyze_samples(5, 2)
