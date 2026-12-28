import numpy as np
from numpy.typing import ArrayLike


def dropout_expectation(x: ArrayLike, p: float, n_samples: int, rng: np.random.Generator) -> np.ndarray:
    """
    x: activations (NumPy array)
    p: drop probability (0 <= p < 1)
    n_samples: number of independent dropout masks to average over
    rng: a NumPy Generator used to draw the masks

    Returns:
        The mean of the inverted-dropout outputs over `n_samples` masks.
        As n_samples grows, this approaches x.
    """
    x = np.asarray(x, dtype=float)
    ans  = list()
    
    for _ in range(n_samples):
        mask = rng.random(x.shape) >= p
        ans.append((x*mask)/(1-p))

    return np.mean(ans, axis = 0)
