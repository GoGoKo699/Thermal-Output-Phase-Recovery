# Verification

From the repository root, use Python 3.11+ and NumPy. The development run used NumPy 2.3.5.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_thermal.py
```

The deterministic verifier checks the ideal observable, contractions for 160 seeded four-outcome bath POVMs, the full flagged coherence formula, the generator-isolating gauge and its squared norm, and the two-quadrature Fisher-information lower bound. It checks exact ideal Fisher information for GHZ sizes one through six using an equatorial trine. For simultaneous sensing it compares the closed transfer amplitude to an independent direct unitary, checks the slope by centered finite differences, and checks the ideal effective observable derivative at three exchange angles.

The run prints five results and exits with code 0. In double precision, the gauge identity residual was below $10^{-12}$ and the centered-difference slope residual was below $10^{-8}$. Small numerical differences across BLAS implementations are expected. These checks probe finite cases. The [scientific account](../science/README.md) establishes the uniform bounds and the exact leading coefficient.

## Finite detector phase token

The [two-collision account](../science/finite-detector-token.md) links the [shared verifiers](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/tree/main/verification). They reproduce both sign receivers and both coarse parity scores, then certify the globally optimal complete records under the two charge caps.
