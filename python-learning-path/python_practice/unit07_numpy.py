"""07 · Arrays, indexing, masks, broadcasting and matrix operations."""

import numpy as np


def standardise_columns(values):
    """Standardise a finite 2-D array using population std (ddof=0).

    A constant column becomes zeros instead of causing division by zero.
    """
    data = np.asarray(values, dtype=float)
    if data.ndim != 2 or data.size == 0 or not np.isfinite(data).all():
        raise ValueError("Use a nonempty finite 2-D array")
    means = data.mean(axis=0)
    std = data.std(axis=0, ddof=0)
    safe_std = np.where(std == 0, 1, std)
    return (data - means) / safe_std


def array_examples():
    data = np.arange(1, 13, dtype=float).reshape(3, 4)
    return {
        "matrix": data,
        "first_row": data[0, :],
        "last_column": data[:, -1],
        "above_six": data[data > 6],
        "column_means": data.mean(axis=0),
        "row_sums": data.sum(axis=1),
        "transpose": data.T,
        "matrix_product": data @ data.T,
        "standardised": standardise_columns(data),
    }


def main():
    for name, value in array_examples().items():
        print(f"\n{name}:\n{value}")
    # A local generator makes the example repeatable without changing global RNG state.
    rng = np.random.default_rng(42)
    print("\nSeeded samples:", rng.normal(0, 1, 5))


if __name__ == "__main__":
    main()
