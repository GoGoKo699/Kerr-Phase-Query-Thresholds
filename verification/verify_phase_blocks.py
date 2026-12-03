"""Check the two new Fock encoders, their spectra and the phase-reset readout."""

import cmath
import json
from math import cos, isqrt, pi, sin, sqrt

from verify_arithmetic import longest, spectrum, triangular


def triple_pair_occupations(scale, offset):
    triple_total = 6 * scale + 1
    pair_total = 4 * scale
    target = 12 * offset + 4
    for first in range(isqrt(target // 3) + 1):
        for second in range(isqrt(target // 3 - first * first) + 1):
            residual = target - 3 * (first * first + second * second)
            middle = isqrt(residual)
            if middle * middle != residual:
                continue
            if middle % 3 != triple_total % 3:
                middle = -middle
            assert middle % 3 == triple_total % 3
            x, z = (second, first) if second % 2 else (first, second)
            numerators = (
                2 * triple_total + middle + 3 * x,
                2 * triple_total + middle - 3 * x,
                triple_total - middle,
                pair_total + z,
                pair_total - z,
            )
            divisors = (6, 6, 3, 2, 2)
            assert all(a >= 0 and a % b == 0 for a, b in zip(numerators, divisors))
            return tuple(a // b for a, b in zip(numerators, divisors))
    raise AssertionError(("triple and pair", scale, offset))


def three_pair_occupations(scale, offset):
    for a in range(isqrt(offset) + 1):
        for b in range(scale + 1):
            residual = offset - a * a - b * (b + 1)
            if residual < 0:
                break
            odd = isqrt(4 * residual + 1)
            if odd * odd == 4 * residual + 1:
                c = (odd - 1) // 2
                return (scale + a, scale - a, scale + b + 1, scale - b,
                        scale + c + 1, scale - c)
    raise AssertionError(("three pairs", scale, offset))


def band_frequencies(blocks):
    frequencies = {0}
    for size, total in blocks:
        occupied = spectrum(size, total)[total]
        frequencies = {left + right for left in frequencies for right in occupied}
    return frequencies


def block_totals(occupations, blocks):
    start = 0
    totals = []
    for size, _ in blocks:
        totals.append(sum(occupations[start:start + size]))
        start += size
    assert start == len(occupations)
    return tuple(totals)


def check_readout(occupations, blocks):
    dimension = len(occupations)
    amplitude = [
        sqrt(2 / (dimension + 1)) * sin((index + 1) * pi / (dimension + 1))
        for index in range(dimension)
    ]
    grid = [pi * outcome / dimension for outcome in range(2 * dimension)]
    target_risk = 2 - 2 * cos(pi / (dimension + 1))
    frequencies = [sum(map(triangular, row)) for row in occupations]
    totals = [block_totals(row, blocks) for row in occupations]
    for theta, beta in (
        (0.2, (0.1, 1.5, 2.0)),
        (pi, (2 * pi - 0.01, 0.31, 1.0)),
        (2 * pi - 0.001, (0.99, 0.87, 0.12)),
    ):
        encoded = [
            weight * cmath.exp(-1j * (theta * freq + sum(a * n for a, n in zip(beta, total))))
            for weight, freq, total in zip(amplitude, frequencies, totals)
        ]
        probabilities = [
            abs(sum(component * cmath.exp(1j * index * phi)
                    for index, component in enumerate(encoded))) ** 2 / (2 * dimension)
            for phi in grid
        ]
        risk = sum(p * 4 * sin((phi - theta) / 2) ** 2 for p, phi in zip(probabilities, grid))
        assert abs(sum(probabilities) - 1) < 1e-11
        assert abs(risk - target_risk) < 1e-10
    return round(target_risk, 12)


def verify():
    bands = []
    readouts = []
    for scale in (1, 2, 3, 5, 8, 13, 21):
        cases = (
            (triple_pair_occupations, ((3, 6 * scale + 1), (2, 4 * scale)),
             10 * scale * scale - 3 * scale),
            (three_pair_occupations, ((2, 2 * scale), (2, 2 * scale + 1), (2, 2 * scale + 1)),
             3 * scale * scale - scale),
        )
        length = scale * scale + 1
        for encoder, blocks, start in cases:
            fixed_totals = tuple(total for _, total in blocks)
            assert set(range(start, start + length)) <= band_frequencies(blocks)
            occupations = [encoder(scale, offset) for offset in range(length)]
            for offset, row in enumerate(occupations):
                assert min(row) >= 0 and block_totals(row, blocks) == fixed_totals
                assert sum(map(triangular, row)) == start + offset
            assert len(set(occupations)) == length
            bands.append({
                "block_totals": fixed_totals,
                "length": length,
                "scale": scale,
                "start": start,
            })
            if scale in (1, 2, 3, 5):
                readouts.append({
                    "block_totals": fixed_totals,
                    "phase_cases": 3,
                    "sine_risk": check_readout(occupations, blocks),
                })

    pair_sectors = {total: spectrum(2, total)[total] for total in range(19)}
    excluded_count = 0
    for first, left in pair_sectors.items():
        for second, right in pair_sectors.items():
            frequencies = {a + b for a in left for b in right}
            bound = 5 if (first + second) % 2 else (1 if first % 2 else 3)
            assert longest(frequencies) <= bound
            shift = first * (first - 2) + second * (second - 2)
            for prime in (3, 7, 11, 19):
                modulus = prime * prime
                residues = {(4 * frequency - shift) % modulus for frequency in frequencies}
                missing = set(range(prime, modulus, prime))
                assert not residues & missing
                excluded_count += len(missing)
    witness = {a + b for a in pair_sectors[4] for b in pair_sectors[3]}
    assert longest(witness) == 5
    return {
        "bands": bands,
        "two_pair_longest_run_witness": {"block_totals": [4, 3], "run": longest(witness)},
        "readouts": readouts,
        "forbidden_residue_checks": excluded_count,
        "two_pair_sectors": len(pair_sectors) ** 2,
        "status": "passed",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2, sort_keys=True))
