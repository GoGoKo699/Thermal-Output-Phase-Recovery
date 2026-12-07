# Scientific account

A finite-temperature collision can hide an input phase in correlations between the departing bath qubit and the retained sensor. This account determines how accurately the bath qubit must be measured to recover the phase using local readout.

1. [Model and results](model.md) states the channel, detector, resource budget and theorems.
2. [Detector and readout](detector-readout.md) constructs the local GHZ receiver and proves its Fisher information.
3. [Causal converse](converse.md) isolates the generator in a hidden Kraus representation and proves the optimal scaling.
4. [Simultaneous sensing and exchange](concurrent-sensing.md) proves the same tolerance law during the specified Hamiltonian and derives its ideal coefficient.

The [related-work account](../references/RELATED_WORK.md) records attribution and closest comparisons. The [verifier](../verification/README.md) checks finite matrix and measurement examples.

[Finite detector phase token](finite-detector-token.md) studies two fixed GHZ calls with one detector reference state, causal charge-span caps and joint sensor readout.
