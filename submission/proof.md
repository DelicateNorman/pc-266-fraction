# One bit can lock any fraction below half of both distillation rates

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Physics Commons PC-266 / Quantitative follow-up / 18 December 2026

## 1. Result

Write $D$ for two-way distillable entanglement and $K$ for two-way distillable key, with unrestricted LOCC, vanishing error and the adversary holding a purification of the respective input and seeing all public communication. Logs are binary. The loss fraction for $R=D,K$ is $1-R(\rho)/R(\Omega)$, where $\rho$ is obtained from $\Omega$ by erasing the specified register at Alice. The erasure is per copy.

**Theorem.** For any $0<f<1/2$ there are finite-dimensional states with both initial rates arbitrarily large for which erasing a **single classical bit** loses more than the fraction $f$ of each rate simultaneously. With a **single qubit** in place of the classical bit the same holds for every $0<f<3/4$. In each case, for fixed $f$, the local qubit counts grow at most linearly in the smaller initial rate, with a very large constant depending on $f$.

Here is the finite assertion we prove. Choose $b=2$ or $4$, any positive integer $t$, $M=b^t$, and an integer $k\ge 4M(\log M+1)$. Among $t$ candidate pairs of states there is one such that for **both** $R=D,K$,
$$
 R(\Omega)\ge k/M,\qquad
 \frac{R(\rho)}{R(\Omega)}
 \le \frac{[4(t+1)]^{2/t}}{b}. \tag{1}
$$
The erased datum is a uniform $b$-ary classical digit; for $b=4$ we implement its erasure by losing just one physical qubit. At $t=64$ the losses are strictly above 40% and 70%, respectively, since $260\cdot5^{32}<6^{32}$. Taking $t$ sufficiently large **first** gives the theorem. The proof guarantees existence in a finite list; it does not identify a particular winning index by computing the capacities. We do not prove optimality, or determine the residual rates of the original binary row/column states.

**Context.** Liu, Yu and Qiao [1] settled unbounded loss for both rates, using a single classical bit. Their Theorem 1 gives simultaneous loss fractions approaching $1/3$. Their discussion on p. 5 asks about the optimal fraction. Our previous note [2] reduced shield sizes, not the limiting residual fraction. We use their two observables, test and auxiliary-space method, and the Bell character simplification from [2]. The changes are a multi-coordinate construction uniform over all subsets, a joint bound for differently sized subsets in the same distillation block, and a prefix argument forcing a common loss step. Merely telescoping each rate separately would allow two different winning indices.


## 2. Prefix mixtures and the common step

We first give the reduction, deferring the main estimate. Put $d=2^k$. We construct $M$ states $\sigma_i$ on the same bipartite space, each convertible both ways by LOCC to $k$ Bell pairs when $i$ is known. Let $\rho_J$ be their uniform average over a nonempty subset $J$ of indices.

**Joint bound (proved below).** Let $J$ have any distribution on nonempty subsets, with $r=|J|$. Give its value in an orthogonal classical register at Alice. For this one flagged source
$$
 K\left(\sum_J p_J |J\rangle\langle J|\otimes\rho_J\right)
 \le\frac43\left(\mathbb E\log r+
 2\log(d+1)\,\mathbb E\frac1{r+1}+\log(1+1/d)\right). \tag{2}
$$
The bound holds for joint protocols across all types, not just protocols which sort and distill separately.

Identify the indices with words of length $t$ on $b$ symbols. Pick a uniform word $I$. At depth $j$ Alice knows its first $j$ digits, so $J$ is a prefix cylinder of size $M/b^j$. A state on an interval of depths $[a,c]$ is defined as follows:

- Draw $j$ independently of $I$, with probabilities proportional to $w_j=b^{-j}$ on $a\le j\le c$.
- Give Alice the depth and the prefix. The bipartite payload is $\sigma_I$, with no further record of $I$ supplied to the parties.

