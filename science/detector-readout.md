# Local readout through a thermal collision

## Exact ideal parity

At $\chi=0$ the collision obeys an operator identity across the sensor and bath,

```math
U_0(X_S\otimes I_B)U_0^\dagger=cX_S\otimes I_B+sZ_S\otimes X_B.
```

Measure $X_B$, obtaining $m=\pm1$, then measure $cX_S+msZ_S$ on the sensor. This is a reflection since $X$ and $Z$ anticommute. The classical outcome of the two steps has exactly the statistics of an $X_S$ measurement before exchange, for any bath state independent of the sensor. Across a GHZ probe the parity mean is $\cos(N\varphi+\beta)$, where $\beta$ is the known preparation phase. A quadrature choice yields Fisher information $N^2$.

## General detector and sensor readout

For $\Lambda_m$ in the [model](model.md), let $B_m=\Lambda_m(|0\rangle\langle1|)$. With $E_{ij}=(E_m)_{ij}$, direct contraction gives

```math
B_m=\begin{pmatrix}
p s E_{10} & c(p E_{00}+q e^{-i\chi}E_{11})\\
0 & -q s e^{-i\chi} E_{10}
\end{pmatrix}.
```

The sensor party chooses the spectral measurement of a polar unitary $V_m$ satisfying $\mathrm{Tr}(V_m B_m)=\lVert B_m\rVert_{1}$. If $P_{m,y}$ are its spectral projectors, the fine outcomes have coefficients $C_{m,y}=\mathrm{Tr}(P_{m,y}B_m)$. The sum over $y$ of their absolute values equals $\lVert B_m\rVert_{1}$. The polar choice gives one inequality by decomposing the trace. The reverse inequality follows by choosing unit-modulus phases on the eigenspaces to align the terms, then applying trace-norm duality. This readout needs one projective sensor measurement conditional on the flag.

For a two-by-two matrix $B$, $\lVert B\rVert_{1}^2=\mathrm{Tr}(B^\dagger B)+2|\det B|$. Consequently $G=\sum_m\lVert B_m\rVert_{1}$ satisfies

```math
\|B_m\|_1
=w_m\sqrt{s^2t_m^2+c^2|p(1+z_m)+q e^{-i\chi}(1-z_m)|^2}.
```

Rephase the complex term by $e^{i\chi/2}$. Its magnitude is at least $|\cos(\chi/2)|[1+(p-q)z_m]$. The norm of the real two-vector with entries $s t_m$ and $c|p(1+z_m)+q e^{-i\chi}(1-z_m)|$ is at least its inner product with $(s,c)$. Using the detector normalization gives

```math
G\ge s^2\sum_{m} w_m t_m+c^2|\cos(\chi/2)|,\qquad
G\ge c|\cos(\chi/2)|.
```

Thus $G\ge 1-s^2D-c^2\kappa^2$ since $t_m\ge t_m^2$ and $|\cos(\chi/2)|\ge 1-\kappa^2$. Also $G\le1$ by positivity of the induced outcome effects and normalization. Under the fixed $\chi_0$ restriction, $G$ has a positive lower bound.

## Block Fisher information

For a $k$-probe GHZ state, a tuple of local outcomes has probability $P_j+\Re[e^{i(k\varphi+\beta)}C_j]$ for a choice of preparation-phase sign. Here $C_j$ is a product of the local coherence coefficients, $P_j$ is the mean of the two product diagonal probabilities, and $P_j\ge |C_j|$. In particular $\sum_{j}P_{j}=1$ and $\sum_j|C_j|=G^k$.

Randomize $\beta$ between $0$ and $\pi/2$ and retain that setting. Add the squared derivatives for the two settings and bound each outcome probability above by $2P_j$. The average Fisher information is at least $(k^2/4)\sum_j |C_j|^2/P_j$. Cauchy–Schwarz gives a lower bound of $k^2G^{2k}/4$. Indices with $P_j=0$ contribute zero. A zero-probability outcome has zero derivative at that point and the other setting suffices for a nonzero phase slope.

Choose $k$ comparable to $\min\lbrace N,(D+\kappa^2)^{-1}\rbrace$, with $k\ge1$. The visibility raised to the block size is bounded below uniformly. At least $N/(2k)$ whole blocks fit. This gives the claimed lower bound with every call charged.

For a rank-one equatorial POVM and $\chi=0$, $G=1$ and $P_j=|C_j|$ for every tuple. At a regular preparation offset the Fisher summand reduces to $k^2P_j[1-\cos(k\varphi+\beta+\arg C_j)]$. Normalization gives $k^2$ after summation. There are finitely many tuple phases, so a regular offset exists at any specified operating point.

For a detector that carries a *single* quantum phase reference through all the calls, the block coherences are correlated. The [terminal charge calculation](detector-span.md#a-receiver-with-a-terminal-charge-record) replaces the product formula above by a coupled average.
