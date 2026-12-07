# Model and results

## The experiment

A sensor qubit carries an unknown, common, dimensionless phase $\varphi$ through $e^{-i\varphi Z_S/2}$. It then collides with a fresh equal-gap bath qubit in $\tau=\operatorname{diag}(p,q)$, with $p,q>0$ and $p+q=1$. In the ordered basis $00,01,10,11$ the collision has matrix

```math
U_0=
\begin{pmatrix}
1&0&0&0\\
0&c&s&0\\
0&-s&c&0\\
0&0&0&e^{i\chi}
\end{pmatrix}.
```

Here $c,s>0$ and $c^2+s^2=1$. The sensor output remains quantum. A fixed finite qubit POVM $\{E_m\}$ yields a classical flag from the departing bath qubit. The bath preparation label and purification are unavailable. The apparatus supplies a calibrated classical phase reference, and bath measurements are individual. The same detector is used within an experiment of $N$ calls. Its effects may depend on $N$.

A single-use instrument is $\Lambda_m(\rho)=\operatorname{Tr}_B[(I\otimes E_m) U_0(\rho\otimes\tau)U_0^\dagger]$. For a positive effect, inserting its square root on both sides gives the same partial trace. The output consists of $\Lambda_m(e^{-i\varphi Z/2}\rho e^{i\varphi Z/2})$ and the classical label $m$.

We charge every call, including erasures, and optimize local Fisher information over all sensor-side preparations, causal operations and final measurements. Sensor controls, preparation of entangled probes, classical processing and optional noiseless ancillary memory are supplied. The attaining construction uses $N$ exposed sensor calls in independent GHZ blocks and no protected ancillary memory. The lower bound describes local sensitivity, with the preparation offset available for the known operating point. A global phase estimate would also require resolving aliases.

## The detector defect and the conditional phase

Write $E_m=w_m(I+\mathbf r_m\cdot\boldsymbol\sigma)$, where $w_m=\operatorname{Tr}(E_m)/2$. Ignore zero effects. Then $\sum_m w_m=1$, $\sum_m w_m\mathbf r_m=0$ and $|\mathbf r_m|\le 1$. Let $t_m=|\mathbf r_{m,\perp}|$, $z_m=r_{mz}$, and define

```math
D=\sum_mw_m(1-t_m^2),\qquad \kappa=\sin(\chi/2).
```

Exactly $D=0$ means each nonzero effect is rank-one and equatorial. Measuring a tilted projective axis with $Z$ component $u$ and erasing its outcome with probability $\epsilon$ produces two retained effects and an erasure effect $\epsilon I$, giving $D=(1-\epsilon)u^2+\epsilon$. Classical sign flips of probability $f$ on an equatorial two-outcome detector give $D=4f(1-f)$. Phase jitter with no per-use record reduces the transverse Bloch vector by the magnitude of the first circular moment.

For phase encoding before collision, the canonical matrix covers every nondegenerate number-conserving two-qubit unitary up to a global phase and known local $Z$ rotations. The gauge-invariant phase is the argument of $U_{00,00}U_{11,11}/\det U_{\rm odd}$. Local pre-rotations commute with the signal or preserve the bath state. Local post-rotations redefine measurement axes, with bath transverse magnitudes preserved. The XY exchange family has $\chi=0$. The isotropic partial SWAP $e^{-ig\,\mathrm{SWAP}}$ has $\chi=-2g$ modulo $2\pi$.

## Results

Fix $c,s,p,q$ as above and $0\le\chi_0<\pi$. Uniformly for all fixed finite bath POVMs and $|\chi|\le\chi_0$, the split-encoding optimum is

```math
F_N^\star=\Theta\!\left(N\min\!\left\{N,\frac{1}{D+\kappa^2}\right\}\right),
```

with $1/0=\infty$. The constants are independent of $N$, the number of detector outcomes and the chosen effects. They can depend on the four fixed collision and bath parameters and on $\chi_0$. At $D=\kappa=0$, the exact value is $N^2$. At fixed nonzero $\chi$ the converse is linear even for perfect local detection. The lower bound also holds for fixed nonzero $D$ in the stated uniform interval.

The [receiver](detector-readout.md) proves the lower bound with only local detection at the output. The [converse](converse.md) covers all fixed local bath POVMs and allows adaptive sensor operations. The [concurrent extension](concurrent-sensing.md) keeps the scaling law when signal and exchange act together along its specified Hamiltonian path. It also identifies the leading ideal coefficient. A calibrated zero-signal endpoint alone does not fix that path.

The lower-bound constants need separate treatment at $\chi=\pi$. For example, the unmonitored channel has zero phase sensitivity when $p=q$ and $\chi=\pi$. Pure baths and vanishing or complete exchange also require separate analysis. Bath states fresh and independent of the probe and of earlier baths are assumed in all converses. The simple ideal observable identity holds for arbitrary bath inputs, including correlations independent of the probe.