Write this state as $\xi_{a,c}$. The depth and prefix are equivalent to the set $J$. Define
$$
 W_{a,c}=\sum_{j=a}^c w_j,\qquad
 F_R(a,c)=W_{a,c} R(\xi_{a,c}),\qquad F_R(a)=F_R(a,t).
$$
These quantities are nondecreasing under inclusion of intervals: the parties can retain only the desired depths. Indeed with many independent copies of the larger source, the conditional retained copies form the smaller source, with a typical fraction equal to the ratio of the two weights. Alice tests only membership of the depth in the interval, so successful tests leave exactly the required classical mixture. Take a quota with slack and abort on shortfall. Security for a purification of the smaller input implies security for any extension, including discarded records and announcements. This argument only lower bounds what is possible; **no affinity of either rate on flagged mixtures is used**.


At depth $t$, the coordinate is known and the rate is $k$ for each resource (the parties can also prepare this flagged state from the pairs). Thus $F_R(t)=k/M$. Using $D\le K$ and (2), $W_{0,t}\le2$, $w_j/(M/b^j+1)\le1/M$, we get
$$
 F_R(0)\le\frac43\left[2(\log M+1)+
 \frac{2(t+1)}{M}\log(d+1)\right]\le4(t+1)\frac kM . \tag{3}
$$
For the last step use $2(\log M+1)\le k/(2M)$ and $\log(d+1)\le 5k/4$.

Take $i=0,\ldots,t-1$. Use $\xi_{i+1,t}$ before erasure, with the prefix written as its first $j-1$ digits and a **separate last digit**. This is a reversible local change of classical encoding. Erasing the last digit averages over exactly the $b$ children of the new prefix; relabeling $j$ as $j-1$ gives precisely $\xi_{i,t-1}$ because the weights are geometric. The last digit was uniform and independent of the remaining classical prefix and depth. It was not a single common digit shared across copies.


The initial rate is at least $k/M$ because $W_{i+1,t}\le1$ and $F_R(i+1)\ge F_R(t)$. The residual ratio is
$$
 \frac1b\,\frac{F_R(i,t-1)}{F_R(i+1)}\le
 \frac1b\,\frac{F_R(i)}{F_R(i+1)} .
$$
Each last quotient (without $1/b$) is at least one. The product over both rates and all $t$ steps is at most $[4(t+1)]^2$ by (3). At some step the product over the two rates is at most $[4(t+1)]^{2/t}$, hence so is **each** quotient there. This proves (1) given (2). More generally the number of steps at which either quotient exceeds $1+\delta$ is at most $2\log[4(t+1)]/\log(1+\delta)$.

For $b=4$, replace the last digit by the corresponding one of four Bell basis states of **two registers both held by Alice**. These are perfectly distinguishable locally, and the encoding can be implemented from the classical digit, so the initial rates are unchanged. Tracing out the first qubit leaves the other maximally mixed, independent of the digit and all other systems. This is the required erasure; the extra local noise is free. This case is not a one-classical-bit protocol.

## 3. Coordinates that can be read separately

Set $q=d^2$, $G=\mathbb F_2^{2k}$ and $\chi_u(h)=(-1)^{u\cdot h}$. We use a shield of dimension $D_s$, consisting of $M$ local $G$ registers at Alice and
$$
 m=88(M+1)k
$$
blocks with three qubits per party. Each block has two commuting Hermitian involutions $S,T$ from [1, End Matter B]. Each individually has an orthonormal product eigenbasis readable by LOCC. With $\Gamma$ denoting partial transpose at Bob and $C=(S^a T^c)^\Gamma$, $a,c\in\{0,1\}$, we need
$$
 \|C\|_1/64=2^{-ac},\qquad
 \|(|C|)^\Gamma\|_\infty=1 . \tag{4}
$$
Here $|C|$ is the positive operator absolute value. We recall a verification to fix conventions.


