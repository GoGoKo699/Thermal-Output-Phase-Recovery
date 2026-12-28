# Verification

From the repository root, use Python 3.11 or later and NumPy. The reference run used NumPy 2.3.5.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_thermal.py
python verification/check_detector_span.py
```

## Calibrated detector

[check_thermal.py](check_thermal.py) checks the ideal observable, contractions for 160 seeded four-outcome bath POVMs, the full flagged coherence formula, the generator-isolating gauge and its squared norm, and the two-quadrature Fisher-information lower bound. It checks exact ideal Fisher information for GHZ sizes one through six using an equatorial trine. For simultaneous sensing it compares the closed transfer amplitude to an independent direct unitary, checks the slope by centered finite differences, and checks the ideal effective observable derivative at three exchange angles.

The run prints five results and exits with code 0. The largest gauge identity residual was below $`10^{-12}`$ and the centered-difference slope residual was below $`10^{-8}`$. Small numerical differences across BLAS implementations are expected.

## One reference across many outputs

[check_detector_span.py](check_detector_span.py) tests the [single-token analysis](../science/detector-span.md) in three ways.

1. Differentiate a purified sensor, bath and hidden-label collision by centered differences at nine choices of temperature and exchange. Check both the vanishing derivative contraction and the predicted squared norm to absolute error below $`10^{-8}`$.
2. Construct the physical sign maps, local sensor reflections and terminal charge probabilities for one to four collisions, two tokens and four fringe angles. Compare all 32 distributions with a separate binomial implementation. The maximum discrepancy in the reference run was below $`10^{-14}`$. For two balanced collisions and an equal superposition on charges 0 and 1, parity at quadrature gives information 1 if the charge is dropped and $`64/55`$ if it is kept. This comparison deliberately compresses the sensor data to parity. A joint sensor measurement has a different score.
3. Place two equal flat packets of width $`\lfloor N^{2/3}\rfloor`$ starting at 0 and $`N/2`$, with $`s^2=q=1/2`$ and span budget $`3N/4`$. Check the ordering of the two measurement scores and the sector bound. The numbers below are fractions of the noiseless information $`N^2`$.

| Calls | Parity | Parity and charge | Sector upper bound |
| ---: | ---: | ---: | ---: |
| 128 | 0.168023 | 0.356673 | 0.499865 |
| 512 | 0.184479 | 0.387861 | 0.499972 |
| 2048 | 0.197081 | 0.410815 | 0.499994 |
| Analytical limit | 0.25 | 0.50 | 0.50 |

The finite measurements still fall appreciably below the bound. The [packet argument](../science/detector-span.md#why-the-limit-is-a-staircase) proves asymptotic saturation. The tests alone establish neither the limiting constants nor optimality over all adaptive protocols.

## Finite detector phase token

The [two-collision account](../science/finite-detector-token.md) links the [shared verifiers](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/tree/main/verification). They reproduce both sign receivers and both coarse parity scores, then certify the globally optimal complete records under the two charge caps.
