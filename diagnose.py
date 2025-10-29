import sys
print("Python version:", sys.version)
print("Python path:", sys.path)

print("\n=== Checking Qiskit Installation ===")
try:
    import qiskit
    print(f"✓ Qiskit version: {qiskit.__version__}")
    
    # Check submodules
    import qiskit as qk
    print("Available in qiskit package:")
    for attr in sorted([a for a in dir(qk) if not a.startswith('_')]):
        print(f"  - {attr}")
        
except ImportError as e:
    print(f"✗ Qiskit import failed: {e}")

print("\n=== Checking Aer ===")
try:
    from qiskit import Aer
    print("✓ qiskit.Aer available")
    backends = Aer.backends()
    print(f"Available backends: {[b.name() for b in backends]}")
except ImportError as e:
    print(f"✗ qiskit.Aer not available: {e}")
    
try:
    import qiskit_aer
    print("✓ qiskit_aer package available")
except ImportError as e:
    print(f"✗ qiskit_aer not available: {e}")

print("\n=== Checking Algorithms ===")
try:
    from qiskit.algorithms import VQE
    print("✓ VQE available in qiskit.algorithms")
except ImportError as e:
    print(f"✗ VQE not in qiskit.algorithms: {e}")

try:
    from qiskit_algorithms import VQE
    print("✓ VQE available in qiskit_algorithms")
except ImportError as e:
    print(f"✗ VQE not in qiskit_algorithms: {e}")

print("\n=== Checking Primitives ===")
try:
    from qiskit.primitives import Estimator
    print("✓ Primitives available (Qiskit 1.0+)")
except ImportError as e:
    print(f"✗ Primitives not available: {e}")

print("\n=== Checking Utils ===")
try:
    from qiskit.utils import QuantumInstance
    print("✓ QuantumInstance available")
except ImportError as e:
    print(f"✗ QuantumInstance not available: {e}")

print("\n=== Summary ===")
print("Run 'python run_vqe.py' to test the VQE pipeline")