On two binary triples $x,y$, let $U_L$ add $L(x+y)$ to each. Their sum is unchanged, so $U_LU_{L'}=U_{L+L'}$. Take $S=U_{L_0}$, $T=U_{L_1}$ with
$$
 L_0 z=(0,z_1,z_2),\qquad L_1 z=(z_3,0,0).
$$
Read $T$ by measuring the third bits and the first $X$ bases. For $S$, measure the first bits and the third $X$ bases. If the first-bit sum is $a$ and the product of the third signs is $(-1)^c$, the remaining action is $(X^a Z^c)\otimes(X^a Z^c)$ on the middle qubits. Measure the two local eigenbases and multiply eigenvalues, allowing imaginary local eigenvalues. This gives the stated separate product readouts. Complete unused bases arbitrarily. Thus $S^\Gamma,T^\Gamma$ are unitary by conjugating Bob's factors. For $ST$, $J=L_0+L_1$ cycles the triple; it fixes the line of $111$ and preserves its complementary even-parity plane. In local binary coordinates the line contributes a swap. On the plane $I+J$ is invertible, so partial transpose preserves the permutation: row $((I+J)x+Jy,y)$ and column $(x,Jx+(I+J)y)$ each determine the input. The swap transposes to twice the normalized Bell projector. This proves (4).

**Random assignments.** Independently for every block and coordinate $i$ choose a fair type $S$ or $T$ and an independent uniform binary linear functional on $G$. To represent $u\in G$ for coordinate $i$, use the tensor product $A_i(u)$ of:

- the diagonal character $Z(u)|h\rangle=\chi_u(h)|h\rangle$ on the $i$th register, and identity on the others;
- on each block its assigned type raised to the assigned functional evaluated at $u$.

The $M$ representations commute. For each $i$ its entire representation is simultaneously readable, because that coordinate uses only one type at each block. No joint LOCC measurement of all $M$ coordinates is assumed.


Put $P_{i,h}=q^{-1}\sum_u\chi_u(h) A_i(u)$. These are orthogonal character projectors summing to identity for each $i$. Any intersection of $r$ distinct coordinates with prescribed values has rank $D_s/q^r$: the additional registers make the trace of a product of characters vanish unless all frequencies are zero. Each $P_{i,h}$ is separable with an LOCC-readable product basis. In particular $P_{i,h}^\Gamma\succeq0$.


For $h=(x,z)$ let $B_h$ be the rank-one Bell projector on $d$ by $d$, applying $X^x Z^z$ on Bob's side of the standard pair. Set $N=qD_s$, $\omega=I/N$. Define
$$
 \sigma_i=D_s^{-1}\sum_h B_h\otimes P_{i,h},\qquad
 \rho_J=r^{-1}\sum_{i\in J}\sigma_i,\qquad
 \tau_J=\frac{q^{r-1}}{D_s}\sum_h B_h\otimes\prod_{i\in J} P_{i,h}. \tag{5}
$$
The ranks and commutation just proved normalize all three states. With $i$ known the parties read $h$ on the shield and correct the Bell error, getting $k$ perfect pairs decoupled from any extension. Conversely they can sample $h$, make the error and prepare the normalized shield projector by sampling the corresponding product vectors, starting from those pairs. Classical labels can be sampled publicly in this preparation; the advertised output is the marginal state, and distillation must work for its purification.

The two-way key of $k$ Bell pairs is $k$. For example, after retaining local purification workspaces, on each fixed public branch of a protocol on $n$ copies the state before final local readouts has Schmidt rank at most $d^n$. Conditional classical mutual information is at most $n\log d$ by the Holevo bound, whereas agreement and uniformity independent of the transcript imply a lower bound $(1-o(1))\log L_n-o(1)$ by entropy continuity and Fano for alphabet size $L_n$. The same equality follows directly as in [1]. This justifies the endpoint used in §2.

## 4. Uniform cancellation on all subsets

