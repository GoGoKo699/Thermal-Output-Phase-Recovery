# Thermal Output Phase Recovery

**Can a measurement of the outgoing bath recover all the phase sensitivity of a relaxing sensor?** For pure exchange and a calibrated detector, measure each departing bath qubit along an equatorial axis. Use its sign to choose a local sensor measurement and multiply the sensor signs across a GHZ probe. This gives the full noiseless Fisher information even when every bath qubit starts in a mixed thermal state.

**How much phase reference does the bath detector need?** For $`N`$ calls, a single quantum reference of initial charge span proportional to $`N`$ suffices for quadratic sensitivity. The best local Fisher information with initial span $`L`$ is

```math
F^\star_{N,L}=\Theta\!\left(\min\{N^2,N+L^2\}\right).
```

The sensor laboratory keeps its calibrated reference. The detector can retain the arriving charge, use covariant operations and send classical records. A single ladder and local sensor measurements attain the order. The upper bound allows adaptive controls and protected sensor memory. This result assumes phase encoding before pure exchange, a fixed nondegenerate exchange strength and fresh full-rank thermal baths.

For **one fixed GHZ state across all calls**, the information fraction instead rises in steps. Let $`s^2`$ be the excitation exchange probability. When $`L/(Ns^2)`$ tends to a value strictly between zero and one, the fraction vanishes. Between one and two it tends to one half. The [staircase proof](science/detector-span.md#why-the-limit-is-a-staircase) gives every noninteger plateau and explains why recording the terminal charge matters.

## A calibrated bath detector

With a supplied phase standard, one fixed local bath measurement per call and arbitrary causal sensor controls, the results are

| Case | Optimal local information |
| --- | --- |
| Phase encoded before pure exchange, ideal equatorial bath detection | Exactly $`N^2`$ |
| Imperfect detector or residual conditional phase in the [uniform regime](science/model.md#results) | Order $`N\min\lbrace N,(D+\sin^2(\chi/2))^{-1}\rbrace`$ |
| Frequency encoded during the [specified exchange Hamiltonian](science/concurrent-sensing.md) | The same order, with an ideal leading coefficient set by the exchange angle |

The detector defect $`D`$ is the weighted loss of squared transverse contrast across its effects. Tilt $`u`$ from the equator and independent flagged erasure probability $`\epsilon`$ give $`D=(1-\epsilon)u^2+\epsilon`$. The conditional phase $`\chi`$ measures the part of the two-qubit gate's phase that local energy-basis rotations cannot absorb. Quadratic scaling requires a combined defect of order at most $`1/N`$. This per-use law assumes a fixed detector. A shared quantum reference correlates uses, so it needs the separate span analysis above.

## Reading and reproduction

All results concern **local** sensitivity near a known operating point and count every trial. GHZ fringes can leave global phase ambiguities.

| Start here | Contents |
| --- | --- |
| [Scientific account](science/README.md) | Models, assumptions and reading order |
| [Local receiver](science/detector-readout.md) and [adaptive converse](science/converse.md) | Calibrated detector and sharp tolerance bound |
| [One token across many outputs](science/detector-span.md) | Growing detector memory, optimized probes and the fixed GHZ threshold |
| [Two-call comparison](science/finite-detector-token.md) | Fixed input token and a separate cap on memory between arrivals, with [Streaming Phase Reference Readout](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout) |
| [Learning route](learning/README.md) | Watrous bridge and [30 milestones](learning/MILESTONES.md) |
| [Verification](verification/README.md) and [related work](references/RELATED_WORK.md) | Expected results, proof dependencies and literature |

From the repository root with Python 3.11 or later, run

```sh
python -m pip install -r verification/requirements.txt
python verification/check_thermal.py
python verification/check_detector_span.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
