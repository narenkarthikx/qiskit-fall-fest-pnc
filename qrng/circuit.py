# circuit.py
from qiskit import QuantumCircuit

def build_qrng(num_outcomes: int):
    # figure out how many qubits we need
    # need k qubits where 2^k >= num_outcomes
    k = 1
    while (1 << k) < num_outcomes:
        k += 1

    # create circuit
    qc = QuantumCircuit(k, k)

    # apply hadamard to all qubits for superposition
    for q in range(k):
        qc.h(q)

    qc.barrier()

    # measure everything
    qc.measure(range(k), range(k))

    return qc, k

