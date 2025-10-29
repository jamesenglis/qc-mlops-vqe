import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from ansatz import create_simple_ansatz, get_h2_hamiltonian

print("🔮 Visualizing Quantum Circuit")
print("==============================")

# Create and display the ansatz
ansatz = create_simple_ansatz(2)
print("✅ Ansatz circuit created:")
print(ansatz.draw())

print(f"\n📊 Circuit properties:")
print(f"   - Number of qubits: {ansatz.num_qubits}")
print(f"   - Number of parameters: {ansatz.num_parameters}")
print(f"   - Circuit depth: {ansatz.depth()}")

# Show the Hamiltonian
hamiltonian = get_h2_hamiltonian()
print(f"\n🔬 H2 Hamiltonian:")
print(f"   - Number of terms: {len(hamiltonian)}")
print(f"   - Terms: {hamiltonian.paulis}")

print(f"\n🎯 Expected ground state energy for H2: ~ -1.857 Ha")
print("🚀 Ready to run VQE optimization!")
