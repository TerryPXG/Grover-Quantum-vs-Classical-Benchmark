A comparative algorithmic study evaluating **classical linear range search** — complexity $\mathcal{O}(N)$ — implemented in **C** against **Grover's quantum search algorithm** — complexity $\mathcal{O}(\sqrt{N})$ — simulated in **Python (Qiskit Aer)**.

A comparative algorithmic study evaluating **classical linear range search** ($\mathcal{O}(N)$) implemented in **C** against **Grover's quantum search algorithm** ($\mathcal{O}(\sqrt{N})$) simulated in **Python (Qiskit Aer)**.

## Overview
* **Classical Baseline (`classical_search.c`):** Dynamically allocates an unsorted integer array of size $N$, performs a sequential range scan $[low, high]$, and measures CPU execution time via `<time.h>`.
* **Quantum Implementation (`grover_search.py`):** Dynamically constructs a boolean `PhaseOracle` for target integer ranges, applies uniform Hadamard superposition followed by $\lfloor \frac{\pi}{4}\sqrt{N/M} \rfloor$ Grover diffusion iterations, and executes statevector/shot simulation on `AerSimulator`.
* **Complexity Scaling:** Demonstrates the quadratic query reduction from $\mathcal{O}(N)$ classical evaluations down to $\mathcal{O}(\sqrt{N})$ oracle calls across database sizes $N \in [4, 1024]$.

| Database Size ($N$) | Classical Queries $\mathcal{O}(N)$ | Grover Queries $\mathcal{O}(\sqrt{N})$ |
| :---: | :---: | :---: |
| 4 | 4 | 2.00 |
| 16 | 16 | 4.00 |
| 64 | 64 | 8.00 |
| 256 | 256 | 16.00 |
| 1024 | 1024 | 32.00 |

## Build & Run

### Quantum Search (python)
```bash
pip install qiskit qiskit-aer matplotlib
python grover_search.py
```
### Classical Search (C)
```bash
gcc -O2 classical_search.c -o classical_search
./classical_search

