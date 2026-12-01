"""Task 05 (T05.1): relaxed-geometry equivalence, separate from decoration-level symmetry deduplication.

Two relaxed structures are equivalent when they have the same inventory and magnetic state, lattices that
agree within a relative tolerance, and an operation of the parent space group combined with a supercell
translation maps every atom onto a same-element atom within ``tol_A`` (minimum image). Energies are never used:
distinct nets, conformers or magnetic states that happen to have equal energies stay separate.
"""

from __future__ import annotations

import itertools
import math
from collections import Counter


def _lattice_params(lattice) -> tuple:
    lengths = [math.sqrt(sum(x * x for x in v)) for v in lattice]

    def angle(u, v):
        return math.degrees(
            math.acos(
                max(
                    -1.0,
                    min(
                        1.0,
                        sum(a * b for a, b in zip(u, v, strict=False))
                        / (math.sqrt(sum(a * a for a in u)) * math.sqrt(sum(b * b for b in v))),
                    ),
                )
            )
        )

    return lengths, [
        angle(lattice[1], lattice[2]),
        angle(lattice[0], lattice[2]),
        angle(lattice[0], lattice[1]),
    ]


def supercell_operations(symmetry_operations, diag) -> list:
    """Parent operations x supercell translations, acting on supercell fractional coordinates."""
    ops = []
    for rot, trans in symmetry_operations:
        for shift in itertools.product(*(range(n) for n in diag)):
            ops.append((rot, tuple(float(trans[r]) + shift[r] for r in range(3))))
    return ops


def _apply(op, f, diag) -> tuple:
    rot, trans = op
    p = [f[k] * diag[k] for k in range(3)]
    q = [sum(rot[r][c] * p[c] for c in range(3)) + trans[r] for r in range(3)]
    return tuple((q[k] / diag[k]) % 1.0 for k in range(3))


def fingerprint(geometry: dict, magnetic_label=None, bond_tolerance_A: float = 0.45) -> tuple:
    """Cheap invariant pre-filter: inventory, magnetic state and bond counts per element pair (cell checked later)."""
    from .framework import COVALENT_RADII_A, _close_pairs

    lattice, elements = geometry["lattice_A"], geometry["elements"]
    structure = {
        "lattice": lattice,
        "atoms": [
            {"element": e, "frac": tuple(f)}
            for e, f in zip(elements, geometry["frac_coords"], strict=False)
        ],
    }
    radii = [COVALENT_RADII_A.get(e, 1.5) for e in elements]
    bonds = Counter(
        tuple(sorted((elements[i], elements[j])))
        for i, j, _, _ in _close_pairs(
            structure,
            lambda i, j: radii[i] + radii[j] + bond_tolerance_A,
            2 * max(radii, default=0.0) + bond_tolerance_A,
        )
    )
    return (tuple(sorted(Counter(elements).items())), magnetic_label, tuple(sorted(bonds.items())))


def equivalent(
    g1: dict, g2: dict, operations: list, diag, tol_A: float = 0.1, lattice_rel_tol: float = 0.01
) -> bool:
    """Is there an operation mapping g2 onto g1 atom by atom (same element, within tol_A)?"""
    import numpy as np

    if Counter(g1["elements"]) != Counter(g2["elements"]):
        return False
    (l1, a1), (l2, a2) = _lattice_params(g1["lattice_A"]), _lattice_params(g2["lattice_A"])
    if any(abs(x - y) > lattice_rel_tol * x for x, y in zip(l1, l2, strict=False)) or any(
        abs(x - y) > 1.0 for x, y in zip(a1, a2, strict=False)
    ):
        return False
    lattice = np.array(g1["lattice_A"], dtype=float)
    f1, f2 = (np.array(g["frac_coords"], dtype=float).reshape(-1, 3) for g in (g1, g2))
    e1, e2 = np.array(g1["elements"]), np.array(g2["elements"])
    # Rarest element first: most operations already fail on its few atoms.
    groups = sorted(
        ((np.flatnonzero(e2 == el), f1[e1 == el]) for el in set(g1["elements"])),
        key=lambda g: len(g[0]),
    )
    scale = np.array(diag, dtype=float)
    p = f2 * scale
    for rot, trans in operations:
        q = (p @ np.array(rot, dtype=float).T + np.array(trans, dtype=float)) / scale % 1.0
        for moved, ref in groups:
            d = q[moved, None, :] - ref[None, :, :]
            d -= np.round(d)
            cart = d @ lattice
            hit = (cart * cart).sum(axis=-1) <= tol_A * tol_A
            # Every atom needs a same-element partner within tol_A, and no partner may be used twice.
            if not hit.any(axis=1).all() or len(np.unique(hit.argmax(axis=1))) != len(moved):
                break
        else:
            return True
    return False


def equivalence_classes(items: list, operations: list, diag, tol_A: float = 0.1) -> dict:
    """items: [(key, geometry, magnetic_label)] -> {key: representative key}; deterministic (first in key order)."""
    out, reps = {}, []
    for key, geometry, label in sorted(items, key=lambda x: x[0]):
        fp = fingerprint(geometry, label)
        for rep_key, rep_geometry, rep_fp in reps:
            if rep_fp == fp and equivalent(rep_geometry, geometry, operations, diag, tol_A):
                out[key] = rep_key
                break
        else:
            reps.append((key, geometry, fp))
            out[key] = key
    return out