We will fix **one realization** of the assignments that works for every $J$. For a word $\mathbf u=(u_1,\ldots,u_M)\in G^M$ put
$$
 C_{\mathbf u}=\left(\prod_i A_i(u_i)\right)^\Gamma,
 \qquad W_v=\sum_h\chi_v(h) B_h^\Gamma.
$$
As in [2], $W_v$ is a Hermitian unitary: before transposition the sum for $v=(s,t')$ equals $P\otimes P$ with real $P=X^{t'}Z^s$, since this fixes the standard pair and picks up the character on the other Bell vectors. Thus $W_v=P\otimes P^T$.

By (5) and Fourier expansion,
$$
 (r\rho_J-\tau_J)^\Gamma=(r-1)\omega-
 \frac1N\sum_{\substack{\operatorname{supp}\mathbf u\subseteq J\\
                         |\operatorname{supp}\mathbf u|\ge2}}
 W_{\sum_i u_i}\otimes C_{\mathbf u}. \tag{6}
$$
Indeed the $r$ singleton families cancel the singleton terms in the intersection. Its one constant term subtracts from the $r$ constants, and all higher interactions occur only in the intersection. In particular (6) is zero at $r=1$.


Let $w(\mathbf u)$ count blocks at which both the $S$- and $T$-parities in the product are one. Put
$$
 F=N^{-1}\sum_{|\operatorname{supp}\mathbf u|\ge2}
 I_q\otimes |C_{\mathbf u}|.
$$
By (4), multiplication over blocks gives
$$
 \operatorname{Tr} F=\sum_{|\operatorname{supp}\mathbf u|\ge2}2^{-w(\mathbf u)},
 \qquad N\|F^\Gamma\|_\infty\le q^M .
$$
For a fixed word of support size $s\ge2$ the probability both types occur on that support at a given block is $1-2^{1-s}\ge1/2$. Conditioned on this event and the assignments of types, the two parities are independent unbiased bits because they use disjoint collections of fresh functionals, each collection containing a nonzero input. Thus the probability of a double hit is at least $1/8$ and the expected block factor is at most $15/16$. Different blocks are independent. By averaging there is an assignment with
$$
 \operatorname{Tr}F\le q^M(15/16)^m . \tag{7}
$$
It can for instance be specified by the first assignment meeting this rational test in a fixed enumeration. Neither efficiency nor separate choices for different subsets are needed.

Put $H=\omega+F$. Equation (6), domination of both signs of a Hermitian matrix by its absolute value, and $r-1\ge1$ when $r\ge2$ give
$$
 \pm(r\rho_J-\tau_J)^\Gamma\preceq (r-1)H,\qquad
 \pm\rho_J^\Gamma\preceq d H . \tag{8}
$$
The first also holds for $r=1$ by cancellation. The second follows from $\pm B_h^\Gamma\preceq I_q/d$ and the positive resolution $P_{i,h}^\Gamma$, first for each coordinate and then on averaging.


## 5. Collective tests on a specified sequence

We generalize [1, End Matter A]. For $r=|J|$ use the auxiliary orthonormal basis
$$
 u=(\sqrt r,1)^T/\sqrt{r+1},\qquad v=(1,-\sqrt r)^T/\sqrt{r+1}.
$$
Write $U=uu^T$, $V=vv^T$, $\mathcal W_J=U\otimes\rho_J-V\otimes\tau_J$ and
$$
 A=U-rV=\begin{pmatrix}0&\sqrt r\\\sqrt r&1-r\end{pmatrix},
 \qquad L_r=r\,\operatorname{diag}(1,(d+1)^2).
$$


Then
$$
 \pm\mathcal W_J^\Gamma\preceq L_r\otimes H . \tag{9}
