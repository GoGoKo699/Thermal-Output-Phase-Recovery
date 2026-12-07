# Simultaneous sensing and exchange

The detector tolerance law persists when phase accumulates during the collision for a concrete Hamiltonian path. With ideal detection and no conditional phase, the best leading coefficient is

```math
\lim_{N\to\infty}\frac{F_N^{\mathrm{opt}}(0)}{N^2}
=\left[\frac12+\frac{\sin(2g)}{4g}\right]^2.
```

Here $g$ is the exchange angle over one unit of interrogation time. The coefficient accounts for the part of the signal retained while the excitation moves between the two qubits.

## Hamiltonian and channel

Use the bath state, detector and charged channel calls from [the model](model.md). On the one-excitation sector in the ordered basis $|01\rangle,|10\rangle$, let $Y_{\rm odd}$ denote the Pauli $Y$. It vanishes on the even sector. In one unit of time the unitary is

```math
U_\omega=\exp[-i(H_0+\omega Z_S/2)],\qquad
H_0=-gY_{\rm odd}-\chi|11\rangle\langle11|,\qquad
0\lt g\lt\frac{\pi}{2}.
```

The local operating point is $\omega=0$. Define $c=\cos g$, $s=\sin g$, $\gamma=s/g$ and $\kappa=\sin(\chi/2)$. For $r=\sqrt{g^2+(\omega/2)^2}$, the block on the one-excitation sector is

```math
U_{\omega,\mathrm{odd}}=
\begin{pmatrix}
a(\omega)&b(\omega)\\
-b(\omega)&\overline{a(\omega)}
\end{pmatrix},\quad
a(\omega)=\cos r-i\frac{\omega}{2}\frac{\sin r}{r},\quad
b(\omega)=g\frac{\sin r}{r}.
```

The even-sector amplitudes are $e^{-i\omega/2}$ and $e^{i\chi+i\omega/2}$. In particular, $a(0)=c$, $b(0)=s$, $a'(0)=-i\gamma/2$ and $b'(0)=0$.

For every fixed full-rank bath and exchange angle, uniformly over all finite bath POVMs and $|\chi|\le \chi_0\lt \pi$, the optimum is

```math
F_N^{\mathrm{opt}}(0)
=\Theta\!\left(
N\min\left\{N,\frac{1}{D+\kappa^2}\right\}
\right),
\qquad
D=\sum_m w_m(1-r_{mx}^2-r_{my}^2).
```

As in [the split-phase model](model.md), the detector is fixed within a run and may depend on $N$. The upper bound covers protected memory and arbitrary causal sensor controls. The construction uses GHZ blocks and local measurements.

## Constructing the receiver

Let $z_m=(E_m)_{10}=|z_m|e^{i\psi_m}$ and choose any $\psi_m$ when $z_m=0$. The unnormalized sensor operator conditioned on bath outcome $m$ for the input $|0\rangle\langle1|$ is

```math
B_m(\omega)=e^{-i\omega/2}
\begin{pmatrix}
p b(\omega) z_m
&
a(\omega)\big[p(E_m)_{00}+q e^{-i\chi}(E_m)_{11}\big]\\
0&-q e^{-i\chi}b(\omega) z_m
\end{pmatrix}.
```

This follows by applying $U_\omega$ separately to the initial bath states $|0\rangle$ and $|1\rangle$, then contracting the bath output with $E_m$. After outcome $m$, measure the sensor reflection

```math
W_m=\begin{pmatrix}s&c e^{-i\psi_m}\\c e^{i\psi_m}&-s\end{pmatrix}.
```

Its eigenvalues are $\pm1$. The one-call complex transfer is

```math
\begin{aligned}
T(\omega)
&=\sum_m e^{-i\psi_m}\mathrm{Tr}(W_m B_m(\omega))\\
&=e^{-i\omega/2}(p+q e^{-i\chi})
\big[c\,a(\omega)+s\,b(\omega)\ell\big],
\qquad \ell=\sum_m |(E_m)_{10}|.
\end{aligned}
```

The second line uses $\sum_m E_m=I$. Write $t_m=\sqrt{r_{mx}^2+r_{my}^2}$, so that $\ell=\sum_m w_m t_m$. Since $0\le t_m\le1$ and $\sum_m w_m=1$, one has $D/2\le 1-\ell\le D$. Also

```math
|T(0)|=(c^2+s^2\ell)\sqrt{1-4pq\,\kappa^2},\qquad
\frac{T'(0)}{T(0)}
=-\frac{i}{2}\left(1+\frac{c\gamma}{c^2+s^2\ell}\right).
```

The visibility satisfies $1-|T(0)|=\Theta(D+\kappa^2)$ and $|T(0)|\ge c^2\cos(\chi_0/2)$. These bounds hold because $1-\sqrt{1-4pq\,\kappa^2}$ is between $2pq\,\kappa^2$ and $4pq\,\kappa^2$. The magnitude of the phase slope is at least $1/2$.

