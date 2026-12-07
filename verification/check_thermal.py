#!/usr/bin/env python3
"""Numerical checks of the thermal collision, local decoder, and Kraus gauge.

Run with Python 3 and NumPy: python verification/check_thermal.py.
"""

import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
PAULIS = (X, Y, Z)
COHERENCE = np.array([[0, 1], [0, 0]], dtype=complex)
ATOL = 5e-12


def collision(c, s, chi):
    return np.array(
        [[1, 0, 0, 0], [0, c, s, 0], [0, -s, c, 0], [0, 0, 0, np.exp(1j * chi)]]
    )


def conditional_sensor(unitary, state, population, effect):
    """Contract a joint output with one bath measurement effect."""
    joint = unitary @ np.kron(state, np.diag(population)) @ unitary.conj().T
    return np.einsum("imjn,nm->ij", joint.reshape(2, 2, 2, 2), effect)


def coherence_formula(effect, p, c, s, chi):
    q_phase = (1 - p) * np.exp(-1j * chi)
    return np.array(
        [
            [p * s * effect[1, 0], c * (p * effect[0, 0] + q_phase * effect[1, 1])],
            [0, -q_phase * s * effect[1, 0]],
        ]
    )


def bloch_parameters(effect):
    weight = np.trace(effect).real / 2
    bloch = np.array([np.trace(effect @ axis).real / (2 * weight) for axis in PAULIS])
    return weight, bloch


def random_povm(rng, count):
    matrices = rng.normal(size=(count, 2, 2)) + 1j * rng.normal(size=(count, 2, 2))
    positive = matrices @ matrices.conj().transpose(0, 2, 1)
    values, vectors = np.linalg.eigh(positive.sum(axis=0))
    inverse_root = (vectors / np.sqrt(values)) @ vectors.conj().T
    return inverse_root @ positive @ inverse_root


def hidden_rows(effect):
    """Refine an effect at fixed transverse Bloch vector, keeping the label hidden."""
    weight, (rx, ry, rz) = bloch_parameters(effect)
    radius = np.hypot(rx, ry)
    limit = np.sqrt(max(0, 1 - radius**2))
    if limit < ATOL:
        components = [(2 * weight, 0.0)]
    else:
        components = [(weight * (1 + rz / z), z) for z in (limit, -limit)]
    for component_weight, z in components:
        pure_effect = (I + rx * X + ry * Y + z * Z) / 2
        _, vectors = np.linalg.eigh(pure_effect)
        yield component_weight, radius, z, vectors[:, -1].conj()


def bath_input_blocks(row, c, s, chi):
    a, b = row
    return np.array(
        [[[a, s * b], [0, c * a]], [[c * b, 0], [-s * a, np.exp(1j * chi) * b]]]
    )


def checked_gauge(unitary, effects, p, c, s, chi, deficit):
    kappa = np.sin(chi / 2)
    total = 2 * (s**2 * deficit + kappa**2 * (1 - deficit))
    probability = np.array([p, 1 - p])
    compression = np.zeros((2, 2), dtype=complex)
    gauge_squared = np.zeros((2, 2), dtype=complex)
    for effect in effects:
        reconstructed = np.zeros((2, 2), dtype=complex)
        for weight, radius, z, row in hidden_rows(effect):
            reconstructed += weight * np.outer(row.conj(), row)
            blocks = bath_input_blocks(row, c, s, chi)
            direct = np.einsum("m,imjb->bij", row, unitary.reshape(2, 2, 2, 2))
            np.testing.assert_allclose(blocks, direct, atol=ATOL)

            phase = np.angle(row[0].conj() * row[1]) + chi / 2
            diagonal_sum = np.sum(blocks.conj().transpose(0, 2, 1) @ blocks, axis=0)
            cross = np.exp(-1j * phase) * (blocks[0].conj().T @ blocks[1])
            isolated = z * (diagonal_sum - I) - radius * kappa * (cross - cross.conj().T) / (1j * c)
            np.testing.assert_allclose(
                isolated, (s**2 * z**2 + radius**2 * kappa**2) * Z, atol=ATOL
            )

            coupling = 1j * radius * kappa * np.exp(-1j * phase) / c
            coefficients = np.array([[z, coupling], [coupling.conjugate(), z]])
            gauge_block = coefficients / np.sqrt(np.outer(probability, probability)) / (2 * total)
            weighted_blocks = np.sqrt(weight * probability)[:, None, None] * blocks
            compression += np.einsum("ria,rs,sib->ab", weighted_blocks.conj(), gauge_block, weighted_blocks)
            gauge_squared += np.einsum(
                "ria,rs,sib->ab",
                weighted_blocks.conj(),
                gauge_block @ gauge_block,
                weighted_blocks,
            )
        np.testing.assert_allclose(reconstructed, effect, atol=ATOL)

    error = np.max(np.abs(compression - Z / 2))
    np.testing.assert_allclose(compression, Z / 2, atol=ATOL)
    # Each branch instrument is trace-nonincreasing. The sum of weighted
    # squared gauge-block norms bounds this compression of the gauge square.
    coefficient_bound = 2 * (deficit + (1 - deficit) * kappa**2 / c**2)
    coefficient_bound /= (2 * total * min(probability)) ** 2
    assert np.linalg.norm(gauge_squared, ord=2) <= 2 * coefficient_bound + ATOL
    return error


