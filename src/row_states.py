import numpy as np
import itertools

def get_row_determinant_state(n):
    """
    Constructs the state |Det_n> in (C^n)^(\otimes n) corresponding to the row partition.
    Basis: |c_1, c_2, ..., c_n> where c_i is the column index chosen by row i.
    Coefficient is sgn(sigma) if c_i = sigma(i), else 0 (if columns not distinct).
    
    Shape: (n, n, ..., n) (n times).
    """
    shape = tuple([n] * n)
    tensor = np.zeros(shape, dtype=np.complex128)
    
    indices = list(range(n))
    for sigma in itertools.permutations(indices):
        # Calculate sign
        sign = 1
        for i in range(n):
            for j in range(i + 1, n):
                if sigma[i] > sigma[j]:
                    sign *= -1
        
        # The state is |sigma(0), sigma(1), ..., sigma(n-1)>
        # Indices in tensor correspond to column choices for row 0, row 1, ...
        idx = tuple(sigma)
        tensor[idx] = sign
        
    return tensor

def get_row_permanent_state(n):
    """
    Constructs the state |Perm_n> in (C^n)^(\otimes n).
    Coefficient is +1 for all permutations.
    """
    shape = tuple([n] * n)
    tensor = np.zeros(shape, dtype=np.complex128)
    
    indices = list(range(n))
    for sigma in itertools.permutations(indices):
        idx = tuple(sigma)
        tensor[idx] = 1.0
        
    return tensor
