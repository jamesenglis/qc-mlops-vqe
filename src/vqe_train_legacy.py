import numpy as np
import json
import os
from datetime import datetime

print("🔍 Using Legacy Qiskit API...")

try:
    from qiskit import QuantumCircuit, Aer
    from qiskit.quantum_info import SparsePauliOp
    from qiskit.circuit.library import TwoLocal
    from qiskit.algorithms import VQE
    from qiskit.algorithms.optimizers import COBYLA
    from qiskit.utils import QuantumInstance
    
    print("✅ Legacy Qiskit imports successful")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    raise

def create_h2_hamiltonian():
    """Create H2 Hamiltonian in Pauli form"""
    h2_hamiltonian = SparsePauliOp.from_list([
        ("II", -1.052373),
        ("IZ", 0.397937),
        ("ZI", -0.397937),
        ("ZZ", -0.011280),
        ("XX", 0.180931)
    ])
    return h2_hamiltonian

def create_ansatz(num_qubits=2):
    """Create a simple parameterized ansatz"""
    ansatz = TwoLocal(num_qubits, 'ry', 'cx', entanglement='linear', reps=1)
    return ansatz

def run_vqe():
    """Run VQE calculation for H2 molecule"""
    print("\n🚀 Starting VQE for H2 molecule...")
    
    # Get Hamiltonian and ansatz
    hamiltonian = create_h2_hamiltonian()
    ansatz = create_ansatz()
    
    print(f"📊 Circuit info:")
    print(f"   - Qubits: {ansatz.num_qubits}")
    print(f"   - Parameters: {ansatz.num_parameters}")
    print(f"   - Depth: {ansatz.depth()}")
    
    # Set up VQE with legacy QuantumInstance
    optimizer = COBYLA(maxiter=50)
    backend = Aer.get_backend('statevector_simulator')
    quantum_instance = QuantumInstance(backend)
    
    initial_point = np.random.random(ansatz.num_parameters)
    
    print("🔧 Setting up VQE algorithm...")
    vqe = VQE(
        ansatz=ansatz,
        optimizer=optimizer,
        initial_point=initial_point,
        quantum_instance=quantum_instance
    )
    
    print("⚡ Running VQE optimization...")
    result = vqe.compute_minimum_eigenvalue(hamiltonian)
    
    # Extract results (legacy API)
    optimal_energy = result.eigenvalue.real
    num_evals = result.optimizer_evals
    optimal_point = result.optimal_point
    
    # Save results
    results = {
        "optimal_energy": optimal_energy,
        "num_optimizer_evals": num_evals,
        "timestamp": datetime.now().isoformat(),
        "optimal_parameters": {f"param_{i}": float(val) for i, val in enumerate(optimal_point)},
        "success": True,
        "api_version": "legacy"
    }
    
    os.makedirs("outputs", exist_ok=True)
    results_file = f"outputs/vqe_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    with open(results_file, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✅ VQE completed successfully!")
    print(f"📈 Optimal energy: {results['optimal_energy']:.6f} Ha")
    print(f"🔄 Function evaluations: {results['num_optimizer_evals']}")
    print(f"💾 Results saved to: {results_file}")
    
    return results

if __name__ == "__main__":
    run_vqe()
