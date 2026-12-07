# Project understanding map

This map has 13 background/preliminaries milestones and 17 narrative/innovation milestones. The background connects registers, bath access, channels and local information. The narrative follows the physical receiver, its visibility law, the matching causal bound and the simultaneous-sensing extension. The map belongs to the project and supports a common reading route.

Use the [Watrous bridge](WATROUS_BRIDGE.md) for the targeted anchor reading. The scientific references at each milestone give the authoritative statement or derivation.

| Milestones | Role |
|---|---|
| M01–M05 | Set up the sensor, thermal bath and collision. |
| M06–M13 | Translate the experiment into a flagged channel and local estimation task. |
| M14–M21 | Discover the exact receiver and its attainable tolerance. |
| M22–M26 | Establish the causal bound and match it with the receiver. |
| M27–M30 | Extend the story to a concurrent signal and reconcile the physical scope. |

## Background and preliminaries

### M01 Qubit axes

**Central question.** What do the energy and transverse axes measure?

**Understanding target.** Distinguish energy populations along Z from coherences along X and Y, and explain what a Pauli reflection's two outcomes represent.

**Prerequisites.** Initial milestone.

**Conceptual connection.** The unknown signal rotates a transverse measurement while the energy basis defines the thermal populations.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Model](../science/model.md)

### M02 Joint registers

**Central question.** What are the tensor factors of a collision?

**Understanding target.** Read a two-qubit basis state in sensor-first order and distinguish this tensor product from independent copies of a full collision.

**Prerequisites.** M01.

**Conceptual connection.** The exact readout identity acts on one pair. Its parity version tensors one receiver per probe.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Model](../science/model.md)

### M03 Mixed thermal preparations

**Central question.** What information does a thermal bath provide?

**Understanding target.** Represent a bath as a diagonal mixture with positive populations. Distinguish its physical state from a mathematical preparation label or purification.

**Prerequisites.** M01–M02.

**Conceptual connection.** Both input populations enter the hidden Kraus algebra, even when the outgoing bath is directly measurable.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Model](../science/model.md)

### M04 Phase and exchange ordering

**Central question.** Where does the unknown phase enter?

**Understanding target.** Track a Z rotation before a calibrated exchange, and identify the Hamiltonian family used when the signal instead acts during exchange.

**Prerequisites.** M01–M03.

**Conceptual connection.** The two models agree on the zero-signal collision, which lets one compare the same detector with different signal derivatives.

**Canonical sources.** [Model](../science/model.md) · [Concurrent sensing](../science/concurrent-sensing.md)

### M05 Excitation sectors

**Central question.** Which parts of the two-qubit unitary can exchange energy?

**Understanding target.** Identify the zero-, one-, and two-excitation sectors and interpret the exchange amplitudes and the doubly occupied phase.

**Prerequisites.** M02–M04.

**Conceptual connection.** Separating the one-excitation block from the even states exposes the phase that affects local-readout sensitivity.

**Canonical sources.** [Model](../science/model.md)

### M06 Kraus and isometric descriptions

**Central question.** How does one collision become an open-system channel?

**Understanding target.** Translate unitary evolution with a bath and an unread register into Kraus operators, and compare with an equivalent Stinespring isometry.

**Prerequisites.** M02–M05.

**Conceptual connection.** The same channel will support a direct measurement derivation and a hidden-register proof of the limit.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Converse](../science/converse.md)

### M07 Classical flags and conditional states

**Central question.** What exactly reaches the sensor receiver?

**Understanding target.** Read the trace of a conditional output operator as an outcome probability and keep the normalized conditional state and reported label conceptually distinct.

**Prerequisites.** M02, M06.

**Conceptual connection.** A fixed bath measurement produces a flagged quantum channel. The receiver can use every flag to choose a sensor basis.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Receiver](../science/detector-readout.md)

### M08 Effects and hidden refinements

**Central question.** When does splitting a detector effect preserve the experimental model?

**Understanding target.** Identify the reported effect as the sum of its mathematical components. Explain why exposing the fine outcome would change the available information.

**Prerequisites.** M06–M07.

**Conceptual connection.** A refinement can simplify the converse as long as its fine label stays in the inaccessible register.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Converse](../science/converse.md)

### M09 Detector coordinates

**Central question.** How can one quantify a detector's transverse contrast?

**Understanding target.** Read effect weight and Bloch vector from a positive qubit operator. Identify the transverse length and the constraint imposed by summing the effects to identity.

**Prerequisites.** M01, M07–M08.

**Conceptual connection.** Tilt, mixing of equatorial axes and erasure enter the same weighted deficit through distinct experimental mechanisms.

**Canonical sources.** [Model](../science/model.md) · [Receiver](../science/detector-readout.md)

### M10 Fisher information of a binary fringe

**Central question.** Where does phase sensitivity appear in the recorded distribution?

**Understanding target.** Compute the local Fisher information from two outcome probabilities and their slopes. Relate a working quadrature to a large slope and regular probabilities.

**Prerequisites.** M04, M07.

**Conceptual connection.** Parity reduces a joint readout to a directly interpretable fringe, while its frequency and contrast have separate roles.

