import sys
import os
import numpy as np
import matplotlib.pyplot as plt

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.polynomials import get_determinant_tensor, get_permanent_tensor
from src.entropy import calculate_entropy

def run_simulation(max_n=4):
    results = {
        'n': [],
        'det_entropy': [],
        'perm_entropy': []
    }
    
    print(f"Running simulation for n = 2 to {max_n}...")
    
    for n in range(2, max_n + 1):
        print(f"\nProcessing n = {n} (N={n*n} variables)...")
        
        # Calculate cut index (middle cut)
        cut = n // 2
        
        print(f"  Generating Determinant tensor...")
        det_tensor = get_determinant_tensor(n)
        print(f"  Calculating Entropy (cut={cut})...")
        det_ent = calculate_entropy(det_tensor, cut)
        print(f"  Result: {det_ent:.4f}")
        
        print(f"  Generating Permanent tensor...")
        perm_tensor = get_permanent_tensor(n)
        print(f"  Calculating Entropy (cut={cut})...")
        perm_ent = calculate_entropy(perm_tensor, cut)
        print(f"  Result: {perm_ent:.4f}")
        
        results['n'].append(n)
        results['det_entropy'].append(det_ent)
        results['perm_entropy'].append(perm_ent)
        
    return results

def plot_results(results):
    n_values = results['n']
    det_values = results['det_entropy']
    perm_values = results['perm_entropy']
    
    plt.figure(figsize=(10, 6))
    plt.plot(n_values, det_values, 'o-', label='Determinant', linewidth=2)
    plt.plot(n_values, perm_values, 's--', label='Permanent', linewidth=2)
    
    plt.xlabel('Degree n')
    plt.ylabel('Entanglement Entropy (Nats)')
    plt.title('Entanglement Entropy: Determinant vs Permanent')
    plt.legend()
    plt.grid(True)
    plt.xticks(n_values)
    
    # Save plot
    output_path = 'results/entropy_scaling.png'
    plt.savefig(output_path)
    print(f"\nPlot saved to {output_path}")

if __name__ == "__main__":
    # We can probably go up to n=5 if we have enough memory.
    # n=5 -> tensor size 25^5 = 9.7M elements (complex128) -> ~150MB.
    # Reshaping to (25^2, 25^3) = (625, 15625) matrix for SVD.
    # SVD of 625x15625 is fast.
    
    max_n = 5
    results = run_simulation(max_n)
    plot_results(results)
    
    # Verification of conjectures
    print("\n--- Verification ---")
    print("Conjecture A (Area Law for Det): Entropy should be low/constant.")
    print("Conjecture B (Volume Law for Perm): Entropy should grow linearly with n.")
    
    print("\nScaling Analysis:")
    with open('results/scaling.txt', 'w') as f:
        f.write("n,det_entropy,perm_entropy\n")
        for i in range(len(results['n'])):
            n = results['n'][i]
            d_ent = results['det_entropy'][i]
            p_ent = results['perm_entropy'][i]
            print(f"n={n}: S(Det)={d_ent:.4f}, S(Perm)={p_ent:.4f}")
            f.write(f"{n},{d_ent},{p_ent}\n")
