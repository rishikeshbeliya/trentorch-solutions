import numpy as np
from numpy.typing import ArrayLike


def dropout_backward(grad_out: ArrayLike, keep_mask: np.ndarray, p: float) -> np.ndarray:
    """
    grad_out: gradient of the loss with respect to the dropout output
        keep_mask: the same 0/1 mask used in the forward pass
        p: the drop probability used in the forward pass

        Returns:
            The gradient with respect to the dropout input.
    """
    return (np.asarray(grad_out, dtype = float) * keep_mask) / (1-p)
