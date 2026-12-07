# Thermal Output Phase Recovery

**Can a measurement of the outgoing bath recover all the phase sensitivity of a relaxing sensor?** For pure exchange, yes. Measure each outgoing bath qubit along an equatorial axis, use its outcome to choose a local sensor measurement, and multiply the resulting signs across a GHZ probe. The ideal receiver gives the full noiseless Fisher information even when every bath qubit starts in a mixed thermal state.

| Case | Optimal local information |
| --- | --- |
| Phase encoded before pure exchange, ideal equatorial bath detection | Exactly $N^2$ with $N$ sensor uses |
| Imperfect detector or a residual conditional phase | Order $N\min\lbrace N,(D+\sin^2(\chi/2))^{-1}\rbrace$ at fixed exchange and full-rank bath state |
| Frequency encoded during the specified exchange Hamiltonian | The same order, with an ideal leading coefficient set by the exchange angle |

The detector defect $D$ is the weighted loss of squared transverse contrast across its POVM effects. Tilt $u$ from the equator in the $Z$ direction and independent flagged erasure probability $\epsilon$ give $D=(1-\epsilon)u^2+\epsilon$. The conditional phase $\chi$ measures the part of the two-qubit gate's phase that local energy-basis rotations cannot absorb. Quadratic scaling requires a combined defect of order at most $1/N$. This is an all-trial statement with a calibrated classical phase reference and one fresh bath qubit per use.

Every receiver in the construction uses individual bath and sensor measurements, classical feed-forward, and GHZ probes. The converse applies to arbitrary causal sensor controls and protected ancillary memory with the same fixed local bath measurement. The target is local sensitivity near a known operating point.

| Start here | Contents |
| --- | --- |
| [Scientific account](science/README.md) | Read the complete argument with its assumptions and scope |
| [Local receiver](science/detector-readout.md) and [adaptive converse](science/converse.md) | Follow the construction and sharp tolerance bound |
| [Simultaneous sensing](science/concurrent-sensing.md) | Change the signal timing and track its effect |
| [Learning route](learning/README.md) | Follow the Watrous bridge and 30 milestones |
| [Verification](verification/README.md) and [related work](references/RELATED_WORK.md) | Reproduce finite checks and inspect the proof's dependencies |

## A finite detector phase reference

The [two-call finite-token companion](science/finite-detector-token.md) replaces the bath detector's reference with one aligned quantum token. [Streaming Phase Reference Readout](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout) supplies the causal charge budget. On the fixed two-qubit GHZ probe, the optimal full-record Fisher information goes from 2.208451840839 at width 1 to exactly 500/219 at width 2.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
