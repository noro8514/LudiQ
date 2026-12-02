from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def simulate_circuit(num_qubits, operations):
    # Create a quantum circuit with the specified number of qubits
    circuit = QuantumCircuit(num_qubits)

    # Apply the operations to the circuit
    for op in operations:
        gate = op.get('gate')
        qubits = op.get('qubits', [])
        params = op.get('params', [])

        if gate == 'h':
            circuit.h(qubits[0])
        elif gate == 'cx':
            circuit.cx(qubits[0], qubits[1])
        elif gate == 'x':
            circuit.x(qubits[0])
        elif gate == 'y':
            circuit.y(qubits[0])
        elif gate == 'z':
            circuit.z(qubits[0])
        elif gate == 'rx':
            circuit.rx(params[0], qubits[0])
        elif gate == 'ry':
            circuit.ry(params[0], qubits[0])
        elif gate == 'rz':
            circuit.rz(params[0], qubits[0])
        elif gate == 'ccx':
            circuit.ccx(qubits[0], qubits[1], qubits[2])
        else:
            raise ValueError(f"Unsupported gate: {gate}")

    circuit.measure_all()

    # Use the Aer simulator to simulate the circuit
    simulator = AerSimulator()
    circ = transpile(circuit, simulator)
    result = simulator.run(circ).result()
    counts = result.get_counts()

    return counts