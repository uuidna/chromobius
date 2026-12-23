"""chromobius decoding computed locally with the upstream stim and chromobius packages."""

from __future__ import annotations

from importlib.metadata import version
from typing import Any

import chromobius
import numpy as np
import stim

REPOSITORY = "chromobius"
UPSTREAM = "https://github.com/quantumlib/chromobius"
FUNCTIONS = ("repetition_code", "steane_correction")

# Steane [[7,1,3]] plaquettes, one per colour (red, green, blue).
STEANE_PLAQUETTES = ((0, 2, 4, 6), (1, 2, 5, 6), (3, 4, 5, 6))


def _versions() -> dict[str, str]:
    return {"chromobius": version("chromobius"), "stim": version("stim")}


def _check_probability(p: float) -> None:
    if not 0 <= p <= 1:
        raise ValueError(f"p must be between 0 and 1, got {p}")


def _repetition_circuit(p: float) -> stim.Circuit:
    """Three-qubit bit-flip code; detectors carry chromobius basis+colour (3 = red Z, 4 = green Z)."""
    return stim.Circuit(
        f"""
        X_ERROR({p}) 0 1 2
        M 0 1 2
        DETECTOR(0, 0, 0, 3) rec[-3] rec[-2]
        DETECTOR(1, 0, 0, 4) rec[-2] rec[-1]
        OBSERVABLE_INCLUDE(0) rec[-1]
        """
    )


def _steane_circuit(basis: str, fault: str) -> stim.Circuit:
    """Steane memory in `basis`; `fault` is the noise or Pauli line applied to the data qubits."""
    colour_offset = 3 if basis == "Z" else 0
    lines = [f"R{basis} 0 1 2 3 4 5 6", fault, f"M{basis} 0 1 2 3 4 5 6"]
    for colour, plaquette in enumerate(STEANE_PLAQUETTES):
        recs = " ".join(f"rec[{q - 7}]" for q in plaquette)
        lines.append(f"DETECTOR({colour}, 0, 0, {colour_offset + colour}) {recs}")
    lines.append("OBSERVABLE_INCLUDE(0) " + " ".join(f"rec[{q - 7}]" for q in range(7)))
    return stim.Circuit("\n".join(lines))


def steane_correction(p: float = 0.1) -> dict[str, Any]:
    """Inject each single-qubit X and Z fault into a Steane memory and decode it with chromobius.

    `p` is the per-qubit fault probability of the noise model the decoder is compiled from.
    """
    _check_probability(p)
    total = corrected = 0
    for basis, pauli, channel in (("Z", "X", "X_ERROR"), ("X", "Z", "Z_ERROR")):
        decoder = chromobius.compile_decoder_for_dem(_steane_circuit(basis, f"{channel}({p}) 0 1 2 3 4 5 6").detector_error_model())
        for qubit in range(7):
            dets, obs = _steane_circuit(basis, f"{pauli} {qubit}").compile_detector_sampler().sample(
                1, separate_observables=True, bit_packed=True
            )
            total += 1
            corrected += int(np.array_equal(decoder.predict_obs_flips_from_dets_bit_packed(dets), obs))
    return {
        "repository": REPOSITORY,
        "name": "steane",
        "qubits": 7,
        "total": total,
        "corrected": corrected,
        "correctsAnySingle": corrected == total,
        **_versions(),
    }


def repetition_code(p: float = 0.1, shots: int = 100_000, seed: int | None = None) -> dict[str, Any]:
    """Sample the bit-flip code under X_ERROR(p) with stim and decode every shot with chromobius."""
    _check_probability(p)
    if shots < 1:
        raise ValueError(f"shots must be at least 1, got {shots}")
    circuit = _repetition_circuit(p)
    decoder = chromobius.compile_decoder_for_dem(circuit.detector_error_model())
    dets, obs = circuit.compile_detector_sampler(seed=seed).sample(shots, separate_observables=True, bit_packed=True)
    errors = int(np.count_nonzero(np.any(decoder.predict_obs_flips_from_dets_bit_packed(dets) != obs, axis=1)))
    return {
        "repository": REPOSITORY,
        "code": "bit_flip",
        "channel": "bit_flip",
        "physicalError": p,
        "shots": shots,
        "seed": seed,
        "logicalErrors": errors,
        "logicalError": errors / shots,
        **_versions(),
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "chromobius",
        "version": version("chromobius"),
        "functions": list(FUNCTIONS),
    }
