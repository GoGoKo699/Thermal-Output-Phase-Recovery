# One phase reference for many thermal outputs

How large a phase reference must the detector bring to recover quadratic sensitivity? One reference whose initial charge span grows linearly with the number of uses suffices. A smaller token still helps when the receiver matches the length of a GHZ block to the available span. Insisting on a single GHZ state across every call creates a much sharper threshold.

## Two optimizations

Use the [phase-first collision](model.md) with pure exchange $`\chi=0`$, fixed $`0\lt t=s^2\lt1`$, $`c^2=1-t`$ and fresh independent baths with fixed populations $`p,q\gt0`$. Write $`Q=|1\rangle\langle1|`$ for one qubit's charge. Up to a scalar phase the encoding is $`e^{i\varphi Q}`$. The sensor laboratory keeps its calibrated phase standard. We optimize **local Fisher information** at a known operating point, counting all $`N`$ calls and every trial.

The bath detector gets one aligned, initially independent state on an integer charge ladder of span at most $`L`$. A shift of origin places its support in $`0,\ldots,L`$. Mixed states and degeneracies are allowed. Every detector instrument is covariant under a common charge rotation, with invariant additional inputs and neutral classical flags. Thus rotating all its quantum inputs rotates its residual state while preserving all flag probabilities. It receives only the departing baths and classical controls, and sends only classical records. No additional phase standard, shared quantum resource or separate quantum link is available to the detector.

Quantum memory at the detector can grow. The explicit construction uses one ladder of span at most $`L+j`$ after $`j`$ arrivals, one binary flag per arrival, and a terminal charge record. Its maximum **interarrival** span is at most $`L+N-1`$. The [two-call problem](finite-detector-token.md) fixes the input token and varies precisely that interarrival constraint. Here we vary the input token and allow enough memory to keep the arriving charge.

**Optimized probes.** Allow arbitrary causal sensor strategies with protected memory and classical feedback. The optimal information obeys

```math
F^\star_{N,L}=\Theta\!\left(\min\{N^2,N+L^2\}\right).
```

The constants depend only on the fixed collision and thermal parameters. In particular the token can improve the order beyond linear once its span grows faster than $`\sqrt N`$.

**Fixed full GHZ probe.** Each of the $`N`$ sensors in one GHZ state goes through its phase and collision without intervention on the remaining inputs. Optimize the token, detector and readout, allowing joint sensor measurements. For the optimal information $`F^{\mathrm{GHZ}}_{N,L}`$, if $`L/(tN)\to r`$ with $`r`$ finite and nonintegral, then

```math
\begin{aligned}
\frac{F^{\mathrm{GHZ}}_{N,L}}{N^2}&\longrightarrow H_m,\qquad m=\lfloor r\rfloor,\\
H_m&=\max_{w_0+\cdots+w_m=1,\ w_j\ge0}
 \sum_{j=1}^m h(w_j,w_{j-1}),\\
h(x,y)&=\frac{2xy}{x+y},\qquad h(0,0)=0 .
\end{aligned}
```

The first three limiting plateaus are $`0`$, $`1/2`$ and $`12-8\sqrt2`$. To obtain the third, average the two endpoint weights by symmetry and concavity, then maximize $`4b(1-b)/(1+b)`$ over the middle weight $`b`$. The integer boundaries require separate care. We give the width of the first transition below.

For example, at $`t=1/2`$ a token spanning $`3N/4`$ charges up to rounding recovers half of the ideal information on the full GHZ probe. A span of $`N/4`$ gives a vanishing fraction there, although the optimized probe still has quadratic information.

## A receiver with a terminal charge record

Prepare the two branches $`|0\rangle^{\otimes N}`$ and $`|1\rangle^{\otimes N}`$ with equal amplitudes and known relative phase $`\beta`$. After encoding, the relative angle is $`\theta=N\varphi+\beta`$. Take a pure token with real nonnegative amplitudes $`a_j`$, extended by zero outside the ladder. For each incoming bath use the [streaming sign instrument](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/main/science/thermal-token.md) with $`g=\pm1`$,

```math
K_g|j,b\rangle=2^{-1/2}g^b|j+b\rangle .
```

