import numpy as np
import json
import os
from datetime import datetime

print("🔍 Initializing Qiskit 2.2.2 VQE Pipeline...")

try:
    # Qiskit 2.2.2 imports
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import SparsePauliOp
    from qiskit.circuit.library import TwoLocal
    from qiskit_aer import Aer
    from qiskit_algorithms import VQE
    from qiskit_algorithms.optimizers import COBYLA
    
    # Use StatevectorEstimator for better performance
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
    
    print("✅ All Qiskit 2.2.2 imports successful!")
    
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
    ansatz = TwoLocal(num_qubits, rotation_blocks='ry', entanglement_blocks='cx', 
                     entanglement='linear', reps=1)
    return ansatz

def convert_numpy_types(obj):
    """Convert numpy types to native Python types for JSON serialization"""
    if isinstance(obj, (np.integer, np.int64, np.int32)):
        return int(obj)
    elif isinstance(obj, (np.floating, np.float64, np.float32)):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: convert_numpy_types(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_numpy_types(item) for item in obj]
    else:
        return obj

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
    print(f"   - Hamiltonian terms: {len(hamiltonian)}")
    
    # Set up VQE
    optimizer = COBYLA(maxiter=50)
    estimator = Estimator()
    initial_point = np.random.random(ansatz.num_parameters)
    
    print("🔧 Setting up VQE algorithm...")
    vqe = VQE(
        estimator=estimator,
        ansatz=ansatz,
        optimizer=optimizer,
        initial_point=initial_point
    )
    
    print("⚡ Running VQE optimization...")
    result = vqe.compute_minimum_eigenvalue(hamiltonian)
    
    # Extract results - handle different attribute names in Qiskit 2.2.2
    optimal_energy = float(result.eigenvalue.real)  # Convert to float immediately
    optimal_point = result.optimal_point
    
    # Get optimizer evaluations - handle different attribute names
    if hasattr(result.optimizer_result, 'nfev'):
        num_evals = int(result.optimizer_result.nfev)  # Convert to int
    elif hasattr(result.optimizer_result, 'nit'):
        num_evals = int(result.optimizer_result.nit)  # Convert to int
    else:
        num_evals = len(optimal_point)
    
    # Check if optimization was successful
    success = True  # Default to True since we got a result
    if hasattr(result.optimizer_result, 'success'):
        success = bool(result.optimizer_result.success)  # Convert to bool
    elif hasattr(result.optimizer_result, 'status'):
        success = result.optimizer_result.status == 0
    
    # Convert optimal parameters to native Python types
    optimal_params_dict = {}
    for i, val in enumerate(optimal_point):
        optimal_params_dict[f"param_{i}"] = float(val)
    
    # Save results
    results = {
        "optimal_energy": optimal_energy,
        "num_optimizer_evals": num_evals,
        "timestamp": datetime.now().isoformat(),
        "optimal_parameters": optimal_params_dict,
        "success": success,
        "qiskit_version": "2.2.2",
        "optimizer": "COBYLA",
        "hamiltonian_terms": [
            {"pauli": str(pauli), "coefficient": float(coeff)} 
            for pauli, coeff in zip(hamiltonian.paulis, hamiltonian.coeffs)
        ]
    }
    
    os.makedirs("outputs", exist_ok=True)
    results_file = f"outputs/vqe_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    # Convert all numpy types before saving
    results_serializable = convert_numpy_types(results)
    
    with open(results_file, "w") as f:
        json.dump(results_serializable, f, indent=2)
    
    print(f"\n✅ VQE completed successfully!")
    print(f"📈 Optimal energy: {results['optimal_energy']:.6f} Ha")
    print(f"🔄 Function evaluations: {results['num_optimizer_evals']}")
    print(f"✅ Optimization successful: {results['success']}")
    print(f"💾 Results saved to: {results_file}")
    
    # Display some additional info
    print(f"\n📋 Additional info:")
    print(f"   - Expected H2 ground state: ~ -1.857 Ha")
    print(f"   - Our result: {optimal_energy:.6f} Ha")
    print(f"   - Error: {abs(optimal_energy + 1.857):.6f} Ha")
    
    return results

if __name__ == "__main__":
    run_vqe()
