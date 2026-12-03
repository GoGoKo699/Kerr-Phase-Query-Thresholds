# Five forward Kerr calls under affine phase drift

Five consecutive, fixed-duration forward calls are necessary and sufficient for globally consistent estimation of the Kerr phase. The construction uses at most $`N`$ photons, including those used to load the sensing modes, and a finite readout. It has pointwise sine risk $`O(N^{-4})`$ and wrapped RMS error $`O(N^{-2})`$ for every $`(\theta,\beta,\omega)`$, with calibrated number-preserving controls specified below.

## Model and four-call obstruction

For $`j=1,\ldots,q`$, the slot applies $`\exp[-i\theta T(\hat n)-i(\beta+j\omega)\hat n]`$, where $`T(n)=n(n-1)/2`$. The target and nuisance angles range over the circle. A history has

```math
S=\sum_j n_j,\qquad P=\sum_j j n_j,\qquad g=\sum_j T(n_j).
```

The equal-weight and equal-position-sum invariants come from [Quantum Detuning Coding](https://github.com/GoGoKo699/Quantum-Detuning-Coding/blob/386a92a6035558ce8fc06c3828565ab15961d473/science/model.md). The adaptive expansion and cyclic discrimination bound come from [the global-confidence analysis](global_confidence.md). The new arithmetic concerns bosonic occupations and triangular frequencies.

Purify all known controls and record feedback coherently. Inserting the queried-mode number projectors before each call gives a finite expansion in phases $`e^{-i(g\theta+S\beta+P\omega)}`$ with arbitrary fixed coefficient vectors. Averaging uniform $`\beta,\omega`$ gives a positive sum of unnormalized pure-state terms indexed by $`(S,P)`$. Vectors inside a term and terms across sectors can overlap.

For $`q=4`$, define $`A=n_1-n_2-n_3+n_4`$, $`B=n_1-3n_2+3n_3-n_4`$ and $`D=2P-5S`$. The four projection vectors for $`S,D,A,B`$ are orthogonal, with squared lengths $`4,20,4,20`$. Consequently

```math
40g+20S-5S^2-D^2=B^2+5A^2.
```

For primes $`p\equiv11,13,17,19\pmod{20}`$, $`-5`$ is a quadratic nonresidue. Thus $`p\mid B^2+5A^2`$ forces $`p\mid A,B`$ and hence $`p^2\mid B^2+5A^2`$. Since 40 is invertible modulo $`p^2`$, every sector omits $`p-1`$ residue classes of $`g`$ modulo $`p^2`$. The Chinese remainder theorem bounds the occupied fraction modulo $`M=\prod_{p\in F}p^2`$ by

```math
\rho_F=\prod_{p\in F}\left(1-\frac1p+\frac1{p^2}\right).
```

For clarity, the cyclic bound follows by giving the estimator $`\theta\bmod 2\pi/M`$, then grouping each sector's Fourier coefficients by their residue $`r\bmod M`$. On the remaining uniform $`M`$-point hypothesis set each sector has at most $`M\rho_F`$ terms. Apply Cauchy–Schwarz to the squared norm of their sum after applying the square root of the applicable hypothesis POVM operator. Summing the POVM elements eliminates them, and discrete Fourier orthogonality makes the sum of squared grouped-vector norms equal to one. The guess probability is at most $`\rho_F`$, which also bounds the probability of error strictly less than $`\pi/M`$. This argument permits arbitrary adaptive controls, finite per-call occupation caps and arbitrary final measurements.

The reciprocal primes in the specified progressions have divergent sum, so $`\inf_F \rho_F=0`$. Choose $`F`$ first and then take any shrinking angular window eventually inside $`(-\pi/M,\pi/M)`$. The success probability tends to zero. For a fixed joint absolutely continuous prior, truncate its density with respect to Haar measure at a finite height $`K`$. On the truncated part success is bounded by $`K`$ times Haar success, and the omitted probability tends to zero as $`K`$ increases. Pad shorter histories with vacuum in the unused slots to cover $`q<4`$.

## Audit of the original conductor-five argument

Let $`S=5L+1,\ P=3S`$. Write $`n=L\mathbf 1+e_3+w`$, with

```math
\Lambda=\{w\in\mathbb Z^5:\ \mathbf 1\cdot w=(j-3)_{j=1}^5\cdot w=0\},
\qquad \nu=e_3-\tfrac15\mathbf 1.
```

Let $`b_1=(1,-2,1,0,0)`$, $`b_2=(0,1,-2,1,0)`$, $`b_3=(0,0,1,-2,1)`$. They form an integral basis of $`\Lambda`$. With $`g_0=5T(L)+L`$, the frequency offset is

```math
k=g-g_0=\tfrac12\|w\|^2+w_3,\qquad
\|\nu+w\|^2=2k+\tfrac45.
```

The pilot uses the index-two sublattice with basis $`\mathcal B=(b_1+b_3,b_2,2b_1)`$. The Gram matrix of $`Q(w)=\|w\|^2/2`$ is

```math
G=\begin{pmatrix}7&-4&7\\-4&3&-4\\7&-4&12\end{pmatrix},\qquad \det G=25.
```

Using $`Q'=5Q`$ gives $`Q'(\nu)=2`$. The coordinates of $`5\nu`$ in $`\mathcal B`$ are $`(-1,-3,0)`$, so the conductor is 5. The extended lattice is integral since $`w_3`$ is even on this sublattice and the bilinear pairing with $`\nu`$ is $`5w_3/2`$. The norm-difference ideal is $`5\mathbb Z`$, since the difference is $`5k`$ and $`k(b_2)=1`$.

At all odd $`p\ne5`$, the ternary form is nondegenerate modulo $`p`$, and its hyperbolic plane represents every residue with a nonzero gradient. Hensel lifting then gives every $`p`$-adic value. At 2, primitive vectors representing residues $`0,\ldots,7`$ of $`Q\bmod 8`$ are $`(0,2,1),(1,0,1),(1,1,0),(0,1,0),(0,0,1),(1,0,3),(1,1,2),(0,1,1)`$ in $`\mathcal B`$. Since $`G`$ is invertible modulo 2, take a direction $`v`$ with $`w^{\mathsf T}Gv`$ odd. For $`r\ge3`$, adding $`2^{r-1}v`$ toggles the bit of $`Q(w)`$ at $`2^r`$ while preserving all lower bits and primitivity. Thus $`Q`$, and hence $`Q'`$, is universal over $`\mathbb Z_2`$. [Haensch, Theorem 7(1)](https://arxiv.org/pdf/1402.1640) now gives almost universality of $`k`$ on the sublattice, since 5 lies in residue class 5 modulo 8. The theorem used this way gives an unspecified finite exceptional set.

## The 3,148 finite witnesses

At $`L=91`$, $`S=456,\ P=1368`$, and $`g_0=20{,}566`$. For $`(z,y,t)`$ in $`\mathcal B`$ the polynomial is

```math
k=(3y-8(z+t)-2)y+7z^2+12t^2+14zt+2(z+t).
```

For $`0\le k\le4096`$, $`\|\nu+w\|\le\sqrt{8192+4/5}`$. The coordinate identities $`z=w_5,\ y=w_2+2w_1,\ t=(w_1-w_5)/2`$ give the exhaustive search box $`|z|\le91,\ |y|\le203,\ |t|\le65`$. The verifier checks each chosen representative against its exact frequency and moments. The absent $`k`$'s in the tested range are

```math
3,4,12,15,31,35,75,99,108,119,156,316,948.
```

The 3,148 consecutive frequencies are therefore $`21{,}515,\ldots,24{,}662`$. Endpoint Fock tuples are $`(74,95,108,115,64)`$ and $`(59,103,108,151,35)`$. The full physical sector contains 50,369 distinct frequencies from 2,677,443 admissible tuples. Its initial consecutive run is $`20{,}566,\ldots,44{,}345`$, of length 23,780, with the first gap at 44,346.

## Effective band starting at the minimum

Use the full lattice $`\Lambda`$. On the enlarged lattice $`\mathcal M=\Lambda+\mathbb Z\nu`$ use $`\widetilde Q=(5/2)\|\cdot\|^2`$. A basis is $`\nu,\,3\nu+b_2,\,-\nu-b_2-b_3`$. Indeed $`5\nu=-b_1-3b_2-b_3`$, and $`b_1,b_2,b_3,\nu`$ are integer combinations of the three displayed vectors. In that basis the form is

```math
2x^2+3y^2+7z^2+3yz+zx+2xy.
```

[Doyle, Muskat, Pehlivan and Williams, Table 2, row 756](https://ris.utwente.nl/ws/portalfiles/portal/265147670/t45.pdf) gives its excluded classes $`5\ell\pm1`$ and $`25^a(25\ell\pm5)`$. In particular it represents every $`5k+2`$ for $`k\ge0`$. For $`u=w+h\nu`$, $`\widetilde Q(u)\equiv2h^2\pmod5`$. A vector of value $`5k+2`$ is in $`+\nu+\Lambda`$ or $`-\nu+\Lambda`$, and an overall sign selects $`+\nu+\Lambda`$. Hence every nonnegative $`k`$ occurs on the signed full lattice.

One can also use a direct reflection to see why the affine congruence is attainable. With $`x=5n_3-S,\ y=(n_1+n_5)-(n_2+n_4),\ z=5(n_5-n_1)`$, the diagonal equation is $`x^2+5y^2+2z^2=40k+16`$. [Pehlivan and Williams, Theorem 1 and Table 1](https://math.colgate.edu/~integers/s20/s20.pdf) give a representation since $`x^2+2z^2+5y^2`$ represents every positive integer $`1\bmod5`$. If $`z`$ is nonzero modulo 5 then $`x\equiv\pm2,\ z\equiv\pm1`$. Choose $`\epsilon=\pm1`$ with $`\epsilon x\equiv2z\pmod5`$ and $`\eta=\pm1`$ such that $`m=(\epsilon x+5\eta y+2z)/4`$ is integral. The latter is possible because the norm is $`0\bmod8`$: the coordinates are all odd, or are all even with $`x\equiv y\pmod4`$. The reflection $`(x,y,z)\mapsto(x,y,z)-m(\epsilon,\eta,1)`$ preserves the norm and makes the last coordinate zero modulo 5. Choose the signs of $`x,y`$ to impose $`x\equiv-S\pmod5,\ y\equiv-x\pmod4`$. Then with $`c=(x+S)/5,\ d=z/5,\ a=(S-c+y)/2,\ b=(S-c-y)/2`$, the integral solution is

```math
n=((a-d)/2,\ b/2+d,\ c,\ b/2-d,\ (a+d)/2).
```

Positivity follows quantitatively. The orthogonal projector onto the real moment kernel has diagonal entries $`1-1/5-(j-3)^2/10\le4/5`$. Therefore

```math
|n_j-S/5|\le \sqrt{\tfrac45(2k+\tfrac45)}
             =\tfrac{\sqrt{40k+16}}5 .
```

For $`S\ge6`$, this gives a physical band $`g_0\le g\le g_0+\lfloor(S^2-16)/40\rfloor`$. The one-photon case has the single frequency 0. At $`S=456`$ the guaranteed band is $`20{,}566,\ldots,25{,}764`$, which contains all 3,148 pilot frequencies. For a general photon cap $`N`$, take the largest $`S=5L+1\le N`$.

## Reversible occupation search, preparation and readout

**Occupation search.** Given the target frequency $`g`$, scan $`a=n_1,\ b=n_2`$ with $`a,b\ge0,\ a+b\le S`$. Put $`c=S-3a-2b`$ and $`d=2a+b`$. The other occupations are $`n_3=c+e,\ n_4=d-2e,\ n_5=e`$. An admissible root satisfies

```math
3e^2+(c-2d)e+\left[T(a)+T(b)+T(c)+T(d)-g\right]=0,
\quad
\max(0,-c)\le e\le\lfloor d/2\rfloor.
```

Use the integer discriminant and exact square root test. A fixed reversible scan keeps a running count of accepted roots and copies the tuple only when the count before the current root is zero. Copy the result and reverse the computation to clear scratch registers. This uses $`O(S^2\mathrm{polylog}\,S)`$ digital gates, with polylogarithmic scratch space and an explicit bounded search.

**Photon input and loading.** Start with $`S`$ single-photon number states and five vacuum sensing modes. If desired, compile the $`|S\rangle`$ source state from these photons with $`S`$ known number-selected exchanges $`|r,1\rangle\leftrightarrow|r+1,0\rangle`$ into mode 5. Supply the known exchanges as calibrated, coherent unitaries preserving photon number, with charge-neutral digital controls. Prepare the logical frequency register in the sine state and compute the tuple coherently. For $`i=1,\ldots,4`$ and $`h=1,\ldots,S`$, condition on $`n_i\ge h`$. Apply known two-mode rotations on mode 5 and mode $`i`$ which send $`|r,h-1\rangle`$ to $`|r-1,h\rangle`$ for $`1\le r\le S-h+1`$. The doublets within one stage are disjoint. One transfer occurs on every active branch, so mode 5 ends with $`n_5`$. The count is $`2S(S+1)`$ selected rotations per loading or unloading pass, plus $`S`$ initial source transfers. The total stays exactly $`S`$, all other optical modes are in vacuum at the sensing stage, and each sensing mode goes through one forward call. The cumulative occupation of the five calls is also $`S`$. Every optical control commutes with global photon number. The digital phase conventions and static calibrated relative phases can be implemented within a fixed-number sector.

If selected rotations are expressed using beamsplitters and calibrated controlled number-phase gates, there is a polynomial compilation on the photon-capped space. On a pair use $`H=a^\dagger b+b^\dagger a`$ and a number-diagonal sign $`D`$ that alternates along every fixed-pair-total chain except across the selected edge. Then $`(H+DHD)/2`$ is the selected edge Hamiltonian. Exact finite phase estimation on the calibrated controlled $`e^{2\pi i \hat n/2^m}`$, $`2^m>S`$, computes the number labels for the sign and uncomputes them. The product formula for $`H/2+DHD/2`$ approximates each selected rotation to operator error $`O(t^2 S^2/R)`$ in $`R`$ steps. Known phase conjugation sets the real swap convention. To condition on a digital bit $`b`$, echo two selected half-angle rotations around $`C=\exp[i\pi(1-b)\hat n_i]`$ and $`C^\dagger`$. The parity pulse reverses the selected Hamiltonian when $`b=0`$ because occupation changes by one on the doublet. Taking $`R=O(S^8)`$ per gate suffices for error $`O(S^{-4})`$ over the $`O(S^2)`$ selected gates. These are calibrated gate counts. Control timing and optical coherence in a hardware implementation require a separate assessment.

**Phase readout.** For a band of $`M`$ frequencies use

```math
c_\ell=\sqrt{\frac2{M+1}}\sin\frac{\pi(\ell+1)}{M+1},\qquad 0\le\ell\le M-1.
```

To prepare the amplitudes deterministically, start uniform on a register of dimension $`M_0`$, the smallest power of two at least $`M`$. A digital two-path phase kick with phases $`\pm\pi(\ell+1)/(M+1)`$ and a Hadamard puts the sine in one flag branch. Mark that branch together with $`\ell\le M-1`$. Its weight is $`p=(M+1)/(2M_0)\ge1/4`$. Add a digital flag with good probability $`1/(4p)`$ and include it in the marked subspace, reducing total marked weight to exactly $`1/4`$. A single amplitude-amplification iterate gives the sine state exactly in the ideal digital model. This uses polylogarithmic digital gates with conventional precision synthesis.

Run the five forward calls. They supply $`e^{-i(g_{\min}+\ell)\theta}`$ and a single shared nuisance factor $`e^{-i(S\beta+P\omega)}`$ on the prepared band. Reverse the known loading gates and uncompute the tuple. This leaves the frequency register coherent. Zero-pad it to a power-of-two dimension $`J>M`$, apply a QFT with the positive sign convention, measure $`m`$ and report $`2\pi m/J`$. For the pilot, $`J=4096`$ suffices. Discrete orthogonality has no first-harmonic aliases as $`|\ell-\ell'\pm1|\le M`$ and $`J>M`$. Thus for every target angle,

```math
\mathbb E[4\sin^2((\hat\theta-\theta)/2)]
=2-2\sum_{\ell=0}^{M-2}c_\ell c_{\ell+1}
=2-2\cos\frac{\pi}{M+1}.
```

The pilot's ideal risk is about $`9.9530\times10^{-7}`$. A total circuit approximation error $`O(S^{-4})`$ preserves the $`O(N^{-4})`$ sine risk, since the loss is bounded by four. Wrapped angular loss satisfies $`d^2\le(\pi^2/4)\,4\sin^2(d/2)`$, giving the stated RMS rate. Markov's inequality gives any fixed confidence at a suitable constant times $`N^{-2}`$, and probability tending to one for windows wider by a diverging factor. The physical construction assumes calibrated number-preserving controls and known slot timing. Each exposed mode is queried once. Known decoding operations are parameter-independent.

## Reproduce

```sh
python3 verification/verify_affine_kerr.py --certificate affine_kerr_S456_witnesses.csv
python3 verification/verify_affine_kerr.py --witness 456 25764
```

The script checks the inert-prime residues, every pilot witness, the dyadic witnesses, the complete finite physical spectrum and representative bounded searches. The mathematical arguments establish the asymptotic claims.
