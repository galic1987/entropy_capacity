import numpy as np

def calculate_entropy(tensor, cut_index):
    """
    Calculates the bipartite entanglement entropy (Shannon entropy) of the tensor
    across the cut specified by cut_index.
    The cut separates the first `cut_index` indices from the rest.
    
    Args:
        tensor: The coefficient tensor.
        cut_index: The number of indices in the first partition (A).
        
    Returns:
        entropy: The Shannon entropy of the singular values squared.
    """
    shape = tensor.shape
    n = len(shape)
    
    if cut_index <= 0 or cut_index >= n:
        raise ValueError("cut_index must be between 1 and n-1")
    
    dim_A = np.prod(shape[:cut_index])
    dim_B = np.prod(shape[cut_index:])
    
    # Reshape to matrix
    matrix = tensor.reshape((dim_A, dim_B))
    
    # Perform SVD
    # We only need singular values
    s = np.linalg.svd(matrix, compute_uv=False)
    
    # Normalize singular values so that sum(s^2) = 1 (trace of density matrix is 1)
    # The tensor represents a state vector |psi>.
    norm = np.linalg.norm(s)
    if norm < 1e-15:
        return 0.0
    
    s_normalized = s / norm
    
    # Eigenvalues of reduced density matrix are s_normalized^2
    probs = s_normalized ** 2
    
    # Filter out zeros to avoid log(0)
    probs = probs[probs > 1e-15]
    
    # Calculate Shannon entropy: - sum p_i log(p_i)
    # Use log2 for bits
    entropy = -np.sum(probs * np.log2(probs))
    
    return entropy

def get_entropy_spectrum(tensor, indices_A, indices_B):
    """
    General function to get Schmidt spectrum for arbitrary partition.
    tensor: ndarray
    indices_A: list of ints (indices for subsystem A)
    indices_B: list of ints (indices for subsystem B)
    """
    # Transpose tensor so A is first, B is second
    all_indices = indices_A + indices_B
    tensor_transposed = np.transpose(tensor, all_indices)
    
    shape = tensor_transposed.shape
    # Correct indexing for dim_B
    # After transpose, the indices 0 to len(A)-1 correspond to A
    # The indices len(A) to len(A)+len(B)-1 correspond to B
    
    len_A = len(indices_A)
    len_B = len(indices_B)
    
    dim_A = np.prod(shape[:len_A])
    dim_B = np.prod(shape[len_A:])
    
    matrix = tensor_transposed.reshape((dim_A, dim_B))
    s = np.linalg.svd(matrix, compute_uv=False)
    
    norm = np.linalg.norm(s)
    if norm < 1e-15:
        return np.array([])
        
    s_normalized = s / norm
    probs = s_normalized ** 2
    return probs

def get_renyi_entropy(spectrum, alpha=1):
    """
    Computes Renyi entropy of a probability spectrum.
    alpha=1 -> Shannon entropy.
    alpha=0 -> Max rank (log rank).
    """
    probs = spectrum[spectrum > 1e-15]
    if len(probs) == 0:
        return 0.0
        
    if alpha == 1:
        return -np.sum(probs * np.log2(probs))
    elif alpha == 0:
        return np.log2(len(probs))
    else:
        return (1.0 / (1.0 - alpha)) * np.log2(np.sum(probs ** alpha))
