import unittest

from qrw import HADAMARD, position_probabilities, quantum_walk


class QuantumWalkTests(unittest.TestCase):
    def test_zero_steps_preserves_initial_state_and_position(self):
        self.assertEqual(quantum_walk(0, start_position=4), {4: (1 + 0j, 0j)})

    def test_one_step_hadamard_walk_is_symmetric(self):
        probabilities = position_probabilities(quantum_walk(1, coin=HADAMARD))
        self.assertAlmostEqual(probabilities[-1], 0.5)
        self.assertAlmostEqual(probabilities[1], 0.5)

    def test_two_steps_include_interference(self):
        probabilities = position_probabilities(quantum_walk(2))
        self.assertAlmostEqual(probabilities[-2], 0.25)
        self.assertAlmostEqual(probabilities[0], 0.5)
        self.assertAlmostEqual(probabilities[2], 0.25)
        self.assertAlmostEqual(sum(probabilities.values()), 1)

    def test_walk_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            quantum_walk(-1)
        with self.assertRaises(ValueError):
            quantum_walk(1, initial_coin=(1, 1))
        with self.assertRaises(ValueError):
            quantum_walk(1, coin=((1, 0), (0, 0)))


if __name__ == "__main__":
    unittest.main()
