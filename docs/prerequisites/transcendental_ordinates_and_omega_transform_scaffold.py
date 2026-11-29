"""
transcendental_ordinates_and_omega_transform scaffold: Transcendental Ordinates and the Omega-Transform.

Artifacts produced in ./scaffolds/transcendental_ordinates_and_omega_transform/:
  - pi_rotation_cycle.json        : 4-step ax-box rotation table (1 -> i -> -1 -> -i -> 1)
  - w_transcendental_table.json   : W-images of transcendental/algebraic ordinates
  - omega_transform_kernel.json   : Kernel table K(n,k) for small ordinates
  - zeta_functional_eq_map.json   : Factor-by-factor mapping of zeta functional equation to Omega-transform
  - open_frames.json              : All FRAME/FRONTIER claims from transcendental_ordinates_and_omega_transform
"""

from __future__ import annotations

import json
import math
import pathlib

OUTPUT_DIR = pathlib.Path(__file__).parent / "scaffolds" / "transcendental_ordinates_and_omega_transform"


# ---------------------------------------------------------------------------
# 1. Pi rotation cycle (ax-box 4-step, imaginary ordimate)
# ---------------------------------------------------------------------------

ROTATION_CYCLE = [
    {"step": 0, "iota_power": "iota^0", "value": 1, "classical_angle_deg": 0, "form": "1"},
    {"step": 1, "iota_power": "iota^1", "value": "iota", "classical_angle_deg": 90, "form": "iota"},
    {
        "step": 2,
        "iota_power": "iota^2",
        "value": -1,
        "classical_angle_deg": 180,
        "form": "-1",
        "note": "pi-rotation: maps 1 -> -1. This is the ordinatic definition of pi.",
    },
    {"step": 3, "iota_power": "iota^3", "value": "-iota", "classical_angle_deg": 270, "form": "-iota"},
    {
        "step": 4,
        "iota_power": "iota^4",
        "value": 1,
        "classical_angle_deg": 360,
        "form": "1",
        "note": "Full 2pi rotation. ax-box return: iota^4 ≡ 1.",
    },
]

PI_FREQUENCY_ASSIGNMENTS = {
    "pi/2": "1 iota-step (quarter-rotation, the generator)",
    "pi":   "2 iota-steps (half-rotation, iota^2 ≡ -1)",
    "2*pi": "4 iota-steps (full rotation, iota^4 ≡ 1, ax-box period)",
}


# ---------------------------------------------------------------------------
# 2. W-images of transcendental and algebraic ordinates
# ---------------------------------------------------------------------------

W_TRANSCENDENTAL_TABLE = {
    "pi": {
        "ordinatic_form": "half-period of iota rotation (2 iota-steps)",
        "classical_value": math.pi,
        "ordinatic_class": "rotation ordimate",
        "algebraic": False,
        "closure_status": "~ closed, FRAME toward =",
        "note": "Frequency picture: pi is WHERE the rotation returns after 2 steps, not a specific decimal.",
    },
    "e": {
        "ordinatic_form": "W(exp_ord(1)) = fixed point of Language Derivative",
        "classical_value": math.e,
        "ordinatic_class": "growth ordimate (Language Derivative fixed point)",
        "algebraic": False,
        "closure_status": "~ closed, FRAME toward =",
    },
    "ln(2)": {
        "ordinatic_form": "W(alternating harmonic ordimate: 1 - 1/2 + 1/3 - ...)",
        "classical_value": math.log(2),
        "ordinatic_class": "alternating harmonic ordimate",
        "algebraic": False,
        "closure_status": "~ closed (Dirichlet eta at s=1)",
    },
    "phi (golden ratio)": {
        "ordinatic_form": "W(depth-omega self-nesting continued fraction)",
        "classical_value": (1 + math.sqrt(5)) / 2,
        "ordinatic_class": "depth-omega =-fixed-point (algebraic irrational)",
        "algebraic": True,
        "closure_status": "~ closed",
        "note": "Algebraic: phi^2 = phi + 1. Simpler than transcendentals: reaches =-fixed-point at depth omega.",
    },
    "sqrt(2)": {
        "ordinatic_form": "W(degree-2 polynomial root at finite depth)",
        "classical_value": math.sqrt(2),
        "ordinatic_class": "finite-depth =-solution (algebraic irrational)",
        "algebraic": True,
        "closure_status": "FORM at =-cross-section",
    },
}

TRANSCENDENTAL_CHARACTERIZATION = (
    "Transcendental = W-class not reducible to any =-polynomial root. "
    "Transcendentals live in ~ classes whose ordinatic form requires rotation or growth structure "
    "that no polynomial over the rationals can generate."
)


# ---------------------------------------------------------------------------
# 3. Omega-Transform kernel table for small finite ordinates
# ---------------------------------------------------------------------------
# Classical analog: DFT kernel K(n,k) = exp(-2*pi*i*n*k/N)
# Ordinatic: K(n,k) = iota^(-2*n*k/N) at N ordinates
# For finite N this is the classical DFT. The limit N->omega is the Omega-transform.

