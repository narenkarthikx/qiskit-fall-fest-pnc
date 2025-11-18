# demo.py - testing the quantum random number generator

from qrng.runner import run_qrng
from qrng.circuit import build_qrng

def main():
    print("Quantum Random Number Generator Demo")
    print("=" * 50)
    
    # Test 1: basic random number
    print("\nGenerating a random number (0-7):")
    num = run_qrng(num_outcomes=8, shots=1)
    print(f"Result: {num}")
    
    # Test 2: multiple numbers
    print("\nGenerating 10 random numbers:")
    results = []
    for i in range(10):
        num = run_qrng(num_outcomes=8, shots=1)
        results.append(num)
        print(f"{i+1}. {num}")
    
    # Test 3: different ranges
    print("\nTrying different ranges:")
    print(f"4 outcomes (0-3): {run_qrng(num_outcomes=4, shots=1)}")
    print(f"8 outcomes (0-7): {run_qrng(num_outcomes=8, shots=1)}")
    print(f"16 outcomes (0-15): {run_qrng(num_outcomes=16, shots=1)}")
    
    # Show the circuit
    print("\nQuantum Circuit (3 qubits):")
    qc, num_qubits = build_qrng(num_outcomes=8)
    print(qc.draw(output='text'))
    
    print("\nDone!")

if __name__ == "__main__":
    main()
