# From a quantized phase reference to thermal readout

The two-call comparison draws its reference-frame background from Bartlett, Rudolph and Spekkens, *Reference frames, superselection rules, and quantum information*, Reviews of Modern Physics 79, 555–609 (2007), [open revision v3](https://arxiv.org/abs/quant-ph/0610030v3). Use the [Watrous bridge](WATROUS_BRIDGE.md#one-reference-and-two-budgets) for the channel and measurement tools shared by both token problems.

| Reading in the review | Apply to the two-collision experiment |
| --- | --- |
| [§§ II.B–C](https://arxiv.org/pdf/quant-ph/0610030#page=4) | Twirl the detector registers over a common phase and keep the coherence within each total charge. |
| [§ IV.A.1](https://arxiv.org/pdf/quant-ph/0610030#page=21) | Represent the phase standard as a supplied two-level token. Identify the phase coherences available without another reference. |
| [§ VI.A.2](https://arxiv.org/pdf/quant-ph/0610030#page=44) | Form a relational measurement of the bath and token in a fixed total-charge sector. |

Connect M06–M13 to the [conditional sensor score](../science/finite-detector-token.md#state-and-local-score). Each bath effect selects a subnormalized sensor state, so all windows and terminal flags enter the weighted SLD calculation. Connect M14–M21 to the [separate parity comparison](../science/finite-detector-token.md#coarse-parity). The [causal reduction](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/main/science/thermal-token.md#causal-reduction) supplies the physical interpretation of the cap on charge retained between the collisions.

For M28–M29, now let the token grow. Imagine measuring the total detector charge but keeping both GHZ branches coherent inside each sector. When the two resulting charge distributions barely overlap, that measurement can almost identify the input branch, and little phase information survives. The [many-output receiver](../science/detector-span.md#a-receiver-with-a-terminal-charge-record) uses a ladder with separated groups of occupied charges so that some sectors can be reached from either branch. Reading the final charge tells the receiver which parity records carry the signal. In the [balanced example](../verification/README.md#one-reference-across-many-outputs) at two calls, the same parity data give more information when that charge accompanies them.