def dft_kernel(n: int, k: int, N: int) -> complex:
    """Classical DFT kernel for calibration."""
    return math.cos(-2 * math.pi * n * k / N) + 1j * math.sin(-2 * math.pi * n * k / N)


def build_kernel_table(N: int = 8) -> list[dict]:
    rows = []
    for k in range(N):
        for n in range(N):
            v = dft_kernel(n, k, N)
            rows.append({
                "N": N,
                "n": n,
                "k": k,
                "Re": round(v.real, 6),
                "Im": round(v.imag, 6),
                "iota_rotation_quarter_turns": f"iota^(-2*{n}*{k}/{N}) = iota^({-2*n*k // N} mod 4)",
                "ordinatic_note": (
                    "At n=N/2, k=1: iota^(-2*(N/2)*1/N) = iota^(-1) = -iota "
                    "(270 deg = -pi/2 rotation)" if n == N // 2 and k == 1 else ""
                ),
            })
    return rows


# ---------------------------------------------------------------------------
# 4. Zeta functional equation -> Omega-transform factor map
# ---------------------------------------------------------------------------

ZETA_FUNCTIONAL_EQ_OMEGA_MAP = {
    "equation": "zeta(s) = 2^s * pi^(s-1) * sin(pi*s/2) * Gamma(1-s) * zeta(1-s)",
    "omega_transform_reading": (
        "The zeta functional equation IS the Omega-transform of the power-sum ordimate class, "
        "mapping from the W-spectrum side (Re(s) < 0) to the convergent side (Re(s) > 1)."
    ),
    "factors": {
        "2^s": {
            "classical": "2 raised to the complex power s",
            "omega_reading": (
                "Depth-scaling factor: 2 distinct states at each ordimate depth "
                "(ax-diff gives binary structure: □(x) ≠ □ means at each step there are "
                "at least 2 distinguishable ordinates)."
            ),
        },
        "pi^(s-1)": {
            "classical": "pi raised to (s-1)",
            "omega_reading": (
                "The fundamental Omega-frequency (pi = 2 iota-steps) raised to the "
                "ordimate index s-1. Accumulates the rotation factor over s-1 ordimate steps. "
                "This is WHY pi appears: it is the fundamental frequency of the transform kernel."
            ),
        },
        "sin(pi*s/2)": {
            "classical": "sine of pi*s/2",
            "omega_reading": (
                "Imaginary component of the iota-rotation at angle pi*s/2. "
                "sin = Im(exp(i*theta)) = projection of the ι-rotation onto the imaginary axis. "
                "At s = -1: sin(-pi/2) = -1. At s = 0: sin(0) = 0. At s = 1: sin(pi/2) = 1."
            ),
        },
        "Gamma(1-s)": {
            "classical": "Gamma function at 1-s",
            "omega_reading": (
                "Continuation capacity weight at ordimate 1-s: Gamma counts the number of "
                "depth-weighted derivation chains at each ordimate level. "
                "CC(1-s) ~ Gamma(1-s) in the ordinatic reading."
            ),
        },
        "zeta(1-s)": {
            "classical": "Riemann zeta at 1-s",
            "omega_reading": (
                "Input function (W-spectrum side): the ordinatic power-sum at depth 1-s. "
                "This is the f(n) of the Omega-transform, evaluated at ordimate depth 1-s."
            ),
        },
        "zeta(s)": {
            "classical": "Riemann zeta at s",
            "omega_reading": (
                "Output function (frequency side): the Omega-transform of the input, "
                "evaluated at frequency ordimate s."
            ),
        },
    },
    "closure_status": "~ closed. = derivation requires full ordinatic analysis calculus (FRAME).",
}


# ---------------------------------------------------------------------------
# 5. Open frames from transcendental_ordinates_and_omega_transform
# ---------------------------------------------------------------------------