def local_readout(unitary, effects, population):
    """Return the diagonals and coherence of the effective input effects."""
    readout = []
    visibility = 0
    for effect in effects:
        out00 = conditional_sensor(unitary, (I + Z) / 2, population, effect)
        out11 = conditional_sensor(unitary, (I - Z) / 2, population, effect)
        coherence = conditional_sensor(unitary, COHERENCE, population, effect)
        left, singular_values, right_h = np.linalg.svd(coherence)
        polar_unitary = right_h.conj().T @ left.conj().T
        _, vectors = np.linalg.eig(polar_unitary)
        if abs(np.trace(polar_unitary)) > 2 - ATOL:
            # Every orthonormal basis diagonalizes a scalar unitary.
            vectors = I
        outcomes = np.array(
            [
                [v.conj() @ out00 @ v, v.conj() @ out11 @ v, v.conj() @ coherence @ v]
                for v in vectors.T
            ]
        )
        np.testing.assert_allclose(np.abs(outcomes[:, 2]).sum(), singular_values.sum(), atol=ATOL)
        visibility += singular_values.sum()
        readout.extend(outcomes)
    readout = np.array(readout)
    np.testing.assert_allclose(readout.sum(axis=0), [1, 1, 0], atol=ATOL)
    return readout, visibility


def ghz_information(readout, count, theta, offset):
    diagonal_0, diagonal_1 = readout[:, :2].real.T
    coherence = readout[:, 2]
    all_zero, all_one, all_coherence = np.array([1]), np.array([1]), np.array([1], complex)
    for _ in range(count):
        all_zero = np.kron(all_zero, diagonal_0)
        all_one = np.kron(all_one, diagonal_1)
        all_coherence = np.kron(all_coherence, coherence)
    fringe = np.exp(-1j * (count * theta + offset)) * all_coherence
    probabilities = (all_zero + all_one) / 2 + fringe.real
    derivative = count * fringe.imag
    np.testing.assert_allclose(probabilities.sum(), 1, atol=ATOL)
    np.testing.assert_allclose(derivative.sum(), 0, atol=ATOL)
    assert probabilities.min() >= -ATOL
    support = probabilities > ATOL
    return np.sum(derivative[support] ** 2 / probabilities[support])


def verify_random_detectors(rng):
    largest_gauge_residual = 0
    largest_concurrent_residual = 0
    smallest_information_ratio = np.inf
    for index in range(160):
        p = rng.uniform(0.08, 0.92)
        probability = (p, 1 - p)
        angle = rng.uniform(0.12, 1.43)
        c, s = np.cos(angle), np.sin(angle)
        chi = rng.uniform(-2.9, 2.9)
        unitary = collision(c, s, chi)
        effects = random_povm(rng, count=4)
        deficit = 0
        total_visibility = 0
        for effect in effects:
            weight, (rx, ry, rz) = bloch_parameters(effect)
            transverse_squared = rx**2 + ry**2
            deficit += weight * (1 - transverse_squared)
            coherence = conditional_sensor(unitary, COHERENCE, probability, effect)
            np.testing.assert_allclose(coherence, coherence_formula(effect, p, c, s, chi), atol=ATOL)
            norm = np.linalg.svd(coherence, compute_uv=False).sum()
            factor = s**2 * transverse_squared + c**2 * (
                (1 + (2 * p - 1) * rz) ** 2 - 4 * p * (1 - p) * (1 - rz**2) * np.sin(chi / 2) ** 2
            )
            np.testing.assert_allclose(norm**2, weight**2 * factor, atol=ATOL)
            total_visibility += norm

        assert total_visibility >= 1 - s**2 * deficit - c**2 * np.sin(chi / 2) ** 2 - ATOL
        assert total_visibility >= c * abs(np.cos(chi / 2)) - ATOL
        gauge_residual = checked_gauge(unitary, effects, p, c, s, chi, deficit)
        largest_gauge_residual = max(largest_gauge_residual, gauge_residual)

        count = 1 + index % 4
        readout, visibility = local_readout(unitary, effects, probability)
        np.testing.assert_allclose(total_visibility, visibility, atol=ATOL)
        theta = rng.uniform(-np.pi, np.pi)
        in_phase = ghz_information(readout, count, theta, 0)
        in_quadrature = ghz_information(readout, count, theta, np.pi / 2)
        information = (in_phase + in_quadrature) / 2
        lower_bound = count**2 * visibility ** (2 * count) / 4
        assert information >= lower_bound - ATOL
        smallest_information_ratio = min(smallest_information_ratio, information / lower_bound)
        concurrent_residual = check_concurrent_fringe(effects, probability, angle, chi)
        largest_concurrent_residual = max(largest_concurrent_residual, concurrent_residual)

    print(f"160 mixed POVMs: largest gauge residual {largest_gauge_residual:.3g}")
    print(f"Two-quadrature Fisher bound: smallest actual-to-bound ratio {smallest_information_ratio:.4f}")
    print(f"Concurrent fringe slope: largest finite-difference residual {largest_concurrent_residual:.3g}")


