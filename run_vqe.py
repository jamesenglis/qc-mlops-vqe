import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("🎯 Quantum VQE Pipeline Runner (Qiskit 2.2.2)")
print("=============================================")

try:
    # Test basic imports first
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import SparsePauliOp
    from qiskit.circuit.library import TwoLocal
    from qiskit_aer import Aer
    from qiskit_algorithms import VQE
    from qiskit_algorithms.optimizers import COBYLA
    
    # Try different estimator locations
    try:
        from qiskit.primitives import StatevectorEstimator as Estimator
        print("✅ Using StatevectorEstimator")
    except ImportError:
        try:
            from qiskit.primitives import Estimator
            print("✅ Using base Estimator")
        except ImportError as e:
            print(f"❌ No Estimator found: {e}")
            raise
    
    print("✅ All dependencies verified")
    
    from vqe_train import run_vqe
    print("🚀 Starting VQE pipeline...")
    
    results = run_vqe()
    
    if results:
        print("\n🎊 VQE Pipeline completed successfully!")
    else:
        print("\n💥 VQE Pipeline failed!")
        
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("\n💡 Troubleshooting steps:")
    print("1. Make sure all packages are installed: pip install qiskit-aer qiskit-algorithms")
    print("2. Check your Qiskit version: python -c 'import qiskit; print(qiskit.__version__)'")
    print("3. Try creating a fresh virtual environment")
    sys.exit(1)
    
except Exception as e:
    print(f"❌ Unexpected error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
