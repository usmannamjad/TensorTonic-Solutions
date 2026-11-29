import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    # Write code here
    points = np.array(points)
    if points.ndim == 1:
        points_h = np.append(points, 1)
        result = T @ points_h                  
        return result[:3] 
    else:
        
        ones = np.ones((points.shape[0], 1))
        points_homo = np.hstack([points, ones])
        result = T @ points_homo.T  
        return result[:3].T 