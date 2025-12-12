import sys
import os
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.row_states import get_row_determinant_state, get_row_permanent_state

def plot_tensor_structure(tensor, title, filename):
    n = tensor.ndim
    if n != 3:
        print("Only n=3 supported for 3D visualization")
        return

    # Coordinates
    x, y, z = np.indices(tensor.shape)
    
    # Values
    values = np.abs(tensor)
    
    # Threshold for plotting
    mask = values > 0.01
    
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Scatter plot
    # Color by value
    img = ax.scatter(x[mask], y[mask], z[mask], c=values[mask], cmap='viridis', s=100, alpha=0.8)
    
    ax.set_xlabel('Index 1')
    ax.set_ylabel('Index 2')
    ax.set_zlabel('Index 3')
    ax.set_title(title)
    
    # Set limits
    ax.set_xticks(range(tensor.shape[0]))
    ax.set_yticks(range(tensor.shape[1]))
    ax.set_zticks(range(tensor.shape[2]))
    
    fig.colorbar(img, ax=ax, label='Magnitude')
    
    plt.savefig(filename)
    print(f"Saved tensor structure to {filename}")

if __name__ == "__main__":
    n = 3
    det = get_row_determinant_state(n)
    perm = get_row_permanent_state(n)
    
    plot_tensor_structure(det, 'Determinant (n=3) Row Coefficients', 'results/tensor_structure_det_n3.png')
    plot_tensor_structure(perm, 'Permanent (n=3) Row Coefficients', 'results/tensor_structure_perm_n3.png')
    
    # Create a "degenerate" state (Monomial)
    mono = np.zeros_like(det)
    mono[0,1,2] = 1.0
    plot_tensor_structure(mono, 'Optimized State (Monomial)', 'results/tensor_structure_optimized.png')
