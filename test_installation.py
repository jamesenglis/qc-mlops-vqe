try:
    import qiskit
    from qiskit import QuantumCircuit
    import pennylane as qml
    import numpy as np
    print("✓ All imports successful!")
    
    # Test basic quantum circuit
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    print("✓ Quantum circuit creation works!")
    print(f"Qiskit version: {qiskit.__version__}")
    print(f"PennyLane version: {qml.__version__}")
    print(f"NumPy version: {np.__version__}")
    
except ImportError as e:
    print(f"✗ Import error: {e}")
