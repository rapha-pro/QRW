"""A dependency-free one-dimensional coined quantum random walk."""

from math import isclose, sqrt
from typing import Mapping, Sequence

Amplitude = complex
CoinState = tuple[Amplitude, Amplitude]
WalkState = dict[int, CoinState]
CoinOperator = Sequence[Sequence[complex]]

_INV_SQRT2 = 1 / sqrt(2)
HADAMARD: tuple[tuple[float, float], tuple[float, float]] = (
    (_INV_SQRT2, _INV_SQRT2),
    (_INV_SQRT2, -_INV_SQRT2),
)


def _validated_coin(coin: CoinOperator) -> tuple[tuple[complex, complex], ...]:
    if len(coin) != 2 or any(len(row) != 2 for row in coin):
        raise ValueError("coin operator must be a 2x2 unitary matrix")

    matrix = tuple(tuple(complex(value) for value in row) for row in coin)
    for column in range(2):
        for other_column in range(2):
            inner_product = sum(
                matrix[row][column].conjugate() * matrix[row][other_column]
                for row in range(2)
            )
            expected = 1 if column == other_column else 0
            if not isclose(inner_product.real, expected, abs_tol=1e-12) or not isclose(
                inner_product.imag, 0, abs_tol=1e-12
            ):
                raise ValueError("coin operator must be a 2x2 unitary matrix")
    return matrix


def quantum_walk(
    steps: int,
    initial_coin: Sequence[complex] = (1, 0),
    coin: CoinOperator = HADAMARD,
    start_position: int = 0,
) -> WalkState:
    """Evolve a normalized coin state for ``steps`` on the integer line.

    Coin state 0 moves left and coin state 1 moves right after each coin
    operation. The returned mapping contains the two coin amplitudes at each
    reachable position.
    """
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 0:
        raise ValueError("steps must be a non-negative integer")
    if isinstance(start_position, bool) or not isinstance(start_position, int):
        raise ValueError("start_position must be an integer")
    if len(initial_coin) != 2:
        raise ValueError("initial_coin must contain two amplitudes")

    amplitudes = tuple(complex(value) for value in initial_coin)
    norm = sum(abs(value) ** 2 for value in amplitudes)
    if not isclose(norm, 1, rel_tol=1e-12, abs_tol=1e-12):
        raise ValueError("initial_coin must be normalized")

    matrix = _validated_coin(coin)
    state: WalkState = {start_position: amplitudes}
    for _ in range(steps):
        next_state: WalkState = {}
        for position, (coin_0, coin_1) in state.items():
            rotated_0 = matrix[0][0] * coin_0 + matrix[0][1] * coin_1
            rotated_1 = matrix[1][0] * coin_0 + matrix[1][1] * coin_1

            left = next_state.get(position - 1, (0j, 0j))
            next_state[position - 1] = (left[0] + rotated_0, left[1])
            right = next_state.get(position + 1, (0j, 0j))
            next_state[position + 1] = (right[0], right[1] + rotated_1)
        state = next_state
    return state


def position_probabilities(state: Mapping[int, CoinState]) -> dict[int, float]:
    """Return the probability at each position from a walk amplitude state."""
    return {
        position: abs(coin_0) ** 2 + abs(coin_1) ** 2
        for position, (coin_0, coin_1) in state.items()
    }