**Canonical sources.** [Receiver](../science/detector-readout.md)

### M11 GHZ phase gain and aliasing

**Central question.** What does a block of k entangled sensors change?

**Understanding target.** Identify the relative phase accumulated by the two GHZ components and explain why its k-fold slope concerns local estimation.

**Prerequisites.** M02, M04, M10.

**Conceptual connection.** Large blocks sharpen local fringes and also amplify visibility loss. Periodic fringes can have multiple globally compatible parameters.

**Canonical sources.** [Receiver](../science/detector-readout.md) · [Model](../science/model.md)

### M12 Causal controls and dilation derivatives

**Central question.** How can the converse include adaptive sensor feedback?

**Understanding target.** Replace parameter-independent intermediate controls by isometries on enlarged registers and identify the derivative obtained by differentiating one channel use.

**Prerequisites.** M06–M07, M10.

**Conceptual connection.** The information bound will depend on whether distinct differentiated uses have a surviving overlap.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Converse](../science/converse.md)

### M13 The complete operational question

**Central question.** Which resources are fixed in the optimization?

**Understanding target.** State what N counts, which detector outcomes and sensor controls are available, and what bath data remain hidden. Distinguish fixed exchange from an N-dependent detector family.

**Prerequisites.** M01–M12.

**Conceptual connection.** Combine the physical model, information criterion and allowed receiver into the question answered by the matching bounds.

**Canonical sources.** [Model](../science/model.md)

## Narrative and innovation

### M14 An observable through pure exchange

**Central question.** Which output observable represents the pre-collision X measurement?

**Understanding target.** Follow the exact two-term conjugation of the sensor Pauli observable and interpret the operator multiplying the bath X.

**Prerequisites.** M01–M05, M13.

**Conceptual connection.** The output bath operator can be diagonalized locally. That makes its eigenvalue sufficient to select the sensor reflection.

**Canonical sources.** [Receiver](../science/detector-readout.md)

### M15 One bit and a local parity

**Central question.** Why does the ideal receiver recover the noiseless fringe?

**Understanding target.** Describe the bath X readout, the conditional sensor reflection and the product of local signs, then connect the parity mean to the N-fold GHZ phase.

**Prerequisites.** M10–M11, M14.

**Conceptual connection.** The construction obtains exact ideal information from local measurements and uses every outcome.

**Canonical sources.** [Receiver](../science/detector-readout.md)

### M16 The invariant conditional phase

**Central question.** What collision phase remains after known local rotations?

**Understanding target.** Explain the ratio of even-sector phases to the determinant of the one-excitation block and how it distinguishes pure exchange from isotropic partial SWAP.

**Prerequisites.** M04–M05, M13–M14.

**Conceptual connection.** The phase is invariant under known local rephasings, including a change of the detector's Bloch azimuth.

**Canonical sources.** [Model](../science/model.md)

### M17 One conditioned coherence

**Central question.** How does a general bath effect alter the sensor's transverse signal?

**Understanding target.** Obtain the unnormalized conditional image of the input off-diagonal operator and track the roles of bath temperature and the collision phase in its entries.

**Prerequisites.** M06–M09, M16.

**Conceptual connection.** The conditional coherence is the one-use quantity that multiplies across independent probes.

**Canonical sources.** [Receiver](../science/detector-readout.md)

### M18 A sensor basis from polar decomposition

**Central question.** How can a coherence magnitude become a local measurement?

**Understanding target.** Explain why an eigenbasis of a suitable polar unitary attains the sum of absolute outcome coherences and how that choice depends on the bath flag.

**Prerequisites.** M06–M07, M17.

**Conceptual connection.** The trace-norm calculation becomes an explicit measurement with classical feed-forward.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Receiver](../science/detector-readout.md)

### M19 A visibility bound from detector coordinates

**Central question.** How do many detector outcomes combine into an attainable contrast?

**Understanding target.** Sum the conditioned coherence magnitudes and explain the bound in terms of transverse deficit and the residual conditional phase.

**Prerequisites.** M09, M16–M18.

**Conceptual connection.** The one-use contrast stays close to one when the two imperfections jointly vanish.

**Canonical sources.** [Receiver](../science/detector-readout.md)

### M20 Block length and preparation quadratures

**Central question.** How does the receiver use the full query budget?

**Understanding target.** Explain the two preparation settings and choose a GHZ block size that balances the k-fold phase slope against exponential visibility loss.

**Prerequisites.** M10–M11, M18–M19.

**Conceptual connection.** Independent blocks can cover the N-use budget after a single long block would lose contrast.

**Canonical sources.** [Receiver](../science/detector-readout.md)

### M21 What tilt and erasure cost

**Central question.** How do ordinary detector imperfections enter the law?

**Understanding target.** Obtain the exact detector deficit for a tilted projective basis with independently flagged erasure, then infer the needed tolerance as N grows.

**Prerequisites.** M09, M19–M20.

**Conceptual connection.** An amplitude tilt enters quadratically and a lost flag enters linearly when their probabilities are charged per use.

**Canonical sources.** [Model](../science/model.md) · [Receiver](../science/detector-readout.md)

