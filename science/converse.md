# Adaptive converse from the hidden Kraus record

We use a flagged channel dilation and the channel-extension argument of [Zhou and Jiang](../references/RELATED_WORK.md). The model-dependent step is a generator identity whose gauge cost controls the detector and gate tolerance.

## Hidden refinement

For each effect $E_m=w_m(I+\mathbf r_m\cdot\boldsymbol\sigma)$, split its Bloch vector between two pure vectors with the same transverse component and with $Z$ coordinates $z=\pm\sqrt{1-x^2}$, where $x=|\mathbf r_{m,\perp}|$. This is a convex decomposition because $|z_m|\le\sqrt{1-x^2}$. At $x=1$ one component suffices. Use weights $\lambda_l$ on normalized rank-one projectors for the refined outcomes so that

```math
\sum_l\lambda_l=2,\quad
\sum_l\lambda_l z_l=0,\quad
\sum_l\lambda_l z_l^2=2D,\quad
\sum_l\lambda_l x_l^2=2(1-D).
```

The refinement label and the initial bath basis label both belong to the hidden dilation. The detector exposes only its original flag. A row $(a,b)$ defining a normalized rank-one projector gives the unweighted sensor Kraus matrices

```math
K_0=\begin{pmatrix}a&sb\\0&ca\end{pmatrix},\qquad
K_1=\begin{pmatrix}cb&0\\-sa&e^{i\chi}b\end{pmatrix}.
```

The actual matrices have factors $\sqrt{\lambda_l p}$ and $\sqrt{\lambda_l q}$. Let $z=|a|^2-|b|^2$, $x=2|\bar a b|$, and $t=\arg(\bar a b)+\chi/2$. Any phase convention at $x=0$ suffices. Put $J=K_0^\dagger K_0+K_1^\dagger K_1$ and $Q=e^{-it}K_0^\dagger K_1$.

## Isolating the signal generator

Write $Y_t$ for the reflection with upper off-diagonal $-i e^{it}$ and zero diagonal. Direct multiplication yields

```math
J-I=s^2zZ+s x\kappa Y_t,\qquad
(Q-Q^\dagger)/i=-c x\kappa Z+c s zY_t.
```

Combining the two identities cancels $Y_t$:

```math
z(J-I)-\frac{x\kappa}{c}\frac{Q-Q^\dagger}{i}
=(s^2z^2+x^2\kappa^2)Z.
```

After weighting by $\lambda_l$ and summing, the identity term vanishes and the right side becomes $S Z$, where $S=2[s^2D+\kappa^2(1-D)]$. On $D\in[0,1]$ and $|\kappa|\le1$, $S$ is bounded above and below by positive multiples of $D+\kappa^2$ for fixed $s>0$.

When $S>0$, take the hidden-space gauge $h$ block diagonal on the index $l$, with its two-by-two block

```math
h_l=\frac1{2S}
\begin{pmatrix}
z/p & i x\kappa e^{-it}/(c\sqrt{pq})\\
-i x\kappa e^{it}/(c\sqrt{pq}) & z/q
\end{pmatrix}.
```

For the flagged Stinespring isometry $V$, the hidden-space expectation is $V^\dagger h V=Z/2$. The gauge block satisfies $\lVert h_l\rVert ^2\le C(z_l^2+x_l^2\kappa^2)/S^2$, with $C$ fixed by $c,p,q$. For each $l$, the positive operator from the weighted Kraus pair is at most $\lambda_l I$, since each contraction with a normalized bath-output row has norm at most one. Hence

```math
\|V^\dagger h^2V\|\le C'\,(D+\kappa^2)^{-1}.
```

## Many causal calls

The parameter-dependent dilation $e^{i\varphi h}V e^{-i\varphi Z/2}$ implements the same received channel. At zero its derivative $\dot V$ satisfies $V^\dagger\dot V=0$ and $\dot V^\dagger\dot V=V^\dagger h^2V-I/4$. The argument can be centered at any operating phase because the phase acts on the input and the generator commutes with its own evolution.

Purify all parameter-independent adaptive sensor operations and defer discarding. In the final state derivative, pair terms with differentiated calls at different times. Cancel the common later isometries. At the later differentiated call the contraction is $V^\dagger\dot V=0$ or its adjoint. Earlier memory and records act through identities on this contraction. All cross terms vanish, so the derivative norm squared is at most $N\lVert \dot V^\dagger\dot V\rVert $. The purified-state Fisher information is at most four times that norm squared and upper-bounds the information of the received output or any readout.

Without a gauge, each call contains one input rotation with derivative norm $1/2$. The triangle inequality gives the general $N^2$ bound. Combining yields the optimal order together with the [local receiver](detector-readout.md). The proof uses the actual local measurement and does not grant a coherent bath link to the receiver.
