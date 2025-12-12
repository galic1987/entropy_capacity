import numpy as np

def apply_group_action(tensor, matrix):
    """
    Applies the linear transformation defined by 'matrix' to every mode of the symmetric tensor.
    If tensor has rank n and dimension N (shape N,N,...,N), and matrix is N x N.
    The result is T' = T x_1 A x_2 A ... x_n A.
    
    Args:
        tensor: np.ndarray of shape (N, N, ..., N)
        matrix: np.ndarray of shape (N, N)
        
    Returns:
        transformed_tensor: np.ndarray of the same shape.
    """
    n = tensor.ndim
    N = tensor.shape[0]
    
    if matrix.shape != (N, N):
        raise ValueError(f"Matrix shape {matrix.shape} must be ({N}, {N}) matching tensor dimension.")
    
    # We apply the matrix to each mode sequentially.
    # tensor contraction: tensordot.
    
    current_tensor = tensor
    
    for mode in range(n):
        # We want to contract the 'mode'-th index of current_tensor with the second index of matrix.
        # And the first index of matrix becomes the new 'mode'-th index.
        # tensor: (... i_mode ...)
        # matrix: (j, i_mode)
        # result: (... j ...)
        
        # np.tensordot(a, b, axes) contracts axes.
        # We contract axis 'mode' of tensor with axis 1 of matrix.
        # The new axis will be appended at the end. We need to move it back to 'mode'.
        
        current_tensor = np.tensordot(current_tensor, matrix, axes=([0], [1]))
        
        # tensordot removes the contracted axis (0) and appends the new axis at the end.
        # So the new axis is at index n-1.
        # Since we are iterating and the tensor is symmetric (initially), order technically matters if we want to keep track of indices,
        # but for a symmetric tensor contraction with the SAME matrix on all modes, the intermediate order doesn't matter 
        # as long as we hit every original "slot".
        # However, tensordot reduces rank by 1 (removes one axis) and adds rank by 1 (adds one axis).
        # The '0' axis of current_tensor corresponds to the next mode to be contracted?
        # Wait.
        # Initial: (i1, i2, ..., in)
        # Loop 0: Contract i1. tensordot(T, A, axes=([0], [1])).
        # Result indices: (i2, ..., in, j1).
        # Loop 1: We want to contract i2. Now i2 is at axis 0.
        # tensordot(T', A, axes=([0], [1])).
        # Result indices: (i3, ..., in, j1, j2).
        # ...
        # Loop n-1: Contract in.
        # Result indices: (j1, j2, ..., jn).
        
        # So simply always contracting axis 0 works perfectly!
        
    # The resulting tensor has indices (j1, j2, ..., jn) which is exactly what we want.
    # The order is preserved relative to the contraction order.
    
    return current_tensor

def apply_local_filters(tensor, filters):
    """
    Applies a list of matrices, one for each mode.
    tensor: rank n
    filters: list of n matrices. filters[i] acts on mode i.
    """
    n = tensor.ndim
    if len(filters) != n:
        raise ValueError("Must provide one filter per mode")
    
    current = tensor
    
    for i in range(n):
        matrix = filters[i]
        # Contract mode i with matrix
        # Mode i is ...
        # If we contract strictly sequentially, axes shifts are annoying.
        # But we can just use tensordot and transpose trick.
        
        # current shape: (d_0, d_1, ..., d_{n-1})
        # matrix shape: (dim_out, dim_in)
        # We want to contract current[..., i, ...] with matrix[j, i] (or i, j depending on convention)
        # Usually G |v> -> G_{ji} v_i. So contract index 1 of G with index i of T.
        
        # tensordot(T, G, axes=([i], [1]))
        # Result shape: (d_0, ..., d_{i-1}, d_{i+1}, ..., d_{n-1}, dim_out)
        # We need to move dim_out back to i.
        
        res = np.tensordot(current, matrix, axes=([i], [1]))
        
        # Indices of res: 0, ..., i-1, i+1, ..., n-1, new_i
        # Target: 0, ..., i-1, new_i, i+1, ..., n-1
        
        # Construct permutation
        perm = list(range(i)) + [n-1] + list(range(i, n-1))
        
        current = np.transpose(res, perm)
        
    return current
