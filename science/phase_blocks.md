# Fixed query thresholds with phase resets

A Kerr gate produces a fixed nonlinear phase on each call. Its unknown linear phase can change between groups of calls. A known group boundary can represent a scheduled phase reset or the end of a calibrated coherence interval.

Fix a partition of the $`q`$ query slots into $`b`$ nonempty blocks of sizes $`\ell_1,\ldots,\ell_b`$. The partition is known before the experiment and does not depend on a measurement outcome. Each slot in block $`j`$ applies $`U_{\theta,\beta_j}`$ from the [main model](model.md). The target $`\theta`$ is common to all slots. The $`\beta_j`$ are unknown and may vary independently. The upper bounds hold for every choice of phases, and the confidence converse applies to every fixed absolutely continuous joint prior for the target and nuisance phases, including correlated densities.

The supplied operations are complete, fixed-duration forward calls. There are no phase records, variable-duration calls or inverse calls. A protocol can interleave parameter-independent controls, retain quantum memory, and use feedback. Each slot is counted even if it receives vacuum. The construction uses at most $`N`$ total photons in the sensing modes and no optical reference. The adaptive converse allows the larger hard cap $`N`$ on each individual query input.

## Threshold and precision

Define the number of occupation differences available at fixed block totals by

```math
r=\sum_{j=1}^b(\ell_j-1)=q-b.
```

**Theorem.** At fixed $`q`$ and fixed partition, global consistency as the photon cap grows is possible exactly when $`r\ge3`$.

- At $`r\ge3`$, a fixed-block-total Fock code and a finite Fourier measurement attain $`O(N^{-4})`$ pointwise sine risk, equivalently $`O(N^{-2})`$ wrapped RMS error. Under the uniform joint prior, the optimal rates are $`\Theta(N^{-4})`$ and $`\Theta(N^{-2})`$, respectively.
- At $`r\le2`$, the probability of estimating $`\theta`$ in any shrinking angular window tends to zero uniformly over finite caps and over the permitted adaptive protocols, for each fixed absolutely continuous joint prior.

For consecutive blocks in which each linear phase lasts exactly $`h`$ calls, the first $`q`$ slots have $`b=\lceil q/h\rceil`$. The minimum call counts are four at $`h\ge4`$, five at $`h=3`$, and six at $`h=2`$. At $`h=1`$, every finite call count has $`r=0`$. The comparison uses the same fixed-duration call and total photon budget throughout.

## Adaptive histories and the confidence converse

Write $`T(n)=n(n-1)/2`$. Expand each unknown gate in photon-number projectors after purifying the known controls and recording any feedback. In each query history, the target frequency and the vector of block totals are

```math
g=\sum_{i=1}^q T(n_i),
\qquad
s_j=\sum_{i\in\mathrm{block}\ j}n_i.
```

