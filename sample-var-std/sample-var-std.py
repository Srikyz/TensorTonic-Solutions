import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    arr = np.asarray(x, dtype=float)

    if arr.size < 2:
        raise ValueError("At least two values are required for sample variance.")

    variance = np.var(arr, ddof=1)

    return {
        "variance": float(variance),
        "standard_deviation": float(np.sqrt(variance)),
    }