Each operator preserves total charge. Summing over the two signs cancels cross terms between distinct bath bits, giving $`\sum_g K_g^\dagger K_g=I`$. Measure the corresponding sensor reflection $`cX+gsZ`$ from the [ideal receiver](detector-readout.md). Keep the parity $`z`$ of the sensor outcomes and the final ladder charge $`k`$. Intermediate signs can be forgotten after use.

For the probability calculation draw independent bits $`b_i`$ of mean $`q`$ and $`u_i`$ of mean $`t`$. Define two coupled outgoing charges

```math
X_0=\sum_i b_i(1-u_i),\qquad
X_1=\sum_i \max(b_i,u_i).
```

Their marginal laws are binomial with parameters $`(N,qc^2)`$ and $`(N,qc^2+t)`$. Their difference is $`\sum_i u_i`$. These bits provide a formula for the receiver and never have to be observed. Set

```math
\begin{aligned}
A_k&=\mathbb E\,a_{k-X_0}^2,\quad B_k=\mathbb E\,a_{k-X_1}^2,\\
C_k&=\mathbb E\,[a_{k-X_0}a_{k-X_1}].
\end{aligned}
```

The joint probabilities and the resulting information at quadrature are

```math
\begin{aligned}
P(k,z)&=\frac{A_k+B_k+2z C_k\cos\theta}{4},\\
\frac{F_{\mathrm{parity}}}{N^2}&=\sum_k\frac{2 C_k^2}{A_k+B_k}.
\end{aligned}
```

Zero denominators contribute zero. To see the coupling, first sum the sensor probabilities over parity. Averaging signs removes pairs of distinct outgoing bath strings. Tracing out the sensors then leaves the two branch populations with equal prior weight. For the parity difference insert one sensor reflection per site. In a matrix element between output bath bits $`b',b''`$, the sign average selects $`cX`$ for equal bits and $`sZ`$ for different bits. Terms within the same GHZ branch vanish because at a fixed input the outgoing sensor bit is determined by the outgoing bath bit. Equal bath bits leave a diagonal sensor matrix element of X, while different bath bits leave an off-diagonal element of Z. Both vanish.

Between the two GHZ branches, the possible outgoing bath pairs and their weights are

| Input bath bit | Unchanged bath, weight $`c^2`$ | Exchanged excitation, weight $`s^2`$ |
|---|---|---|
| 0 | (0, 0) | (0, 1) |
| 1 | (1, 1) | (0, 1) |

In the last entry the negative exchange amplitude cancels the negative diagonal entry of $`Z`$. Multiplying the weights gives precisely the joint distribution of $`X_0,X_1`$. Ending at charge $`k`$ selects the two token amplitudes in $`C_k`$. This proves the probability formula. Taking $`\cos\theta=0`$ by the known preparation offset and summing squared slopes over probabilities gives the information.

If the charge flag is discarded, the fraction becomes $`(\sum_k C_k)^2`$. For a flat token on $`0,\ldots,L`$ and a block of length $`n`$, the visibility is therefore

```math
V_n=\mathbb E\!\left[\max\!\left(0,1-\frac{D_n}{L+1}\right)\right],
\qquad D_n\sim\mathrm{Bin}(n,t).
```

For $`L\ge2`$, take $`n=\min(N,\lfloor L/2\rfloor)`$. Even the largest possible displacement leaves $`V_n\ge1/2`$. This one block gives at least $`n^2/4`$ information. Any remaining calls can use independent sensors. Alternatively, ignoring the baths and sending individual equatorial sensors gives $`Nc^2`$ at quadrature, since the collision attenuates their transverse coherence by $`c`$. Choosing the better strategy proves the lower bound for optimized probes.

## Adaptive upper bound

The same detector reference may enter many successive instruments. Its initial phase uncertainty must be charged once for the whole experiment. The key is a simultaneous rotation that leaves the accessible output unchanged.

Let $`Q_R`$ denote the token charge. Rotate the initial token and each departing bath entering the detector through angle $`-\varphi/t`$, with charge convention $`e^{i\alpha Q}`$. These rotations are a mathematical change of representation. After any classical transcript the rotated experiment differs on the detector memory by the same rotation. This follows inductively from covariance of each outcome map, tensored with the identity on the sensor laboratory. It holds for entangled intermediate states. The classical records and reduced sensor states therefore agree, even with feedback. This step uses the absence of a quantum return link.

