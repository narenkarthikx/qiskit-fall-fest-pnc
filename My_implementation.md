# Implementation Notes

## What I Built

A quantum random number generator using Qiskit. It creates a quantum circuit with Hadamard gates to generate random numbers.

## Requirements

- Create quantum circuit for random numbers
- Use Hadamard gates for superposition
- Map measurements to numbers
- Make it configurable

## Project Structure

```
qrng/
├── circuit.py          # builds the quantum circuit
├── runner.py           # runs the circuit and gets results
demo.py                 # example usage
requirements.txt
```

## How It Works

The circuit builder figures out how many qubits are needed based on the number of outcomes you want. Then it applies Hadamard gates to each qubit to create superposition, and measures them.

For example, if you want 8 outcomes, you need 3 qubits (since 2^3 = 8).
The runner just takes the circuit, runs it on a simulator, and converts the measurement results into actual numbers.

## Usage
```python
from qrng.runner import run_qrng

result = run_qrng(num_outcomes=8, shots=100)
print("Random number:", result)
```

Run the demo to see it work:
```bash
python demo.py
```

## Notes

- Used Qiskit Aer simulator
- Hadamard gates create equal superposition
- Measurement gives random result
- Works for any number of outcomes

## Issues I ran into

- Had to figure out how to handle non-power-of-2 outcomes
- Needed to filter invalid results
- Took a while to get the circuit visualization working