def verify_ideal_detector():
    c, s = 0.6, 0.8
    unitary = collision(c, s, 0)
    local_observable = c * np.kron(X, I) + s * np.kron(Z, X)
    np.testing.assert_allclose(unitary @ np.kron(X, I) @ unitary.conj().T, local_observable, atol=ATOL)

    effects = [(I + np.cos(phi) * X + np.sin(phi) * Y) / 3 for phi in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
    values = []
    for count in range(1, 7):
        readout, visibility = local_readout(unitary, effects, (0.71, 0.29))
        np.testing.assert_allclose(visibility, 1, atol=ATOL)
        information = ghz_information(readout, count, 0.207, 0.692)
        np.testing.assert_allclose(information, count**2, atol=ATOL, rtol=1e-8)
        values.append(round(information))
    print(f"Ideal equatorial trine, GHZ sizes 1–6: Fisher information {values}")


def exp_unitary(generator):
    values, vectors = np.linalg.eigh(generator)
    return (vectors * np.exp(-1j * values)) @ vectors.conj().T


def exchange_generator(angle, chi):
    generator = np.zeros((4, 4), dtype=complex)
    generator[1:3, 1:3] = -angle * Y
    generator[3, 3] = -chi
    return generator


def check_concurrent_fringe(effects, population, angle, chi):
    c, s = np.cos(angle), np.sin(angle)
    p, q = population
    bare_generator = exchange_generator(angle, chi)
    sensor_generator = np.kron(Z / 2, I)
    contrast = sum(abs(effect[1, 0]) for effect in effects)
    thermal_phase = p + q * np.exp(-1j * chi)
    zero_contrast = c**2 + s**2 * contrast

    def fringe(detuning):
        unitary = exp_unitary(bare_generator + detuning * sensor_generator)
        amplitude = 0j
        for effect in effects:
            coherence = conditional_sensor(unitary, COHERENCE, population, effect)
            phase = np.exp(1j * np.angle(effect[1, 0]))
            sensor_axis = np.array([[s, c * phase.conjugate()], [c * phase, -s]])
            amplitude += phase.conjugate() * np.trace(sensor_axis @ coherence)
        return amplitude

    detuning = 0.37
    radius = np.hypot(angle, detuning / 2)
    omega_sine = np.sin(radius) / radius
    odd_diagonal = np.cos(radius) - 1j * detuning * omega_sine / 2
    finite_expected = (
        np.exp(-1j * detuning / 2) * thermal_phase
        * (s * angle * omega_sine * contrast + c * odd_diagonal)
    )
    np.testing.assert_allclose(fringe(detuning), finite_expected, atol=ATOL)
    np.testing.assert_allclose(fringe(0), thermal_phase * zero_contrast, atol=ATOL)

    step = 2e-6
    derivative = (fringe(step) - fringe(-step)) / (2 * step)
    expected_derivative = -1j * thermal_phase * (zero_contrast + c * s / angle) / 2
    np.testing.assert_allclose(derivative, expected_derivative, atol=2e-9)
    return abs(derivative - expected_derivative)


def verify_concurrent_ideal_slope():
    for angle in (0.15, 0.72, 1.32):
        bare_generator = exchange_generator(angle, 0)
        sensor_generator = np.kron(Z / 2, I)
        measured_observable = np.cos(angle) * np.kron(X, I) + np.sin(angle) * np.kron(Z, X)
        step = 2e-6
        pullbacks = []
        population = (0.24, 0.76)
        for detuning in (-step, step):
            unitary = exp_unitary(bare_generator + detuning * sensor_generator)
            pullback = (unitary.conj().T @ measured_observable @ unitary).reshape(2, 2, 2, 2)
            pullbacks.append(sum(value * pullback[:, b, :, b] for b, value in enumerate(population)))
        derivative = (pullbacks[1] - pullbacks[0]) / (2 * step)
        expected = 0.5 + np.sin(2 * angle) / (4 * angle)
        np.testing.assert_allclose(derivative, -expected * Y, atol=2e-9)
    print("Concurrent ideal detector: verified the local phase slope at three exchange angles")


if __name__ == "__main__":
    rng = np.random.default_rng(20261207)
    verify_random_detectors(rng)
    verify_ideal_detector()
    verify_concurrent_ideal_slope()