Use the purification $`\sqrt p\,|00\rangle_{BE}+\sqrt q\,|11\rangle_{BE}`$ of each incoming bath. Rotate the inaccessible label $`E`$ through $`c^2\varphi/t`$. At the operating point, taken to be zero by a known input adjustment, let $`V`$ be the isometry appending this purification and performing the collision with all these rotations. Pull its derivative back through the collision. The label charge on the initial purification acts as $`Q_B`$, so the derivative is $`iG`$ on the initial sensor and bath, with

```math
\begin{aligned}
G &= Q_S+\frac{c^2}{t}Q_B-\frac{1}{t}U_0^\dagger Q_B U_0\\
  &= -\frac{c}{s}\bigl(|01\rangle\langle10|+|10\rangle\langle01|\bigr).
\end{aligned}
```

The off-diagonal exchange has zero thermal mean, and its square is supported on the one-excitation sector. Consequently

```math
V^\dagger\dot V=0,\qquad
\dot V^\dagger\dot V=\frac{c^2}{t}\,\mathrm{diag}(q,p).
```

Purify the token and all controls. Center the token rotation by a scalar phase so that its derivative has squared norm $`\mathrm{Var}(Q_R)/t^2\le L^2/(4t^2)`$. In the derivative of the whole circuit, any two distinct differentiated factors have zero inner product. Cancel their common later isometries and contract the later differentiated collision with the undifferentiated one. This gives $`V^\dagger\dot V`$ or its adjoint, including when the earlier derivative acted on the token. The pure-state Fisher bound is four times the resulting squared norm. In the original representation each call has generator norm $`1/2`$ after a scalar shift, also giving the noiseless bound. Thus

```math
F^\star_{N,L}\le\min\!\left\{N^2,\frac{L^2}{t^2}
 +4N\frac{c^2}{t}\max(p,q)\right\}.
```

Together with the block receiver this proves the optimized law. The constants need not be uniform as exchange vanishes or becomes complete.

## A charge bound for the full GHZ state

Now fix the full GHZ input. All its collisions can be represented before the readout because operations on earlier outputs commute with later collisions on untouched inputs. Covariance and neutral records make the accessible statistics invariant under rotating the token and all outgoing baths together. Average over that common phase. This operation removes coherence between distinct total detector charges $`k`$ and preserves the states within each charge.

For an upper bound grant a global observer every system in this averaged state, including both purifications. Take $`a_j^2`$ now to be the input charge probabilities of any token. In a sector $`k`$ the two projected branch vectors have squared norms $`A_k,B_k`$ before the common factor $`1/\sqrt2`$. They are orthogonal. In an inner product the initial thermal labels must match. Matching the token and outgoing bath basis vectors would then require the final sensor charges to differ by $`N`$, by conservation of excitation. Thus the sector probability $`(A_k+B_k)/2`$ is independent of phase. Within the sector the phase generator has eigenvalues 0 and $`N`$ on the two branches. Its variance times four, weighted by that sector probability, gives

```math
\frac{F}{N^2}\le\sum_k h(A_k,B_k).
```