### M22 Refining a finite detector in the proof

**Central question.** Which rank-one components preserve the detector's transverse coordinates?

**Understanding target.** Describe the two pure effects with common transverse coordinates and opposite polar components, and verify the conditions on their weighted polar moments.

**Prerequisites.** M08–M09, M16.

**Conceptual connection.** The second moment encodes the reported detector deficit, while the first moment cancels an identity term in the gauge.

**Canonical sources.** [Converse](../science/converse.md)

### M23 Isolating the signal in Kraus products

**Central question.** Which local algebra makes a vanishing derivative overlap possible?

**Understanding target.** Track the diagonal Kraus sum and the phased cross product, then explain how their transverse terms cancel to leave a multiple of Z.

**Prerequisites.** M06, M12, M16, M22.

**Conceptual connection.** This calculation connects detector geometry and the conditional phase to a representation of the signal generator.

**Canonical sources.** [Converse](../science/converse.md)

### M24 The cost of the gauge

**Central question.** Why does a small detector or collision error produce a large bound coefficient?

**Understanding target.** Relate weighted Kraus coefficients to the inverse of the sum of squared polar and conditional-phase terms. Identify where positive thermal populations are used.

**Prerequisites.** M03, M12, M22–M23.

**Conceptual connection.** The gauge norm exposes a crossover scale and also identifies why purely prepared baths require a different uniformity argument.

**Canonical sources.** [Converse](../science/converse.md)

### M25 Cancellation through an adaptive receiver

**Central question.** How does the one-call gauge control an arbitrary sequence?

**Understanding target.** Use the vanishing derivative contraction at the later differentiated call to eliminate the cross term between two uses, and bound the remaining diagonal contributions.

**Prerequisites.** M12, M23–M24.

**Conceptual connection.** The upper bound applies to causal sensor control and additional protected memory during the experiment.

**Canonical sources.** [Converse](../science/converse.md)

### M26 The matching tolerance law

**Central question.** Where does the optimum change from quadratic to linear behavior?

**Understanding target.** Combine the finite-block receiver, the adaptive bound and the noiseless query bound. Explain the critical scale in N and the exact ideal endpoint.

**Prerequisites.** M15, M20–M21, M24–M25.

**Conceptual connection.** The construction establishes that the detector and gate requirements have the same order as the converse.

**Canonical sources.** [Model](../science/model.md) · [Receiver](../science/detector-readout.md) · [Converse](../science/converse.md)

### M27 The derivative during exchange

**Central question.** Which part of the simultaneous signal survives the ideal receiver?

**Understanding target.** Express the derivative using the collision-frame average of the signal generator. Identify why its sensor Z coefficient is the recovered local phase slope.

**Prerequisites.** M04–M05, M14, M26.

**Conceptual connection.** The ideal detector supports quadratic information with leading coefficient A², where A = (1 + cos(g) sin(g)/g)/2 is the time-averaged sensor contribution in the specified exchange path.

**Canonical sources.** [Concurrent sensing](../science/concurrent-sensing.md)

### M28 Robustness with a concurrent signal

**Central question.** What changes in the tolerance proof when the signal and exchange overlap?

**Understanding target.** Trace how the effective signal generator enters the adaptive gauge and how the near-ideal local receiver maintains a nonzero fringe slope.

**Prerequisites.** M20, M24–M27.

**Conceptual connection.** The same detector and gate tolerance order can survive a different timing model, while the ideal slope depends on how the Hamiltonian acts.

**Canonical sources.** [Concurrent sensing](../science/concurrent-sensing.md) · [Converse](../science/converse.md)

### M29 Which comparisons are operationally matched?

**Central question.** How does a finite collision relate to continuous monitoring and channel-estimation theory?

**Understanding target.** Distinguish physical qubit-output access, bosonic homodyne detection, and mathematical purification. Attribute the channel-gauge method and identify which collision estimates are established here.

**Prerequisites.** M13, M26–M28.

**Conceptual connection.** The scope and provenance explain which established results transfer and which require the present detector-specific identities.

**Canonical sources.** [Research attribution](../references/RELATED_WORK.md) · [Model](../science/model.md)

### M30 Synthesize the resource story

**Central question.** What can an experiment gain from collecting a thermal output?

**Understanding target.** Explain the ideal one-bit recovery, the two independent sources of loss, the matching order for optimized local information, and the roles of temperature, calibration and signal timing.

**Prerequisites.** M14–M29.

**Conceptual connection.** Integrate the mechanism, detector tolerance and causal converse into one scientific answer, and locate collective bath readout and global phase estimation outside the established scope.

**Canonical sources.** [Model](../science/model.md) · [Receiver](../science/detector-readout.md) · [Converse](../science/converse.md) · [Concurrent sensing](../science/concurrent-sensing.md) · [Research attribution](../references/RELATED_WORK.md)

**Finite-reference application.** Read the [relational phase bridge](FINITE_TOKEN_BRIDGE.md) and [two-collision comparison](../science/finite-detector-token.md). For the fixed GHZ probe, explain why the two-sign record, its terminal-charge refinement and the binary sensor parity have different Fisher information.
