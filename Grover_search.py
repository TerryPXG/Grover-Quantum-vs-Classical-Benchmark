import math
import time
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import GroverOperator, PhaseOracle
from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator

# Range settings
start = 3
end = 5
num_bits = 3

# Automatic boolean oracle expression creation for [start, end]
oracle_terms = []
for n in range(start, end + 1):
    bits = format(n, f'0{num_bits}b')
    term = ' & '.join([f'x{i}' if b == '1' else f'~x{i}' for i, b in enumerate(reversed(bits))])
    oracle_terms.append(f'({term})')

oracle_expr = ' | '.join(oracle_terms)
print("Oracle expression:", oracle_expr)

# Build oracle and Grover diffusion operator
oracle = PhaseOracle(oracle_expr)
grover_op = GroverOperator(oracle)

search_space = 2 ** num_bits
num_solutions = end - start + 1
iterations = max(1, round((math.pi / 4) * math.sqrt(search_space / num_solutions)))

# Grover circuit
qc = QuantumCircuit(num_bits)
qc.h(range(num_bits))
qc.compose(grover_op.power(iterations), inplace=True)
qc.measure_all()

# Run simulation and measure execution time
backend = AerSimulator()
qc_t = transpile(qc, backend)

t0 = time.perf_counter()
result = backend.run(qc_t, shots=1024).result()
elapsed = time.perf_counter() - t0

# Results
counts = result.get_counts()
print(f"Execution time: {elapsed:.6f} seconds")
print("Counts:", counts)
plot_histogram(counts)
plt.show()
