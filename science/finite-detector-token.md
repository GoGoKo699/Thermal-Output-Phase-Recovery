# Two thermal outputs with one detector phase token

The [thermal collision model](model.md) furnishes a classical phase reference to both the bath detector and the sensor receiver. Here the bath detector instead receives one aligned token
$`|+\rangle_R=(|0\rangle+|1\rangle)/\sqrt2`$. The sensor receiver keeps its furnished reference and may measure the two retained sensors jointly. The detector receives the two outgoing baths in order, emits a classical flag after the first bath and before the next collision, and supplies an all-trial record. The detector uses charge-covariant operations and invariant ancillary states. Its cap $`W`$ is the total charge span of the detector systems retained between arrivals on each flag. The detector receives no further asymmetry and has no quantum link to the sensors.

The [Streaming Phase Reference Readout proof](https://github.com/GoGoKo699/Streaming-Phase-Reference-Readout/blob/main/science/thermal-token.md) gives the causal reduction, exact optimality certificate, and reproducible calculations for this finite case.

## State and local score

Fix $`p=q=c^2=s^2=1/2`$, $`\chi=0`$, and the local operating point $`\varphi_0=0.3`$. Up to an overall phase, the two prepared sensor qubits enter their collisions in

```math
|\mathrm{GHZ}_\varphi\rangle=(|00\rangle+e^{2i\varphi}|11\rangle)/\sqrt2 .
```

The two inputs to the bath ports are independently maximally mixed. Write $`U^{[2]}=U_{S_{1}B_{1}}\otimes U_{S_{2}B_{2}}`$, in the corresponding tensor order. For the pulled-back effect $`E_j`$ of a complete classical detector record $`j`$, let

```math
\begin{aligned}
\Omega_\varphi
 &= \big[U^{[2]}(|\mathrm{GHZ}_\varphi\rangle\langle\mathrm{GHZ}_\varphi|
       \otimes I_{B_{1}B_{2}}/4)U^{[2]\dagger}\big]\otimes |+\rangle\langle+|_R,\\
\sigma_j(\varphi)
 &= \mathrm{Tr}_{B_{1}B_{2}R}\big[(I_{S_{1}S_{2}}\otimes E_j)\,\Omega_\varphi\big].
\end{aligned}
```

If $`\lambda_k,|k\rangle`$ are the eigenpairs of $`\sigma_j(\varphi_0)`$ and the dot means a derivative at this reference point, the complete score is

```math
F_{\mathrm{full}}=\sum_j 2 \sum_{k,\ell:\lambda_k+\lambda_\ell>0}
       \frac{|\langle k|\dot\sigma_j|\ell\rangle|^2}{\lambda_k+\lambda_\ell}.
```

Each unnormalized summand equals the classical information of its flag plus the flag probability times the conditional sensor quantum Fisher information. Measuring the symmetric logarithmic derivative on the two sensors conditioned on $`j`$ attains this score locally. Refining a detector record may increase it.

With the bath record absent, the sensors have diagonal entries $`(5,3,3,5)/16`$ and coherence $`\rho_{00,11}=e^{-2i\varphi}/4`$. Their symmetric logarithmic derivative gives $`F=8/5`$. The unmonitored equatorial parity uses only a binary statistic and gives $`F=1`$ at quadrature.

## Detector scores

The binary sign instrument of the streaming receiver acts in each slot as

```math
K_g|r,b\rangle=\frac{(-1)^{gb}}{\sqrt2}|r+b\rangle,\qquad g,b\in\{0,1\}.
```

Its first interarrival memory has charges $`0,1,2`$. One width-one variant resolves that memory after the first slot with the projectors onto $`\{0,1\}`$ and $`\{2\}`$. Both cut flags enter the record before the second bath, and the second slot applies the same sign instrument.

| Receiver | Classical detector record and sensor score | Fisher information |
| --- | --- | ---: |
| Bath record absent | Joint sensor measurement | $`8/5`$ |
| Width-two sign receiver | Two signs, terminal charge discarded | $`1.9057334337`$ |
| Width-one sign receiver with the first charge split | Two signs and both cut sectors, terminal charge discarded | $`1.8707849556`$ |
| Width-two sign receiver with terminal charge retained as a flag | Two signs and terminal charge | $`2.0905102651`$ |
| Width-one sign receiver with the first charge split and terminal charge retained as a flag | Two signs, both cut sectors and terminal charge | $`2.0333503706`$ |
| Width-one charge-window projection with optimized final detector | Complete record | $`4353/2044\approx 2.1296477495`$ |
| Optimal width one | Complete record | $`2.2084518408`$ |
| Optimal width two | Complete record | $`500/219\approx 2.2831050228`$ |

For the optimized charge-window projection in the table, the first operation measures only the charge window. It preserves the charge-one degeneracy through to the final detector measurement. The sign-instrument rows apply the first sign measurement before resolving the charge window.

A general width-one first stage can use two overlapping windows. In the input charge-one basis $`(|01\rangle,|10\rangle)_{B_1R}`$, take $`A=\mathrm{diag}(a,1-a)`$. The squared first Kraus operators are $`1\oplus A\oplus 0`$ and $`0\oplus(I_2-A)\oplus 1`$, with the window choice emitted immediately. The optimum chooses $`a\simeq0.6512281652`$ and resolves each effective last-slot measurement by charge. This receiver exceeds the width-two sign benchmark. Optimizing all detector flags at both widths gives a strict width-two advantage of about $`0.0746531820`$.

At width two, the detector can retain the token and the first bath and emit a deterministic first flag. A charge-invariant measurement on the two baths and the token follows in the second slot. The optimized middle-charge effects are equal-modulus three-vector measurements with phases aligned at $`\varphi_0`$; the endpoint charge effects are singletons. Joint sensor readout is used for every resulting flag.

## Coarse parity

For the physical parity of the sign receivers, use the common equatorial angle $`\alpha=\varphi_0-\pi/4`$ in the detector sign instruments and measure the local sensor reflection $`cX_\alpha+(-1)^g sZ`$ associated with the corresponding sign. Multiply the two sensor outcomes and discard the detector flags after applying their corrections. The resulting parity means are $`V\cos(2(\varphi-\alpha))`$. The bath-independent term has visibility $`1/4`$. Each term that changes just one bath charge contributes $`1/8`$ at width two, and the double change that connects the two GHZ components is outside the token span. The first charge split halves the second-slot-only contribution. The visibility is therefore $`1/2`$ at width two and $`7/16`$ for the first charge split. At quadrature the respective binary Fisher informations are $`1`$ and $`49/64`$. These parity scores use the same supplied token and count every trial.

## From two calls to a growing batch

The two-call comparison fixes a two-level input token and prices the charge span retained between arrivals. The [many-call problem](detector-span.md) instead prices the initial token while allowing the ladder to grow. In the balanced two-call example, keeping the terminal charge alongside parity raises the information from 1 to $`64/55`$. This still compresses the sensor outcomes, which explains why it lies below the full-record scores in the table.
