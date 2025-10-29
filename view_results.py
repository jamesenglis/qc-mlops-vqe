import json
import os
import glob

def view_latest_results():
    """View the most recent VQE results"""
    results_files = glob.glob("outputs/vqe_results_*.json")
    
    if not results_files:
        print("❌ No results found in outputs/ directory")
        return
    
    # Get the most recent file
    latest_file = max(results_files, key=os.path.getctime)
    
    print(f"📁 Viewing results from: {latest_file}")
    print("=" * 50)
    
    with open(latest_file, 'r') as f:
        results = json.load(f)
    
    print(f"🎯 Optimal Energy: {results['optimal_energy']:.6f} Ha")
    print(f"🔄 Function Evaluations: {results['num_optimizer_evals']}")
    print(f"✅ Success: {results['success']}")
    print(f"📅 Timestamp: {results['timestamp']}")
    print(f"🔧 Qiskit Version: {results.get('qiskit_version', 'Unknown')}")
    
    print(f"\n🔧 Optimizer Parameters ({len(results['optimal_parameters'])}):")
    for param, value in results['optimal_parameters'].items():
        print(f"   {param}: {value:.4f}")
    
    print(f"\n📊 Hamiltonian Terms ({len(results.get('hamiltonian_terms', []))}):")
    for term in results.get('hamiltonian_terms', []):
        print(f"   {term['pauli']}: {term['coefficient']:.6f}")
    
    # Calculate accuracy
    expected_energy = -1.857  # Theoretical H2 ground state
    actual_energy = results['optimal_energy']
    error = abs(actual_energy - expected_energy)
    accuracy = (1 - error / abs(expected_energy)) * 100
    
    print(f"\n🎯 Accuracy Analysis:")
    print(f"   Expected: {expected_energy:.6f} Ha")
    print(f"   Actual: {actual_energy:.6f} Ha")
    print(f"   Error: {error:.6f} Ha")
    print(f"   Accuracy: {accuracy:.2f}%")

if __name__ == "__main__":
    view_latest_results()
