import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    matrix = np.array(A)
    r, c = matrix.shape
    new_matrix = np.zeros((c, r))
    for i in range(r):
        for j in range(c):
            new_matrix[j][i] = matrix[i][j]
            
    return new_matrix