This gives the [adaptive Fourier expansion](query_thresholds.md#adaptive-fourier-reduction) with vector label $`\boldsymbol{s}`$ in place of a single occupation. Averaging all linear phases under the uniform joint prior gives

```math
\begin{aligned}
|\psi_{\theta,\boldsymbol{s}}\rangle
&=\sum_g e^{-ig\theta}|v_{g,\boldsymbol{s}}\rangle,\\
\rho_\theta
&=\sum_{\boldsymbol{s}}
|\psi_{\theta,\boldsymbol{s}}\rangle
\langle\psi_{\theta,\boldsymbol{s}}|.
\end{aligned}
```

The coefficient vectors may be nonorthogonal. The [cyclic residue bound](global_confidence.md#a-cyclic-residue-bound) applies directly to this positive decomposition. If every sector occupies at most $`D`$ residues modulo $`M`$, the uniform-prior probability of a strict error smaller than $`\pi/M`$ is at most $`D/M`$. No measurement of the block totals is required.

A singleton contributes a fixed frequency in each sector. After incorporating those shifts, the possibilities at $`r\le2`$ are no remaining block, one pair, one triple, or two pairs.

For either one or two pairs with totals $`s_j`$, all frequencies in a sector satisfy

```math
4g-C_{\boldsymbol{s}}=\sum_{\mathrm{pairs}\ j} d_j^2,
\qquad
d_j=n_{j,1}-n_{j,2},
```

where $`C_{\boldsymbol{s}}`$ is the sum of the pair shifts $`s_j(s_j-2)`$ and four times the singleton frequencies. At each prime $`p\equiv3\pmod4`$, a sum of at most two squares can be divisible by $`p`$ only when each coordinate is divisible by $`p`$. Consequently $`p-1`$ residues are absent modulo $`p^2`$. The coefficient four is invertible modulo every such prime square, so the bound is uniform in the occupations.

For one triple with total $`s`$, let $`u=n_1-n_3`$ and $`v=n_2-n_3`$. The [triple identity](global_confidence.md#unknown-common-linear-phase) writes three times its frequency plus $`(3s-s^2)/2`$ as $`u^2-uv+v^2`$. This norm omits the $`p-1`$ nonzero multiples of $`p`$ modulo $`p^2`$ at each prime $`p\equiv2\pmod3`$. The affine frequency map is again invertible at those prime squares. If all blocks are singletons, there is just one frequency in each sector and the uniform-prior state is independent of $`\theta`$.

Take $`M=\prod_{p\in\mathcal P}p^2`$ for a finite set of primes in the applicable progression. The Chinese remainder theorem gives

```math
\frac{D}{M}\le
\prod_{p\in\mathcal P}\left(1-\frac1p+\frac1{p^2}\right).
```

The product tends to zero as the set grows because the reciprocal primes in either progression have a [divergent sum](../references/RELATED_WORK.md#dlmf27). This permits choosing the window modulus independently of the photon cap and the protocol. For any fixed absolutely continuous prior with density $`f`$ relative to uniform product measure, bound an event's probability by $`A`$ times its uniform probability plus the integral of $`f`$ over $`\{f>A\}`$. The tail can be made arbitrarily small first, then the uniform bound. This proves the claimed shrinking-window obstruction. Outcome-dependent abstention or retries do not improve joint success when every invoked slot is included in the fixed count.

## Exact subthreshold Haar risk

The [consecutive-run bound](query_thresholds.md#the-longest-consecutive-run-bound) also uses only the positive sector decomposition and therefore applies to the vector label. If the longest sector run has length $`D`$, the average sine risk is at least $`2-2\cos[\pi/(D+1)]`$. A Fock representative for each frequency in an attained run gives equality by the finite sine-state readout.

Same-parity totals in two pairs give either a shifted sum of two squares, which omits residue three modulo four, or a spectrum of fixed frequency parity. For opposite parities, after subtracting the balanced frequency the spectrum is

```math
k=a^2+b(b+1),
\qquad
4k+1=(2a)^2+(2b+1)^2.
```

The prime $`p=3`$ excludes $`k=5,8\pmod9`$, bounding the run by five. Totals $`(4,3)`$ attain $`k=0,1,2,3,4`$ via $`(a,b)=(0,0),(1,0),(0,1),(1,1),(2,0)`$. With the uniform joint prior and a photon cap of at least seven, the exact optimum for two pairs is therefore $`2-\sqrt3`$. The bound applies even under the per-call adaptive cap, and the witness uses at most seven total photons. The inherited optimum floors for only singletons, one pair, and one triple are $`2`$, $`1`$, and $`2-\sqrt2`$, respectively, with their [stated finite-cap qualifications](query_thresholds.md#one-to-three-uses-with-an-unknown-common-linear-phase).

## Constructing the code

If $`r\ge3`$, choose one of the shapes $`(4)`$, $`(3,2)`$, or $`(2,2,2)`$ inside the supplied partition. Use each indicated group in a distinct phase block, and send vacuum in every unused slot. These three shapes exhaust ways to allocate three occupation differences. The [four-mode construction](query_thresholds.md#four-uses-with-an-unknown-common-linear-phase) provides the band for $`(4)`$ at one odd block total. The two other shapes have the following bands.

### One triple and one pair

Take an integer $`L\ge1`$, triple total $`s=6L+1`$ and pair total $`t=4L`$. The balanced frequency is $`g_0=10L^2-3L`$. For every integer $`0\le k\le L^2`$, set $`Q=12k+4`$. The [Ramanujan–Dickson theorem](../references/RELATED_WORK.md#blackwell2016) represents $`3Q`$ as a sum of two squares and three times a square since $`3Q\equiv3\pmod9`$. Reduction modulo three forces both of the first two coordinates to be divisible by three. Dividing by three gives a representation

```math
Q=y^2+3x^2+3z^2.
```

Choose the sign of $`y`$ so that $`y\equiv s\pmod3`$. The condition $`Q\equiv0\pmod4`$ lets us exchange $`x,z`$ so that $`z`$ is even and $`x,y`$ have the same parity. When $`y`$ is even, reduction modulo four forces both $`x,z`$ even. When $`y`$ is odd, it forces exactly one of $`x,z`$ odd.

Use the occupations

```math
\begin{aligned}
n_{1,2}&=\frac{2s+y\pm3x}{6},
&
n_3&=\frac{s-y}{3},\\
n_{4,5}&=\frac{t\pm z}{2}.
\end{aligned}
```

The sign and parity conditions give integers. Since $`Q\le16L^2`$, the inequalities $`|y|\le4L`$, $`|y\pm3x|\le2\sqrt Q\le8L`$, and $`|z|\le\sqrt{Q/3}\le4L`$ give nonnegative occupations. Their block totals are $`s,t`$. Direct substitution gives

```math
12\sum_{i=1}^{5}T(n_i)-2s(s-3)-3t(t-2)=Q.
```

This realizes $`g_0+k`$ with $`10L+1`$ photons.

### Three pairs

Take pair totals $`(2L,2L+1,2L+1)`$, with balanced frequency $`g_0=3L^2-L`$. For each integer $`0\le k\le L^2`$, the [Gauss–Legendre theorem](../references/RELATED_WORK.md#sun2007) represents $`4k+2`$ as three squares. There is one even coordinate and two odd coordinates, so after taking absolute values they are $`(2a,2b+1,2c+1)`$. This gives $`k=a^2+b(b+1)+c(c+1)`$. All three labels satisfy $`0\le a,b,c\le L`$.

Use occupations $`(L+a,L-a)`$, $`(L+b+1,L-b)`$, and $`(L+c+1,L-c)`$. Their block totals are fixed, and evaluating $`T`$ gives the frequency $`g_0+k`$ with $`6L+2`$ photons.

### Readout and cost

For the two new shapes, choose the largest $`L`$ with $`10L+1\le N`$ or $`6L+2\le N`$, respectively. Both bands have $`L^2+1=\Theta(N^2)`$ frequencies. Choose a power-of-two sub-band of size $`K=\Theta(N^2)`$ when using the binary-register implementation. A sine-weighted superposition of one orthogonal representative per frequency and the [finite Fourier readout](query_thresholds.md#a-finite-readout-with-constant-pointwise-risk) give

```math
R_K=2-2\cos\frac{\pi}{K+1}.
```

Each phase block contributes only its constant global phase. The largest possible target frequency with $`q`$ uses at per-call cap $`N`$ is $`qT(N)`$. The consecutive-run bound then gives an $`\Omega(N^{-4})`$ uniform-prior lower bound at fixed $`q`$. The equivalence of sine and squared wrapped loss gives the corresponding RMS statements.

An explicit representation algorithm can search two nonnegative integer coordinates up to $`O(N)`$ and solve for the third using integer square root. For the triple and pair, search $`(x,z)`$ and test if $`Q-3x^2-3z^2`$ is a nonnegative square. For three pairs, search $`(a,b)`$ and test if $`4[k-a^2-b(b+1)]+1`$ is a positive odd square. The sign and swap rules above recover occupations while retaining the candidate labels for reversal. The search includes a witness for each frequency.

These predicates plug into the [coherent preparation and uncomputation](coherent_preparation.md#a-reversible-representation-predicate). The padded search spaces have $`O(N^2)`$ candidates with at least one marked candidate per frequency. Fixed-point amplification at amplitude error $`O(N^{-2})`$, a known fixed-total fallback for the unmarked branch, and the same number-to-Fock interface give $`O(N\,\mathrm{polylog}\,N)`$ digital operations without QRAM and retain $`O(N^{-4})`$ risk. All dummy slots, loading, and unloading must respect the partition. Only the designated sensing modes use the unknown gate. The number-to-Fock interface is a separate control resource, and the digital bound leaves its physical implementation cost open.

The [finite verifier](../verification/verify_phase_blocks.py) enumerates Fock frequencies independently of the arithmetic encoders and tests the residue exclusions. The written proof gives the uniform bounds.