The bound holds individually for each token law. It grants strictly more access than the implemented detector needs. The [twirling and harmonic-mean formulas](../references/RELATED_WORK.md#phase-references-and-charge-sectors) have precedents in reference-frame metrology. The thermal shift and the question of attaining this bound with a sequence of local sensor readings are specific to the present problem.

## Why the limit is a staircase

Put $`T=tN`$ and $`\mu=\mathbb E X_0=Nqc^2`$. The two outgoing branch charges concentrate around $`\mu`$ and $`\mu+T`$, each with standard deviation $`O(\sqrt N)`$. Suppose $`L/T\to r`$ with $`m\lt r\lt m+1`$. The unused span $`S=(m+1)T-L`$ and the excess $`L-mT`$ are both of order $`N`$.

**Upper bound for arbitrary token profiles.** Use half-open bins of length $`T`$ with boundaries $`\mu-u+jT`$ for integer $`j`$. Let $`0\lt u\lt S`$. If the two random charges were replaced by their means, the binned first distribution would be a probability vector $`w`$ on bins $`0,\ldots,m`$. The second would be the same vector shifted by one bin.

For a rigorous comparison choose $`u`$ uniformly on this interval. Couple the token charge identically in the actual and mean-shifted samples. For a fixed displacement $`d`$ from the mean the probability of crossing a bin boundary is at most $`\min(1,|d|/S)`$. Indeed the bad offsets repeat every $`T`$ with length at most $`|d|`$ per period, and $`S\le T`$. Averaging over the displacements gives a common offset for which the two binned laws together differ from their ideal versions by $`O(\sqrt N/S)`$ in total variation. No smoothness assumption on the token was used.

The function $`h`$ is concave and homogeneous. For example it is the infimum over real $`v`$ of $`2xv^2+2y(1-v)^2`$. Adding contributions within each bin can therefore only increase the upper bound. Both partial slopes are bounded by two, so replacing the binned laws by their ideal versions costs $`o(1)`$. The resulting sum is at most $`H_m`$.

**Attainment with a single ladder.** Pick maximizing weights $`w_j`$, which exist by compactness. Set $`W=\lceil N^{2/3}\rceil`$ and put mass $`w_j`$ uniformly on each interval of $`W`$ consecutive charges starting at $`j\lfloor T\rfloor`$, for $`0\le j\le m`$. Use the positive square roots as amplitudes. The intervals are disjoint and fit inside the span for large $`N`$.

For $`1\le j\le m`$, consider terminal charges in the interval starting at $`\mu+j\lfloor T\rfloor`$ of length $`W`$, omitting $`2N^{7/12}`$ at each end. With probability tending to one both branch displacements are at most $`N^{7/12}`$ from their means, by the variance bounds. On this event the indices $`k-X_0,k-X_1`$ land respectively in packets $`j,j-1`$. The rounding mismatch is less than one. All amplitudes are at most $`1/\sqrt W`$, giving uniformly over these interior charges

```math
W(A_k,B_k,C_k)\longrightarrow
\bigl(w_j,w_{j-1},\sqrt{w_{j}w_{j-1}}\bigr).
```

The parity formula summed over $`W-o(W)`$ interior charges thus yields $`h(w_j,w_{j-1})+o(1)`$ for every pair with positive total mass. Other terms are nonnegative. This lower bound matches the global upper bound, with all outcomes counted. The packet construction also explains why the final charge matters. On the first positive plateau, two equal packets give asymptotic information fraction $`1/2`$ with the charge and $`1/4`$ from parity alone. Indeed only shifts within $`o(W)`$ of one packet spacing are typical, so their amplitude overlap tends to $`1/2`$.

## Width of the first transition

If $`(T-L)/\sqrt N\to+\infty`$, split the charge axis halfway between $`\mu+L`$ and $`\mu+T`$. The first branch has vanishing mass above this cut and the second has vanishing mass below it by concentration, uniformly over the token. Since $`h(x,y)\le2\min(x,y)`$, even the global bound tends to zero after division by $`N^2`$.

Conversely let $`L\ge T-C\sqrt N`$ for a fixed $`C\ge0`$. Use two equal flat packets of width $`w=\lceil\sqrt N\rceil`$ starting at zero and at $`d=\min(\lfloor T\rfloor,L-w+1)`$. For large $`N`$ these are disjoint, and whenever $`|D_N-d|\le w/2`$ their shifted amplitude overlap is at least $`1/4`$. The binomial central limit theorem gives this event probability bounded away from zero, since the standardized center stays in a compact interval and $`0\lt t\lt1`$ is fixed. Even parity alone therefore retains a positive fraction. This proves a first transition on the $`\sqrt N`$ scale. Exact limiting values inside the transition and at the other integer boundaries are left open.

The [finite checks](../verification/README.md#one-reference-across-many-outputs) compare the charge formula with direct circuit probabilities and test the collision derivative. All sensitivity claims are local. The probe state, aligned token preparation and calibrated sensor axes are supplied, and the results give no global resolution of GHZ aliases.
