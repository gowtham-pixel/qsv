# Quantum Subsystem Analyzer with IBM Backend

## Overview
Quantum Subsystem Analyzer is a platform designed to visualize individual qubit states within multi-qubit quantum circuits. It computes reduced density matrices using partial trace and represents subsystem states on the Bloch sphere. The platform also supports OpenQASM generation and execution on IBM Quantum hardware via API integration.

---

## Key Features

- Multi-qubit circuit construction
- OpenQASM generation and export
- Circuit diagram rendering
- Reduced density matrix computation (partial trace)
- Bloch sphere visualization for single-qubit subsystems
- IBM Quantum backend execution using API token
- Persistent storage of circuits with user authentication
- Downloadable QASM and visualization outputs

---

## Tech Stack

- Python
- Qiskit
- Flask
- Matplotlib
- HTML/CSS
- SQLite (for circuit storage)

---

## Installation & Setup

### 1. Clone Repository
```bash
git clone https://github.com/gowtham-pixel/qsv.git
cd qsv
