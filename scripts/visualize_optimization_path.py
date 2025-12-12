import sys
import os
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.optimize import minimize

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.row_states import get_row_determinant_state, get_row_permanent_state
from src.group_action import apply_local_filters

def get_spectrum(tensor, cut_index=1):
    n = tensor.ndim
    dim_A = tensor.shape[0]**cut_index
    dim_B = tensor.shape[0]**(n-cut_index)
    mat = tensor.reshape((dim_A, dim_B))
    s = np.linalg.svd(mat, compute_uv=False)
    norm = np.linalg.norm(s)
    if norm < 1e-9: return np.zeros_like(s)
    return (s/norm)**2 # Eigenvalues of rho

def run_optimization_trace(n, poly_type='det', max_iter=50):
    print(f"Tracing optimization for {poly_type} n={n}...")
    
    if poly_type == 'det':
        initial_tensor = get_row_determinant_state(n)
    else:
        initial_tensor = get_row_permanent_state(n)
        
    path = []
    
    # Initial spectrum
    s_init = get_spectrum(initial_tensor)
    # Pad or truncate to 3 dims for visualization if needed, but for n=3, rank is at most 3.
    if len(s_init) < 3:
        s_init = np.pad(s_init, (0, 3-len(s_init)))
    path.append(s_init[:3]) 
    
    def objective(flat_params):
        matrices = []
        step = n*n
        for i in range(n):
            mat = flat_params[i*step : (i+1)*step].reshape((n,n))
            matrices.append(mat)
            
        T = apply_local_filters(initial_tensor, matrices)
        norm = np.linalg.norm(T)
        if norm < 1e-6: return 10.0
        
        # Calculate entropy
        s = get_spectrum(T)
        ent = -np.sum(s[s>1e-15] * np.log(s[s>1e-15]))
        
        # Record path (approximate, since callback is cleaner but this works)
        if len(s) < 3: s = np.pad(s, (0, 3-len(s)))
        path.append(s[:3])
        
        return ent

    x0 = np.tile(np.eye(n).flatten(), n) + 0.05 * np.random.randn(n*n*n)
    
    # We use a custom callback to record path correctly to avoid noise from line search
    real_path = []
    def callback(xk):
        matrices = []
        step = n*n
        for i in range(n):
            mat = xk[i*step : (i+1)*step].reshape((n,n))
            matrices.append(mat)
        T = apply_local_filters(initial_tensor, matrices)
        s = get_spectrum(T)
        if len(s) < 3: s = np.pad(s, (0, 3-len(s)))
        real_path.append(s[:3])

    minimize(objective, x0, method='L-BFGS-B', options={'maxiter': max_iter}, callback=callback)
    
    return np.array(real_path)

def plot_trajectories(det_path, perm_path):
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Plot Simplex Boundaries (approximate triangle)
    # v1=(1,0,0), v2=(0,1,0), v3=(0,0,1)
    corners = np.array([[1,0,0], [0,1,0], [0,0,1], [1,0,0]])
    ax.plot(corners[:,0], corners[:,1], corners[:,2], 'k--', alpha=0.3)
    
    # Plot Det Path
    ax.plot(det_path[:,0], det_path[:,1], det_path[:,2], 'b.-', label='Det Trajectory', linewidth=1, alpha=0.6)
    ax.scatter(det_path[0,0], det_path[0,1], det_path[0,2], color='blue', s=50, label='Det Start')
    ax.scatter(det_path[-1,0], det_path[-1,1], det_path[-1,2], color='blue', marker='x', s=50, label='Det End')
    
    # Plot Perm Path
    ax.plot(perm_path[:,0], perm_path[:,1], perm_path[:,2], 'r.-', label='Perm Trajectory', linewidth=1, alpha=0.6)
    ax.scatter(perm_path[0,0], perm_path[0,1], perm_path[0,2], color='red', s=50, label='Perm Start')
    ax.scatter(perm_path[-1,0], perm_path[-1,1], perm_path[-1,2], color='red', marker='x', s=50, label='Perm End')
    
    ax.set_xlabel('$\lambda_1$')
    ax.set_ylabel('$\lambda_2$')
    ax.set_zlabel('$\lambda_3$')
    ax.set_title('Optimization Trajectory in Spectrum Simplex (n=3)')
    ax.legend()
    
    # View angle
    ax.view_init(elev=30, azim=45)
    
    output = 'results/trajectory_n3.png'
    plt.savefig(output)
    print(f"Saved trajectory plot to {output}")

if __name__ == "__main__":
    n = 3
    det_path = run_optimization_trace(n, 'det')
    perm_path = run_optimization_trace(n, 'perm')
    plot_trajectories(det_path, perm_path)
