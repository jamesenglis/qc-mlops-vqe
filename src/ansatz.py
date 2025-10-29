from qiskit import QuantumCircuit
from qiskit.circuit.library import TwoLocal
from qiskit.quantum_info import SparsePauliOp

def create_simple_ansatz(num_qubits=2):
    """Create a simple parameterized quantum circuit"""
    # Use non-deprecated parameter names
    ansatz = TwoLocal(num_qubits, rotation_blocks='ry', entanglement_blocks='cx',
                     entanglement='linear', reps=1)
    return ansatz

def get_h2_hamiltonian():
    """Get H2 Hamiltonian"""
    return SparsePauliOp.from_list([
        ("II", -1.052373),
        ("IZ", 0.397937),
        ("ZI", -0.397937),
        ("ZZ", -0.011280),
        ("XX", 0.180931)
    ])

if __name__ == "__main__":
    # Test the function
    ansatz = create_simple_ansatz(2)
    print("✅ Circuit created successfully!")
    print(f"📊 Number of parameters: {ansatz.num_parameters}")
    print(f"🔮 Circuit diagram:")
    print(ansatz.draw())
