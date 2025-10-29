print("🧪 Simple Qiskit 2.2.2 Test")
print("===========================")

# Test basic imports
try:
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import SparsePauliOp
    from qiskit.circuit.library import TwoLocal
    from qiskit_aer import Aer
    print("✅ Basic imports successful")
except ImportError as e:
    print(f"❌ Basic imports failed: {e}")
    exit(1)

# Test algorithms
try:
    from qiskit_algorithms import VQE
    from qiskit_algorithms.optimizers import COBYLA
    print("✅ Algorithm imports successful")
except ImportError as e:
    print(f"❌ Algorithm imports failed: {e}")
    exit(1)

# Test primitives
try:
    from qiskit.primitives import StatevectorEstimator as Estimator
    print("✅ StatevectorEstimator available")
except ImportError:
    try:
        from qiskit.primitives import Estimator
        print("✅ Base Estimator available")
    except ImportError as e:
        print(f"❌ Estimator not available: {e}")
        exit(1)

# Test basic functionality
try:
    # Create circuit
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    print("✅ Circuit creation works")
    
    # Create Hamiltonian
    ham = SparsePauliOp.from_list([("II", -1.0), ("ZZ", 0.5)])
    print("✅ Hamiltonian creation works")
    
    # Create ansatz
    ansatz = TwoLocal(2, 'ry', 'cx', reps=1)
    print("✅ Ansatz creation works")
    
    # Test backend
    backend = Aer.get_backend('statevector_simulator')
    print("✅ Aer backend works")
    
    print("\n🎉 All tests passed! Qiskit 2.2.2 is working correctly.")
    
except Exception as e:
    print(f"❌ Functionality test failed: {e}")
    exit(1)
