import numpy as np
import itertools
import math
from tqdm import tqdm

def get_determinant_tensor(n):
    """
    Constructs the symmetric coefficient tensor for the Determinant polynomial of degree n.
    The polynomial is Det_n(X) where X is an n x n matrix.
    The variables are x_00, x_01, ..., x_{n-1, n-1}. Total N = n^2 variables.
    The tensor has shape (N, N, ..., N) (n times).
    """
    N = n * n
    # Initialize tensor with zeros
    # Warning: For n=6, N=36, tensor size 36^6 is too big.
    # We expect n to be small (2, 3, 4, maybe 5).
    tensor_shape = tuple([N] * n)
    tensor = np.zeros(tensor_shape, dtype=np.complex128)
    
    # Iterate over all permutations
    indices = list(range(n))
    for sigma in itertools.permutations(indices):
        # Calculate sign of permutation
        sign = 1
        for i in range(n):
            for j in range(i + 1, n):
                if sigma[i] > sigma[j]:
                    sign *= -1
        
        # The monomial is product_{i=0}^{n-1} x_{i, sigma(i)}
        # We need to find the variable indices.
        # Variable x_{r, c} maps to index r*n + c.
        var_indices = [i * n + sigma[i] for i in range(n)]
        
        # Now we need to add this to the symmetric tensor.
        # We iterate over all permutations of the positions in the tensor.
        # There are n! positions for this monomial.
        # But wait, constructing the full tensor this way is O((n!)^2).
        # For n=5, 120^2 = 14400 operations. Very fast.
        
        coeff = sign / math.factorial(n)
        
        for p in itertools.permutations(var_indices):
            tensor[p] += coeff
            
    return tensor

def get_permanent_tensor(n):
    """
    Constructs the symmetric coefficient tensor for the Permanent polynomial of degree n.
    The polynomial is Perm_n(X) where X is an n x n matrix.
    The variables are x_00, x_01, ..., x_{n-1, n-1}. Total N = n^2 variables.
    The tensor has shape (N, N, ..., N) (n times).
    """
    N = n * n
    tensor_shape = tuple([N] * n)
    tensor = np.zeros(tensor_shape, dtype=np.complex128)
    
    indices = list(range(n))
    for sigma in itertools.permutations(indices):
        # Permanent has no sign
        sign = 1
        
        var_indices = [i * n + sigma[i] for i in range(n)]
        
        coeff = sign / math.factorial(n)
        
        for p in itertools.permutations(var_indices):
            tensor[p] += coeff
            
    return tensor
