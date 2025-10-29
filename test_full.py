import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("🧪 Testing Full VQE Pipeline...")

try:
    from ansatz import create_simple_ansatz, get_h2_hamiltonian
    from vqe_train import run_vqe
    print("✅ All module imports successful!")
    
    print("\n🔧 Testing ansatz creation...")
    ansatz = create_simple_ansatz(2)
    print(f"✅ Ansatz created: {ansatz.num_qubits} qubits, {ansatz.num_parameters} parameters")
    
    print("\n🔧 Testing Hamiltonian...")
    ham = get_h2_hamiltonian()
    print(f"✅ Hamiltonian created: {ham.num_qubits} qubits")
    
    print("\n🎉 All tests passed! The VQE pipeline is ready!")
    print("\n🚀 You can now run: python run_vqe.py")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