$$
Indeed $L_r-(r-1)I\pm dA$ has first diagonal entry one and determinant at least $1+d(r+1)$. Therefore $L_r-(r-1)V$ dominates both signs of $dA$. Combine this with (8) and
$\mathcal W_J^\Gamma=A\otimes\rho_J^\Gamma+V\otimes(r\rho_J-\tau_J)^\Gamma$.
Here and below, two-sided domination tensorizes: if $Y\pm X,Z\pm T$ are positive semidefinite, average $(Y+X)\otimes(Z\pm T)$ and $(Y-X)\otimes(Z\mp T)$.

Fix any sequence $J_1,\ldots,J_n$. Abbreviate $r_i=|J_i|$, $\xi=\bigotimes_i\rho_{J_i}$. In the computational basis of the auxiliary spaces, project $\bigotimes_i u_i$ onto strings of weight at most
$$
 \ell=\min\left(n,\left\lfloor\sum_{i=1}^n \frac1{r_i+1}+n^{2/3}\right\rfloor\right).
$$
Let $a_n$ be its squared projected norm and $w$ the normalized projection. Then $1-a_n\le n^{-1/3}/4$ by Chebyshev, since the weight is a sum of independent, generally nonidentical Bernoulli variables of variance at most $1/4$ each. The floor creates no problem: an integer greater than the floor is greater than the real threshold.

Compress the tensor product of $\mathcal W_{J_i}$ along $w$, obtaining $Z$ on the physical space. The all-$u$ block in the product of the separate $u_i,v_i$ bases has weight $a_n$ and operator $\xi$. All other blocks are signed product states of trace norm one, with nonnegative compression weights summing to $1-a_n$. In the computational basis (9) applies. Thus
$$
 \|Z-\xi\|_1\le2(1-a_n),\qquad
 Z^\Gamma\preceq \left(\prod_i r_i\right)(d+1)^{2\ell} H^{\otimes n}.
$$
No positivity of $Z$ is required.


Let $0\preceq Q\preceq I$ and $0\preceq Q^\Gamma\preceq I$ be a collective test, and $z=\operatorname{Tr}(Q\omega^{\otimes n})$. For an expansion term $Y$ of $H^{\otimes n}$ with $F$ on $j$ sites,
$$
 0\le\operatorname{Tr}(Q^\Gamma Y)
 \le\min\{[q^M(15/16)^m]^j,\ z q^{Mj}\}.
$$
For the first bound use (7) and $Q^\Gamma\preceq I$. For the second move the transpose onto $Y$ and use $\|Y^\Gamma\|_\infty\le q^{Mj}/N^n$ and $\operatorname{Tr}Q=N^n z$. Take the weighted geometric mean with exponents $1/4,3/4$. Since $4\cdot15^{22}<16^{22}$,
$$
 q^M(15/16)^{m/4}< d^{2M}d^{-2(M+1)}=d^{-2}\le1/d .
$$
Summing the expansion and applying the two bounds for $Z$ yields
$$
 \operatorname{Tr}(Q\xi)\le
 2(1-a_n)+\left(\prod_i r_i\right)(d+1)^{2\ell}(1+1/d)^n z^{3/4}. \tag{10}
$$
In particular the same estimate holds whatever joint processing the test performs on that sequence.


## 6. From collective tests to the flagged key rate

Consider any key protocol on $n$ independent copies of the flagged source of (2), with key size $L_n$ and vanishing security and agreement error $\epsilon_n$. As a null input take the same distribution of classical flags, independent of a white payload $\omega^{\otimes n}$. With all flags held by Alice this is a product across the parties. Write $X,Y$ for the output keys and $T$ for the public transcript. Use the agreement-and-predictability test of [1, Lemma 1]:
$$
 X=Y=x,\qquad P_{\rm null}(X=x\mid T)\le (n+1)/L_n .
