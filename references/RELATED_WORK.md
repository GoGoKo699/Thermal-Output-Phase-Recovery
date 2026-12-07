# Related work and proof dependencies

## Channel-estimation method

Zhou and Jiang characterize asymptotic quantum-channel estimation with a Hamiltonian-in-Kraus-span criterion and channel-extension gauge optimization. Their framework supplies the general bound relating an orthogonalized dilation derivative to linear information in the number of calls. The project constructs the gauge for the physical bath-output detector, evaluates its cost as the detector and collision approach ideality, and matches that cost with a local measurement. [Zhou and Jiang, PRX Quantum 2, 010343 (2021)](https://doi.org/10.1103/PRXQuantum.2.010343)

Watrous supplies the linear algebra, channel representations and measurement identities used in the learning sequence. The book's state, partial-trace, Kraus and dilation material makes the actual accessible and hidden registers explicit. The proof applies those tools to the specified collisions. [Watrous, The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/)

## Monitoring and thermal environments

Albarelli, Rossi, Tamascelli and Genoni show that efficient continuous monitoring can recover Heisenberg scaling for Markovian dephasing and transverse noise. Their dephasing example gives an efficiency crossover. The model here instead uses excitation-preserving qubit collisions with a full-rank mixed input bath. The result quantifies jointly the defect of an arbitrary fixed local bath POVM and a two-qubit gate phase. [Albarelli et al., Quantum 2, 110 (2018)](https://doi.org/10.22331/q-2018-12-03-110)

Genoni, Mancini, Wiseman and Serafini distinguish observing the physical thermal output from observing its purification in quantum filtering. O’Connor, Albarelli and Genoni derive a measured and unmeasured decomposition for continuous homodyne observation of a squeezed thermal environment and evaluate the information rate for a driven atom. These works motivate explicit tracking of which bath degrees of freedom are accessible. The present result concerns optimal local information across many fixed-strength qubit collisions and supplies a discrete sensor-and-bath receiver and matching converse. [Genoni et al., PRA 90, 063826 (2014)](https://doi.org/10.1103/PhysRevA.90.063826) · [O’Connor et al., arXiv:2610.37438, Sec. IV](https://arxiv.org/html/2610.37438v1#S4)

Trendelkamp-Schroer, Helm and Strunz study environment-assisted reversal of single-qubit phase damping, including initially mixed environments. Restoring an arbitrary quantum state requires more than recovering a phase-sensitive observable. In this project the ideal receiver measures one pre-collision observable exactly and its noisy version gives an optimal-order metrological guarantee. [Trendelkamp-Schroer et al., PRA 84, 062314 (2011)](https://doi.org/10.1103/PhysRevA.84.062314)

## Related project

Collective Homodyne Metrology considers vacuum amplitude damping, coherent spatial collection and continuous or binned monitoring. Its protocol protects sensitivity by controlling a collective readout with noiseless auxiliary systems. Thermal Output Phase Recovery considers fresh mixed qubit baths, independent individual measurements and a fixed nondegenerate collision angle, with sensor-local readout attaining the tolerance law. Access to a common optical mode and access to individual bath qubits describe distinct hardware interfaces. [Collective Homodyne Metrology](https://github.com/GoGoKo699/Collective-Homodyne-Metrology)
