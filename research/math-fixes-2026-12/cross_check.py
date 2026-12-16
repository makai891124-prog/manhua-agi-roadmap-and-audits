"""Additional independent, CPU-only adversarial checks on the sibling repositories."""
import math
import random
from pathlib import Path
import sys

import numpy as np


def dense(circuit, axis):
    """Direct complex amplitudes. Qubit indices label tensor axes."""
    psi = np.zeros((2, 2, 2), dtype=complex)
    psi[0, 0, 0] = 1
    for gate, qs, theta in circuit:
        if gate in ("CZ", "CNOT"):
            view = np.moveaxis(psi, qs, (0, 1))
            if gate == "CZ":
                view[1, 1] *= -1
            else:
                view[1] = view[1, ::-1].copy()
            continue
        if gate == "H":
            matrix = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
        elif gate == "S":
            matrix = np.diag([1, 1j])
        elif gate == "RX":
            c, s = math.cos(theta/2), -1j * math.sin(theta/2)
            matrix = np.array([[c, s], [s, c]])
        elif gate == "RZ":
            matrix = np.diag(np.exp(np.array([-1j, 1j]) * (theta / 2)))
        else:
            raise ValueError(gate)
        view = np.moveaxis(psi, qs[0], 0)
        view[:] = np.tensordot(matrix, view, axes=1)
    p0, p1 = np.abs(np.moveaxis(psi, axis, 0)) ** 2
    return (p0 - p1).sum()


def quantum():
    from das_ql_agi.quantum_core.quantum_compute import SparsePauliPropagator
    from pauli_propagation_engine import PauliPropagationEngine
    rng = random.Random(903)
    count = exact = wide = 0
    worst = 0.
    for i in range(200):
        axis = i % 3
        ops, flat = [], []
        for _ in range(24):
            name = rng.choice(["H", "S", "CNOT", "CZ", "RX", "RZ", "RX"])
            qs = tuple(rng.sample(range(3), 2 if name in ("CZ", "CNOT") else 1))
            theta = rng.uniform(-math.pi, math.pi) if name.startswith("R") else None
            ops.append((name, qs, theta))
            flat.append((name.lower(), *qs) + (() if theta is None else (theta,)))
        reference = dense(ops, axis)
        for cap, cutoff in [(64, 0.), (7, .02), (1, .2)]:
            a = SparsePauliPropagator(3, cap, cutoff).propagate_z_expectation(ops, axis)
            b = PauliPropagationEngine(3, min_coeff=cutoff, max_terms=cap)
            b.run_backprop(flat, (axis, "Z"))
            for row in (a, b.telemetry()):
                lo, hi = row["expectation_interval"]
                err = abs(reference - row.get("expectation_z", row.get("expectation")))
                bound = row["expectation_error_bound"]
                if not (lo - 2e-13 <= reference <= hi + 2e-13 and err <= bound + 2e-13):
                    raise AssertionError((i, cap, reference, row))
                if row["certifies_exact"] != (bound == 0):
                    raise AssertionError(row)
                count += 1
                wide += lo == -1 and hi == 1
                exact += bound == 0
                worst = max(err, worst)
    print("Pauli comparisons", count, "zero budget", exact, "full range", wide, "max error", worst)


def prefix():
    import torch
    from test_causality import small_model
    from test_causal_core import make_core
    torch.manual_seed(722)
    torch.set_num_threads(1)
    with torch.no_grad():
        for model in (small_model().eval(), make_core().eval()):
            x = torch.randint(37, (3, 259))
            ref = model(x)[0][1]
            worst = 0.
            for n in (1, 5, 29, 97, 127, 128, 129, 191, 192, 193, 255, 256, 257):
                y = torch.full_like(x, 7)
                y[0, :n] = x[1, :n]
                for got in (model(y)[0][0, :n], model(y[:1, :n])[0][0]):
                    torch.testing.assert_close(got, ref[:n], atol=2e-5, rtol=0)
                    worst = max(worst, (got - ref[:n]).abs().max().item())
            print(type(model).__name__, "26 comparisons, maximum prefix error", worst)


def rotor():
    from das_agi.clifford import CliffordAlgebra, AnalogicalReasoner
    act = AnalogicalReasoner(CliffordAlgebra(3)).find_analogy
    rng = np.random.default_rng(2947)
    worst = 0.
    for eps in (1e-2, 1e-6, 1e-10, 1e-12, 1e-14, 0.):
        for _ in range(200):
            a, v, x = rng.normal(size=(3, 9))
            b = -a + eps * v
            y = act(a, b, x)[0]
            z = act(b, a, y)[0]
            np.testing.assert_allclose(z, x, atol=1e-12, rtol=0)
            worst = max(worst, np.max(np.abs(z - x)))
    print("Rotor inverse 1200 comparisons, max absolute error", worst)


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve()
    sys.path[:0] = [str(root / p) for p in (
        "DAS-AGI", "das-unified-ql-agi", "hyperssm-massive-qsim",
        "das-tensegrity-os/tests", "das-autoevolve-agi/tests")]
    quantum()
    rotor()
    prefix()
