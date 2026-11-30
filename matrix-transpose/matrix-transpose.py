import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    matrix = np.array(A)
    r, c = matrix.shape
    new_matrix = np.zeros((c, r), dtype=matrix.dtype)
    i,j = np.meshgrid(np.arange(r), np.arange(c))
    new_matrix[j, i] = matrix[i, j]
    
            
    return new_matrix