Prepare a $k$-sensor GHZ block with relative phase $\beta$ in $|0^k\rangle+e^{i\beta}|1^k\rangle$. Choose $\beta$ uniformly from four quadratures and retain it. For its flags $\mathbf m$, multiply the $W_{m_j}$ outcomes to get parity $Y$. The bounded complex score $Y e^{i\beta-i\sum_j\psi_{m_j}}$ has expectation $T(\omega)^k/2$. The phase average cancels both the input-diagonal contributions and the harmonic with the opposite sign. At the nominal phase, take the imaginary quadrature of this score after compensating its known phase. Its variance is at most one and the magnitude of the expectation slope is at least $k|T(0)|^k/4$. The classical information inequality gives per-block Fisher information at least $k^2|T(0)|^{2k}/16$. Independent blocks of size $k$ of order $\min\lbrace N,(D+\kappa^2)^{-1}\rbrace $ give the claimed rate. This is a phase-cycled implementation of [the local readout](detector-readout.md).

## Adaptive converse

Let $V_\omega$ be the flagged Stinespring isometry, including the bath purification and the hidden labels of a Kraus representation of the fixed detector. Completeness of the detector gives

```math
iV_0^\dagger V'_0
=\mathrm{Tr}_B\!\left[(I\otimes\mathrm{diag}(p,q))K\right],
\qquad K=iU_0^\dagger U'_0.
```

This contraction is independent of the detector. From the block derivative above, $K$ has even eigenvalues $1/2,-1/2$ and odd block $(\gamma/2)(cZ_{\mathrm{odd}}+sX_{\mathrm{odd}})$. The cross term vanishes under the thermal partial trace. Therefore

```math
iV_0^\dagger V'_0=A Z_S/2+(1-A)(p-q)I/2,\qquad
A=\frac{1+c\gamma}{2}.
```

When $D+\kappa^2>0$, let $h$ be the hidden Kraus gauge from [the converse for split encoding](converse.md), with $V_0^\dagger hV_0=Z_S/2$ and $\lVert V_0^\dagger h^2V_0\rVert =O((D+\kappa^2)^{-1})$. Rephase the hidden space with the gauge $A h+(1-A)(p-q)I/2$. The new derivative has zero contraction with $V_0$. The Duhamel integral for $U'_\omega$ bounds the ungauged $\lVert V'_0\rVert $ by $1/2$. Thus the squared norm of the new derivative is $O((D+\kappa^2)^{-1})$. In a purified adaptive circuit, derivative insertions at different calls have zero overlap by contraction at the later insertion. Adding their squared norms yields $O(N/(D+\kappa^2))$. The ungauged derivative and the triangle inequality also give $F_N^{\rm opt}(0)\le N^2$.

## Exact leading coefficient with ideal detection

Remove the scalar part of $iV_0^\dagger V'_0$ by an overall phase and decompose the resulting derivative as $-iV_0 A Z_S/2+R$, with $V_0^\dagger R=0$ and $\lVert R\rVert \le1/2$. The $R$ insertions in an adaptive purification are pairwise orthogonal, so their sum has norm at most $\sqrt N/2$. The other insertions have total norm at most $NA/2$. The resulting finite upper bound is $F_N^{\mathrm{opt}}(0)\le(NA+\sqrt N)^2$.

For an ideal $X$ bath detector at $\chi=0$, the signed sensor parity at nominal quadrature attains $A^2N^2$. The sign convention of $W_m$ in this section absorbs the bath sign into the classical score. The same leading coefficient holds for each finite rank-one equatorial POVM. To see this, set $\delta=p-q$ and keep the entire tuple of bath flags and sensor signs. For a single flag $m$ and sign $y=\pm1$, the input-diagonal probabilities at zero coincide and equal $P_{m,y}=w_m(1+ys\delta)/2$. Both diagonal derivatives vanish. The conditional coherence and its derivative are

```math
C_{m,y}(0)=\frac{w_m e^{i\psi_m}}{2}(s\delta+y),\qquad
C'_{m,y}(0)=-\frac{i w_m e^{i\psi_m}}{4}
\big[s\delta+y(1+c\gamma)\big].
```

Thus $|C_{m,y}(0)|=P_{m,y}$ and the local phase slope is $\eta_y=(1+c\gamma/(1+ys\delta))/2$. For a tuple the slopes add. Average the information of two known preparation offsets differing by $\pi$, chosen so that all supported tuples have positive probability at the nominal phase. A tuple with baseline $P_j$ and phase slope $\sum_i\eta_{y_i}$ then contributes $P_j(\sum_i\eta_{y_i})^2$. Under the product baseline, $\mathbb E[\eta_y]=A$. Hence the fine record has $N^2A^2+N\mathrm{Var}(\eta_y)$ Fisher information and attains the asserted leading coefficient.

The simultaneous theorem is local at zero detuning for the specified time-independent Hamiltonian and full-rank bath. A different continuous collision can have the same zero-detuning endpoint gate and a different integrated signal generator. Extending the theorem to that path requires analyzing its derivative.