OPEN_FRAMES_CH52 = [
    {
        "id": "OF-C52-1",
        "statement": "Ordinatic Euler identity at = level: exp_ord(iota*pi) + 1 = 0",
        "current_status": "congruence (≡) closed. = path is FRAME.",
        "closure_criterion": (
            "Formal derivation of exp_ord(iota*pi) as an = value in the ordinatic complex plane, "
            "deriving W(ordinatic power series at iota*pi) = -1 step by step."
        ),
    },
    {
        "id": "OF-C52-2",
        "statement": "Omega-involution: Omega[Omega[f]] = f at = level",
        "current_status": "~ closed (structural analogy to DFT involution). FRAME.",
        "closure_criterion": (
            "Formal ordinatic analysis proof using exp_ord and W. "
            "This closure simultaneously closes W-uniqueness (OF-16) and hypermath criterion (c)."
        ),
        "blocks": ["OF-16 (W-uniqueness)", "hypermath closure"],
    },
    {
        "id": "OF-C52-3",
        "statement": "e as Language Derivative fixed point at = level",
        "current_status": "~ closed. FRAME.",
        "closure_criterion": (
            "Show the Language Derivative at omega-depth has a unique fixed point "
            "and that its W-image is e."
        ),
    },
    {
        "id": "OF-C52-4",
        "statement": "Transcendentals as ~ non-algebraic class: Lindemann-Weierstrass from ordinatics",
        "current_status": "Structural characterization FORM at ~ level. LW theorem is FRAME.",
        "closure_criterion": (
            "Ordinatic proof that exp_ord(iota*alpha) for algebraic alpha ≠ 0 is "
            "a rotation-class ordimate with no =-polynomial root. "
            "Would recover Lindemann-Weierstrass as a corollary of iota-rotation irreducibility."
        ),
    },
    {
        "id": "OF-C52-5",
        "statement": "Higher Omega-transforms over omega^2, omega^omega, epsilon_0",
        "current_status": "FRONTIER",
        "closure_criterion": (
            "Define Omega-transform for epsilon_0-indexed functions "
            "and show the composition of all ordinate-level Omega-transforms "
            "closes as a meta-transform at the hyperordinal level."
        ),
    },
]

# W-uniqueness equivalence (structural, FORM at ~ level)
W_UNIQUENESS_OMEGA_EQUIVALENCE = {
    "claim": "W is a function (single-valued) IFF the Omega-transform is well-defined (single-valued output)",
    "direction_1": (
        "If W is single-valued: each Omega[f](k) = W(omega-sum) is a specific value. "
        "Transform is well-defined."
    ),
    "direction_2": (
        "If Omega is well-defined: its output at each k is a specific value. "
        "Since the output is W(omega-sum), W must be selecting a unique value. "
        "W is single-valued."
    ),
    "status": "~ closed equivalence (FORM at structural level). = proof requires Omega-involution.",
    "consequence": (
        "Every numerical confirmation of the zeta functional equation is an instance of "
        "Omega well-definition, which is evidence of W-uniqueness at that specific ordimate."
    ),
}


# ---------------------------------------------------------------------------
# Build all artifacts
# ---------------------------------------------------------------------------

def build() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    (OUTPUT_DIR / "pi_rotation_cycle.json").write_text(
        json.dumps(
            {
                "rotation_cycle": ROTATION_CYCLE,
                "period": 4,
                "half_period": 2,
                "pi_definition": "half-period of iota rotation = 2 iota-steps",
                "pi_frequency_assignments": PI_FREQUENCY_ASSIGNMENTS,
            },
            indent=2,
        )
    )

    (OUTPUT_DIR / "w_transcendental_table.json").write_text(
        json.dumps(
            {
                "table": W_TRANSCENDENTAL_TABLE,
                "transcendental_characterization": TRANSCENDENTAL_CHARACTERIZATION,
            },
            indent=2,
        )
    )

    kernel_table = build_kernel_table(N=8)
    (OUTPUT_DIR / "omega_transform_kernel.json").write_text(
        json.dumps(
            {
                "description": (
                    "Classical DFT kernel table (N=8) as calibration. "
                    "In the Omega-transform, N -> omega (limit ordimate) and the kernel becomes "
                    "exp_ord(-iota * pi * n*k / omega)."
                ),
                "kernel_table_N8": kernel_table,
                "fundamental_frequency": "pi (the half-rotation, 2 iota-steps)",
                "limit": "As N -> omega: the DFT kernel becomes the Omega-transform kernel.",
            },
            indent=2,
        )
    )

    (OUTPUT_DIR / "zeta_functional_eq_map.json").write_text(
        json.dumps(ZETA_FUNCTIONAL_EQ_OMEGA_MAP, indent=2)
    )

    (OUTPUT_DIR / "w_uniqueness_omega_equivalence.json").write_text(
        json.dumps(W_UNIQUENESS_OMEGA_EQUIVALENCE, indent=2)
    )

    (OUTPUT_DIR / "open_frames.json").write_text(
        json.dumps(OPEN_FRAMES_CH52, indent=2)
    )

    print(f"transcendental_ordinates_and_omega_transform scaffold written to {OUTPUT_DIR}")
    print(f"  pi_rotation_cycle.json          : {len(ROTATION_CYCLE)} rotation steps")
    print(f"  w_transcendental_table.json     : {len(W_TRANSCENDENTAL_TABLE)} ordinates")
    print(f"  omega_transform_kernel.json     : {len(kernel_table)} kernel entries (N=8 calibration)")
    print(f"  zeta_functional_eq_map.json     : {len(ZETA_FUNCTIONAL_EQ_OMEGA_MAP['factors'])} factors mapped")
    print(f"  w_uniqueness_omega_equivalence  : equivalence at ~ level (FORM)")
    print(f"  open_frames.json                : {len(OPEN_FRAMES_CH52)} open frames")


if __name__ == "__main__":
    build()
