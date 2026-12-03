#!/usr/bin/env python3
"""Verify the finite affine-drift Kerr bands using only the standard library."""

import argparse
import csv
import json
from math import isqrt, pi, sin
from pathlib import Path


def triangular(n):
    return n * (n - 1) // 2


def frequency(occupation):
    return sum(map(triangular, occupation))


def moments(occupation):
    return sum(occupation), sum(j * n for j, n in enumerate(occupation, 1))


def original_certificate():
    """Enumerate the original index-two sublattice with exact finite bounds."""
    limit = 4096
    witnesses = {}
    for z in range(-91, 92):
        for t in range(-65, 66):
            linear = -8 * (z + t) - 2
            constant = 7 * z * z + 12 * t * t + 14 * z * t + 2 * (z + t)
            for y in range(-203, 204):
                k = (3 * y + linear) * y + constant
                if 0 <= k <= limit and k not in witnesses:
                    # w = z(b1+b3) + y b2 + 2t b1, with n = 91*1 + e3 + w.
                    n = (91 + z + 2 * t, 91 + y - 2 * z - 4 * t,
                         92 + 2 * z - 2 * y + 2 * t, 91 + y - 2 * z, 91 + z)
                    if min(n) < 0 or moments(n) != (456, 1368) or frequency(n) != 20566 + k:
                        raise ValueError(f"Bad sublattice witness at k={k}: {n}")
                    witnesses[k] = n
    misses = sorted(set(range(limit + 1)) - witnesses.keys())
    if misses != [3, 4, 12, 15, 31, 35, 75, 99, 108, 119, 156, 316, 948]:
        raise ValueError(f"Unexpected sublattice misses: {misses}")
    return witnesses, misses


def all_occupations(total):
    """Yield exactly the nonnegative sector with weighted moment 3*total."""
    for a in range(total + 1):
        for b in range(total - a + 1):
            c = total - 3 * a - 2 * b
            d = 2 * a + b
            for e in range(max(0, -c), d // 2 + 1):
                yield a, b, c + e, d - 2 * e, e


def find_witness(total, target):
    """Find one representative via the bounded quadratic-root search."""
    for a in range(total + 1):
        for b in range(total - a + 1):
            c = total - 3 * a - 2 * b
            d = 2 * a + b
            low, high = max(0, -c), d // 2
            if low > high:
                continue
            linear = c - 2 * d
            constant = frequency((a, b, c, d, 0)) - target
            discriminant = linear * linear - 12 * constant
            if discriminant < 0:
                continue
            root = isqrt(discriminant)
            if root * root != discriminant:
                continue
            for numerator in (-linear - root, -linear + root):
                e, remainder = divmod(numerator, 6)
                if remainder == 0 and low <= e <= high:
                    return a, b, c + e, d - 2 * e, e
    raise ValueError(f"No occupation found for S={total}, g={target}")


def explicit_band(total):
    if total < 1 or total % 5 != 1:
        raise ValueError("The band requires positive S congruent to 1 modulo 5")
    l_value = total // 5
    start = 5 * triangular(l_value) + l_value
    # |n_j-S/5| <= sqrt(40k+16)/5. At S=1 the minimum state is explicit.
    return start, start + max(0, (total * total - 16) // 40)


def verify_obstruction():
    primes = [11, 13, 17, 19, 31, 37]
    for p in primes:
        residues = {(b * b + 5 * a * a) % (p * p)
                    for a in range(p * p) for b in range(p * p)}
        if any(j * p in residues for j in range(1, p)):
            raise ValueError(f"Bad inert-prime check for p={p}")
    for a in range(7):
        for b in range(7):
            for c in range(7):
                for d in range(7):
                    n = (a, b, c, d)
                    total, moment = moments(n)
                    first = a - b - c + d
                    second = a - 3 * b + 3 * c - d
                    identity = 40 * frequency(n) + 20 * total - 5 * total ** 2 - (2 * moment - 5 * total) ** 2
                    if identity != second ** 2 + 5 * first ** 2:
                        raise ValueError(f"Bad four-slot identity at {n}")
    return primes


def verify_dyadic_witnesses():
    vectors = [(0, 2, 1), (1, 0, 1), (1, 1, 0), (0, 1, 0),
               (0, 0, 1), (1, 0, 3), (1, 1, 2), (0, 1, 1)]
    gram = ((7, -4, 7), (-4, 3, -4), (7, -4, 12))
    for residue, v in enumerate(vectors):
        image = tuple(sum(a * b for a, b in zip(row, v)) for row in gram)
        if not any(n % 2 for n in image) or sum(a * b for a, b in zip(v, image)) % 8 != residue:
            raise ValueError(f"Bad primitive dyadic witness for {residue}")


def verify(certificate=None):
    verify_dyadic_witnesses()
    primes = verify_obstruction()
    witnesses, misses = original_certificate()
    if certificate is not None:
        with certificate.open("w", newline="", encoding="utf-8") as output:
            rows = csv.writer(output)
            rows.writerow(("g", "k", "n1", "n2", "n3", "n4", "n5"))
            for k in range(949, 4097):
                rows.writerow((20566 + k, k, *witnesses[k]))

    all_frequencies = set()
    occupation_count = 0
    for n in all_occupations(456):
        all_frequencies.add(frequency(n))
        occupation_count += 1
    first, last = explicit_band(456)
    if not set(range(first, last + 1)) <= all_frequencies:
        raise ValueError("An explicitly guaranteed frequency is absent")
    first_gap = next(g for g in range(first, max(all_frequencies) + 2) if g not in all_frequencies)
    if (occupation_count, len(all_frequencies), min(all_frequencies), first_gap) != (2677443, 50369, 20566, 44346):
        raise ValueError("Unexpected full-sector statistics")
    for s in (1, 6, 11, 31, 61):
        start, end = explicit_band(s)
        for target in range(start, end + 1):
            n = find_witness(s, target)
            if min(n) < 0 or moments(n) != (s, 3 * s) or frequency(n) != target:
                raise ValueError(f"Bad root-search result at S={s}, g={target}: {n}")

    return {
        "four_slot_inert_primes_checked": primes,
        "sublattice_tested_k": [0, 4096],
        "sublattice_missing_k": misses,
        "sublattice_band": [21515, 24662],
        "sublattice_band_length": 3148,
        "sublattice_endpoint_witnesses": [witnesses[949], witnesses[4096]],
        "sublattice_band_sine_risk": 4 * sin(pi / (2 * 3149)) ** 2,
        "explicit_full_lattice_band": [first, last],
        "explicit_full_lattice_band_length": last - first + 1,
        "full_sector_occupation_count": occupation_count,
        "full_sector_frequency_count": len(all_frequencies),
        "full_sector_initial_run": [first, first_gap - 1],
        "full_sector_initial_run_length": first_gap - first,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, help="Write the 3,148 original Fock witnesses to CSV.")
    parser.add_argument("--witness", nargs=2, type=int, metavar=("S", "G"),
                        help="Run the bounded root algorithm for a single frequency G.")
    args = parser.parse_args()
    if args.witness is not None:
        total, target = args.witness
        print(find_witness(total, target))
        return
    print(json.dumps(verify(args.certificate), indent=2))


if __name__ == "__main__":
    main()
