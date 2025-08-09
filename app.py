import streamlit as st
from qiskit import QuantumCircuit
from qiskit_aer import Aer

def quantum_coin_toss():
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)

    backend = Aer.get_backend('qasm_simulator')
    job = backend.run(qc, shots=1)  # ✅ works in all new Qiskit versions
    result = job.result()
    counts = result.get_counts(qc)

    return "Heads" if '0' in counts else "Tails"

def main():
    st.title("🎲 Quantum Coin Toss Game")
    if st.button("Toss the Quantum Coin"):
        st.success(f"The coin landed on: **{quantum_coin_toss()}**")

if __name__ == "__main__":
    main()