$$
The parties can compare their outputs after the protocol. Both effects are PPT since a coarse graining of product branch effects has this property, also under integration and closure. The null law dominates the actual one in support (restrict to the positive-probability flags). Conditioned on public communication history, local variables on the product null input are independent. Indeed a public message updates only the sender's conditional local state and tells the other party which local operation to use, preserving a product for each history. For a countable history, apply conditional probability convergence to events in the two private records up to any fixed earlier round, conditioning on longer and longer public prefixes. Independence at the full transcript then extends from cylinder events by a monotone class argument. This covers classical readouts from the limiting records. For almost-surely stopping protocols one may instead truncate after a finite number of messages with a fixed public abort output, at arbitrarily small additional error on the actual input. Hence the null acceptance is at most $(n+1)/L_n$ by conditioning also on $Y$. Under ideal uniform agreeing keys independent of $T$, at most a fraction $1/(n+1)$ of values fail per transcript. Actual acceptance is therefore at least $1-\epsilon_n-1/(n+1)$.


Restrict the test to the diagonal block of a particular flag sequence. Both PPT constraints persist because the flags are local. For that block denote its null acceptance by $z$ as in (10). The sequence has the same probability under both inputs. With probability at least $1/2$, $z\le 2(n+1)/L_n$ by Markov. With probability tending to one its actual acceptance tends to one (apply Markov to the conditional failure with threshold $\sqrt{\epsilon_n+1/(n+1)}$), and the empirical means of $\log r_i$ and $1/(r_i+1)$ lie within $n^{-1/4}$ of their expectations by Chebyshev. Thus we can select a sequence meeting all these requirements for each sufficiently large $n$.


Apply (10) to the selected blocks. Its additive error vanishes uniformly and its left side tends to one. Taking logs and dividing by $n$ gives
$$
 \frac34\limsup_n \frac{\log L_n}{n}
 \le \mathbb E\log r+2\log(d+1)\,\mathbb E\frac1{r+1}+\log(1+1/d).
$$
This proves (2) for arbitrary collective two-way protocols. Equivalently one can use finite protocol approximants at each fixed block length, taking their additional error to zero. Entanglement distillation gives key by measurement of near-perfect pairs, hence $D\le K$ as used above. In particular the joint estimate rules out any gain from combining the different types large enough to invalidate (3).

**Size and limits.** Alice uses $k+2kM+3m$ payload qubits, Bob $k+3m$. The depth, prefix and erasure registers add at most $\lceil\log(t+1)\rceil+t\log b+2$ qubits at Alice with padding. Fixed $b,t$ thus give local qubit counts $O_{b,t}(k)$ and both initial rates at least $k/M$. First take the rate limit $n\to\infty$ at fixed parameters and fixed assignments. Given a desired fraction strictly below $1-1/b$, choose a sufficiently large finite depth by (1), then let $k$ grow. A sequence of depths tending to infinity is also possible with $k/M\to\infty$; no uniform dimension prefactor is claimed in that limit.

## References

1. A.-X. Liu, X.-H. Yu and C.-F. Qiao, [Locking Two-Way Distillable Entanglement and the Secret Key Rate with One Classical Bit](https://arxiv.org/abs/2612.26590v1), 16 December 2026. Lemma 1, Theorem 1, Eqs. (9)–(23), p. 5 discussion, End Matter A–B. The original unboundedness result and the collective-test method are theirs.
2. X. Zhang and Z. Cui, [Smaller shields for one-bit locking of two distillation rates](https://github.com/DelicateNorman/pc-266/blob/5e6c026ba6a9362482ecdfb566ed3fb4d6032cae/submission/proof.md), [Physics Commons #2360](https://github.com/OpenRSI-Foundation/physics-commons/issues/2360), especially §4 on summing Bell characters.
3. [Physics Commons PC-266](https://openrsi.foundation/openrsi-physics/#commons/p/PC-266), remaining fraction question. Prior scope: [#133](https://github.com/OpenRSI-Foundation/physics-commons/issues/133) on reverse hashing, [#923](https://github.com/OpenRSI-Foundation/physics-commons/issues/923) on projections, and [#2634](https://github.com/OpenRSI-Foundation/physics-commons/issues/2634) on formal verification of [1].
