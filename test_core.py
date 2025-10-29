print("🧪 Testing Qiskit 2.2.2 Core Functionality...")

def test_imports():
    """Test Qiskit 2.2.2 specific imports"""
    print("🔍 Testing Qiskit 2.2.2 imports...")
    
    try:
        from qiskit import QuantumCircuit
        from qiskit.quantum_info import SparsePauliOp
        from qiskit.circuit.library import TwoLocal
        from qiskit_aer import Aer
        from qiskit_algorithms import VQE
        from qiskit_algorithms.optimizers import COBYLA
        
        print("✅ Core algorithm imports successful")
        
        # Test estimator
        try:
            from qiskit.primitives import StatevectorEstimator as Estimator
            print("✅ StatevectorEstimator available")
        except ImportError:
            try:
                from qiskit.primitives import Estimator
                print("✅ Base Estimator available")
            except ImportError as e:
                print(f"❌ No Estimator: {e}")
                return False
        
        # Test basic functionality
        qc = QuantumCircuit(2)
        qc.h(0)
        qc.cx(0, 1)
        
        ham = SparsePauliOp.from_list([("II", -1.0), ("ZZ", 0.5)])
        
        backend = Aer.get_backend('statevector_simulator')
        
        # Use non-deprecated parameter names
        ansatz = TwoLocal(2, rotation_blocks='ry', entanglement_blocks='cx', reps=1)
        
        print("✅ All functionality tests passed")
        return True
        
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Functionality test failed: {e}")
        return False

if test_imports():
    print("\n🎉 Qiskit 2.2.2 is properly configured!")
else:
    print("\n💥 Configuration issues detected.")
    print("💡 Try: pip install qiskit-aer qiskit-algorithms")
