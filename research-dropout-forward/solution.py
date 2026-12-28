import numpy as np
from numpy.typing import ArrayLike


def dropout_forward(x: ArrayLike, keep_mask: np.ndarray, p: float) -> np.ndarray:
    """
    x: activations (NumPy array)
    keep_mask: same shape as x, 1 where a unit is kept, 0 where it is dropped
    p: probability that a unit is dropped (0 <= p < 1)

    Returns:
        The inverted-dropout output: x * keep_mask / (1 - p).
    """
    x = np.asarray(x)
    return (x* keep_mask)/(1 - p)
