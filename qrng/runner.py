# runner.py
from qiskit_aer import AerSimulator
from qiskit import transpile
import random

from qrng.circuit import build_qrng

def run_qrng(num_outcomes: int, shots: int = 1, visualize: bool = False):
    # build the circuit
    qc, k = build_qrng(num_outcomes)

    # run on simulator
    simulator = AerSimulator()
    compiled_circuit = transpile(qc, simulator)

    result = simulator.run(compiled_circuit, shots=shots).result()
    counts = result.get_counts()

    # convert bitstrings to integers
    outcomes = [int(bitstring, 2) for bitstring in counts.keys()]

    # filter to valid range
    valid_outcomes = [o for o in outcomes if o < num_outcomes]

    # return random choice
    return random.choice(valid_outcomes)
