# Scientific account

A thermal collision can hide an input phase in correlations between the departing bath qubit and the retained sensor. These pages ask what can be recovered from sensor measurements and classical reports from a bath detector. The sensor laboratory has a calibrated phase reference throughout. Every result concerns local Fisher information with all trials counted.

## Calibrated local bath measurements

1. [Model and results](model.md) defines the channel, detector, resource budget and uniform regime.
2. [Detector and readout](detector-readout.md) constructs the local GHZ receiver and proves its Fisher information.
3. [Causal converse](converse.md) isolates the generator in a hidden Kraus representation and proves the optimal scaling.
4. [Simultaneous sensing and exchange](concurrent-sensing.md) proves the tolerance law during a specified Hamiltonian evolution and derives its ideal coefficient.

## One detector phase token

For phase encoding before pure exchange, replace the detector's classical reference by an aligned quantum state. The incoming phase resource and the outgoing charge that the apparatus can store are two separate budgets.

* [Two thermal outputs](finite-detector-token.md) fixes the token and optimizes the detector under two interarrival memory caps.
* [One reference for many outputs](detector-span.md) varies the initial charge span and permits growing memory. The [adaptive bound](detector-span.md#adaptive-upper-bound) prices the initial reference once. The [fixed GHZ analysis](detector-span.md#a-charge-bound-for-the-full-ghz-state) explains which charge sectors can carry information and when a sequence of local measurements reaches the global bound asymptotically.

The [related-work account](../references/RELATED_WORK.md) records attribution and closest comparisons. The [verifiers](../verification/README.md) check finite matrix and measurement examples.
