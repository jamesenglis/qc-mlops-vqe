import numpy as np
import json
import os
from datetime import datetime

print("🔍 Initializing Simple Qiskit 2.2.2 VQE Pipeline...")

try:
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import SparsePauliOp
    from qiskit.circuit.library import TwoLocal
    from qiskit_aer import Aer
    from qiskit_algorithms import VQE
    from qiskit_algorithms.optimizers import COBYLA
    from qiskit.primitives import StatevectorEstimator as Estimator
    
    print("✅ All imports successful!")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    raise

def create_h2_hamiltonian():
    """Create H2 Hamiltonian in Pauli form"""
    return SparsePauliOp.from_list([
        ("II", -1.052373), ("IZ", 0.397937), ("ZI", -0.397937),
        ("ZZ", -0.011280), ("XX", 0.180931)
    ])

def create_ansatz():
    """Create a simple parameterized ansatz"""
    return TwoLocal(2, rotation_blocks='ry', entanglement_blocks='cx', 
                   entanglement='linear', reps=1)

def run_vqe():
    """Run VQE calculation for H2 molecule"""
    print("\n🚀 Starting VQE for H2 molecule...")
    
    hamiltonian = create_h2_hamiltonian()
    ansatz = create_ansatz()
    
    print(f"📊 Circuit: {ansatz.num_qubits} qubits, {ansatz.num_parameters} parameters")
    
    # Set up and run VQE
    vqe = VQE(
        estimator=Estimator(),
        ansatz=ansatz,
        optimizer=COBYLA(maxiter=50),
        initial_point=np.random.random(ansatz.num_parameters)
    )
    
    print("⚡ Running optimization...")
    result = vqe.compute_minimum_eigenvalue(hamiltonian)
    
    # Convert everything to native Python types immediately
    results = {
        "optimal_energy": float(result.eigenvalue.real),
        "num_optimizer_evals": int(getattr(result.optimizer_result, 'nfev', 0)),
        "timestamp": datetime.now().isoformat(),
        "optimal_parameters": {f"p{i}": float(v) for i, v in enumerate(result.optimal_point)},
        "success": True
    }
    
    os.makedirs("outputs", exist_ok=True)
    results_file = f"outputs/vqe_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    with open(results_file, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✅ VQE completed!")
    print(f"📈 Energy: {results['optimal_energy']:.6f} Ha")
    print(f"💾 Saved to: {results_file}")
    
    return results

if __name__ == "__main__":
    run_vqe()
