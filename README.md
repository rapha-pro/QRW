# QRW

A small, dependency-free implementation of a one-dimensional discrete-time
coined quantum random walk, suitable for experimenting with the ideas behind
the COMP 4114 course.

The walk has a two-state coin and a position on the integer line. Each step
first applies a 2 × 2 unitary coin operator, then moves coin state `0` one
position left and coin state `1` one position right. Amplitudes at the same
position and coin state are added, so the resulting probabilities include
quantum interference.

## Usage

```python
from qrw import HADAMARD, position_probabilities, quantum_walk

state = quantum_walk(steps=10, coin=HADAMARD)
probabilities = position_probabilities(state)

print(probabilities)
```

`quantum_walk` returns a mapping from positions to pairs of complex coin
amplitudes `(coin_0, coin_1)`. The defaults are the Hadamard coin, initial coin
state `|0⟩`, and starting position `0`. To use another initial state, pass a
normalized pair of amplitudes as `initial_coin`; custom coin operators must be
unitary 2 × 2 matrices. `position_probabilities` sums the squared magnitudes of
the two coin amplitudes at each position.

Run the tests with:

```sh
python -m unittest
```
