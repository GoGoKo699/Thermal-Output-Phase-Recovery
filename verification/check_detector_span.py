#!/usr/bin/env python3
"""Finite checks for one shared thermal detector token. Requires only NumPy."""

from itertools import product
from math import floor, lgamma, log, pi, sqrt

import numpy as np


def wire_probabilities(n, token, q, t, angle):
    """Contract the collision, actual sign maps and parity projectors.

    The last index of the result follows parity -1,+1. No sampled bath labels
    or hidden exchange bits are passed to the receiver.
    """
    c, s = sqrt(1 - t), sqrt(t)
    collision = np.array([[1, 0, 0, 0], [0, c, s, 0],
                          [0, -s, c, 0], [0, 0, 0, 1]])
    words = list(product(range(2), repeat=n))
    charges = np.sum(words, axis=1)
    result = np.zeros((len(token) + n, 2))
    readouts = []
    for g in product((-1, 1), repeat=n):
        parity = np.ones((1, 1))
        for sign in g:
            parity = np.kron(parity, [[sign * s, c], [c, -sign * s]])
        # Rows are outgoing bath strings and columns are final charges.
        detector = np.zeros((2**n, len(result)))
        for i, word in enumerate(words):
            factor = np.prod(np.power(g, word)) / sqrt(2**n)
            detector[i, charges[i]:charges[i] + len(token)] = factor * token
        readouts.append((detector, parity))

    for bath in words:
        weight = q**sum(bath) * (1 - q)**(n - sum(bath))
        branches = []
        for bit in (0, 1):
            amplitude = np.ones((1, 1))
            for b in bath:
                amplitude = np.kron(amplitude, collision[:, 2 * bit + b].reshape(2, 2))
            branches.append(amplitude)
        joint = (branches[0] + np.exp(1j * angle) * branches[1]) / sqrt(2)
        for detector, parity in readouts:
            state = joint @ detector
            for index, z in enumerate((-1, 1)):
                projected = (state + z * parity @ state) / 2
                result[:, index] += weight * np.sum(np.abs(projected)**2, axis=0)
    return result


def binomial(n, rate):
    j = np.arange(n + 1)
    coefficients = np.array([lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1)
                             for k in range(n+1)])
    return np.exp(coefficients + j * log(rate) + (n-j) * log(1-rate))


def charge_terms(n, token, q, t):
    """Given d exchanged sites, X_0 is binomial on the remaining sites."""
    pop0 = np.convolve(token**2, binomial(n, q * (1-t)))
    pop1 = np.convolve(token**2, binomial(n, q * (1-t) + t))
    cross = np.zeros_like(pop0)
    for d, weight in enumerate(binomial(n, t)):
        if d >= len(token):
            break
        overlap = token[d:] * token[:len(token)-d]
        if np.any(overlap):
            term = np.convolve(overlap, binomial(n-d, q))
            cross[d:d+len(term)] += weight * term
    return pop0, pop1, cross


def scores(n, token, q, t):
    """Return fractions for discarded charge, retained charge and the global bound."""
    pop0, pop1, cross = charge_terms(n, token, q, t)
    denominator = pop0 + pop1
    positive = denominator > 0
    factor = 2 / denominator[positive]
    values = (cross.sum()**2,
              np.sum(cross[positive]**2 * factor),
              np.sum(pop0[positive] * pop1[positive] * factor))
    if min(np.diff([0, *values, 1])) < -3e-11:
        raise AssertionError(values)
    return np.array(values)


def check_records():
    error = 0
    balanced = np.ones(2) / sqrt(2)
    cases = [(balanced, .5, .5), (np.array([2., 1., 3., 4.])/sqrt(30), .37, .61)]
    for n, (token, q, t) in product(range(1, 5), cases):
        pop0, pop1, cross = charge_terms(n, token, q, t)
        for angle in (0., .39, pi/2, pi):
            actual = wire_probabilities(n, token, q, t, angle)
            expected = ((pop0 + pop1)[:, None]
                        + 2 * np.outer(cross, [-1, 1]) * np.cos(angle)) / 4
            error = max(error, np.max(np.abs(actual - expected)))
            np.testing.assert_allclose(actual, expected, atol=3e-13, rtol=0)
            np.testing.assert_allclose(actual.sum(), 1, atol=3e-13, rtol=0)
        scores(n, token, q, t)
    pair = 4 * scores(2, balanced, .5, .5)
    np.testing.assert_allclose(pair[:2], [1, 64/55], atol=3e-13, rtol=0)
    print(f"32 circuit distributions, max error {error:.3g}")
    print(f"Two-call parity Fisher information {pair[0]:.9f} and {pair[1]:.9f}")


def check_derivative():
    """Differentiate the full isometry on S, B and its unused purifier E."""
    worst = 0
    for q, t in product((.17, .5, .89), (.15, .5, .82)):
        c, s = sqrt(1-t), sqrt(t)
        u = np.array([[1, 0, 0, 0], [0, c, s, 0],
                      [0, -s, c, 0], [0, 0, 0, 1]])
        initial = np.kron(np.eye(2), np.array([sqrt(1-q), 0, 0, sqrt(q)])[:, None])

        def isometry(phi):
            def rotation(angle):
                return np.diag([1, np.exp(1j * angle)])
            output = np.kron(np.eye(2), np.kron(rotation(-phi/t), rotation(c*c*phi/t)))
            return output @ np.kron(u, np.eye(2)) @ initial @ rotation(phi)

        delta = 1e-6
        dv = (isometry(delta) - isometry(-delta)) / (2*delta)
        target = (1-t)/t * np.diag([q, 1-q])
        worst = max(worst, np.max(np.abs(isometry(0).conj().T @ dv)),
                    np.max(np.abs(dv.conj().T @ dv - target)))
    if worst >= 1e-8:
        raise AssertionError(worst)
    print(f"Nine derivative contractions, max error {worst:.3g}")


def check_packets():
    """Evaluate the concrete two-packet strategy, with t=1/2 and L=3N/4."""
    for n in (128, 512, 2048):
        width = floor(n**(2/3) + 1e-9)
        a = np.zeros(3*n//4 + 1)
        a[:width] = a[n//2:n//2+width] = 1 / sqrt(2 * width)
        fractions = scores(n, a, .5, .5)
        print(f"N={n:4d}  discarded, retained, upper fractions", np.round(fractions, 6))
    np.testing.assert_allclose(fractions, [.25, .5, .5], atol=.1, rtol=0)


if __name__ == "__main__":
    check_derivative()
    check_records()
    check_packets()
