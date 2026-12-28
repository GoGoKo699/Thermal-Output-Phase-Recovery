# From Watrous to thermal-output phase recovery

The single educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The section numbers refer to the author's standard-layout prepublication manuscript, dated January 2018 in its preface. The author identifies April 2018 as the book's publication month. [Author's manuscript index](https://cs.uwaterloo.ca/~watrous/TQI/) · [Manuscript front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf)

## Targeted reading

| Reading | What to bring to the collision model |
|---|---|
| §§1.1.2–1.1.3, tensor products and operator norms | Represent sensor and bath on separate tensor factors. Use the spectral decomposition and operator/trace-norm duality when turning an output coherence into an actual sensor measurement. [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) |
| §§2.1.2–2.1.3, states, reductions and purifications | Treat the bath as a mixed state, trace out registers, and distinguish a mathematical purification from an accessible preparation record. [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| §§2.2.1–2.2.2, channels and channel representations | Express the same output map using Kraus operators or a Stinespring isometry. Track which Kraus labels are inaccessible and why a gauge on them leaves output statistics intact. [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| §§2.3.1–2.3.2, measurements and classical outputs | Apply the Born rule to each positive effect, then keep a classical label next to the retained quantum state. Treat erasure as one reported effect. [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| §6.1.3, separable and LOCC measurements | Place the one-way receiver within the elementary picture of local measurements with classical communication. Each sensor basis depends on its own bath record. [Chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) |

## Translate the registers and maps

| Watrous notation | Project notation and role |
|---|---|
| $`\mathcal X\otimes\mathcal Y`$ | Sensor and physical bath spaces. Their factors remain distinct from a hidden index used to purify the thermal state. |
| $`\mathrm{Tr}_{\mathcal Y}`$ | Trace out the bath after its measurement. Retain the corresponding classical label and conditional sensor operator. |
| $`\mu(m)`$ | Bath detector effect $`E_m=w_m(I+\mathbf r_m\cdot\boldsymbol\sigma)`$. |
| $`\Phi(X)=\sum_a A_a X A_a^\dagger`$ | Channel with Kraus operators indexed by bath input and fine bath measurement component. The reported outcome is a separate output register. |
| $`\Phi(X)=\mathrm{Tr}_{\mathcal Z}(VXV^\dagger)`$ | Stinespring description of the same channel. The Hermitian gauge for the converse acts on $`\mathcal Z`$, which contains inaccessible labels. |
| $`\lVert A\rVert_1`$ | Trace norm of the conditioned coherence $`B_m`$. A polar unitary exposes its magnitude through a single-sensor eigenbasis measurement. |

## Work through one collision

For pure exchange the key identity conjugates a sensor-only observable into a sum with a single bath Pauli operator,

```math
U(X_S\otimes I_B)U^\dagger=cX_S\otimes I_B+sZ_S\otimes X_B.
```

In the $`X_B`$ eigenbasis this is already block diagonal. The bath outcome $`m`$ selects the sensor reflection $`cX_S+msZ_S`$. Since $`X_S`$ and $`Z_S`$ anticommute and $`c^2+s^2=1`$, that reflection squares to the identity and can be measured projectively. The combined apparatus reproduces the input sensor's $`X_S`$ measurement, for an arbitrary bath state. A product of these reflections recovers the GHZ parity fringe. The [receiver derivation](../science/detector-readout.md) works out both this exact case and a general detector.

For a tilted detector with polar component $`u`$, the squared transverse length is $`1-u^2`$. If a fraction $`\epsilon`$ of records erases independently, the erasure effect is $`\epsilon I`$, whose Bloch vector vanishes. In the project quantity $`D=\sum_m w_m(1-|\mathbf r_{m,\perp}|^2)`$, the un-erased outcomes therefore contribute $`(1-\epsilon)u^2`$ and the erasure outcome contributes $`\epsilon`$. This is how ordinary detector parameters enter the exact scaling statement. [Model and theorem](../science/model.md)

## Bridge to the proof

The textbook gives the channel and measurement machinery. For the calibrated detector, three additional steps belong to this project.

1. Propagate the GHZ coherence through the flagged collision. A block of $`k`$ sensors produces a fringe with phase $`k\varphi`$. The conditional trace norms determine how much of that fringe the local receiver can read. Fisher information uses its local probability slopes, with all measurement branches included. [Conditional readout](../science/detector-readout.md)
2. Differentiate a family of Stinespring isometries. A unitary on hidden Kraus labels leaves the channel unchanged. Choose its derivative to remove the overlap between ordinary and differentiated uses. An explicit collision-dependent gauge bounds the information even with adaptive sensor controls. The general channel-estimation machinery is credited separately in the research references. [Adaptive converse](../science/converse.md) · [Research attribution](../references/RELATED_WORK.md)
3. For sensing during exchange, differentiate the collision propagator itself. The signal generator in the collision frame is an average of its conjugates. In the pure-exchange, ideal-detector case, the coefficient of $`Z_S`$ in that average gives the exact recovered phase slope. [Simultaneous sensing](../science/concurrent-sensing.md)

Use the [milestone map](MILESTONES.md) to connect these steps into the resource story.

## One reference and two budgets

Return to the purifications and channel representations in §§2.1.2–2.2.2. Add a token register to the detector. Its initial coherent state provides a direction in the equatorial plane. Its final charge can also be measured. These are different resources. A detector initially supplied with charges 0 and 1 can store charges 0, 1 and 2 after one bath arrives.

For [M28](MILESTONES.md#m28-one-shared-phase-reference), purify the incoming thermal qubit with a second qubit carrying the same classical charge label. A rotation on the hidden label disappears under partial trace. A rotation of the physical bath need not disappear. In the [adaptive proof](../science/detector-span.md#adaptive-upper-bound) it is accompanied by a common rotation of the initial token and every other output. Covariance carries this rotation through each detector operation, leaving neutral reports unchanged. This is why the initial token contributes only one derivative term.

For [M29](MILESTONES.md#m29-the-ghz-staircase), apply the measurement rule from §2.3 after a projection onto one total detector charge.
Suppose the two orthogonal GHZ branches in the purified upper bound reach this sector with probabilities $`x`$ and $`y`$. With equal initial weights, the sector has probability $`(x+y)/2`$. Within it the normalized branch weights are $`x/(x+y)`$ and $`y/(x+y)`$. The phase generator takes values 0 and $`N`$, so its conditional variance is $`N^2xy/(x+y)^2`$. Multiply by four and the sector probability to get $`N^2 h(x,y)`$. A sector reached by only one branch carries no phase signal. The [packet construction](../science/detector-span.md#why-the-limit-is-a-staircase) shows how local sensor readings achieve this bound asymptotically on overlapping sectors.
