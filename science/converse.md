# Why the marginal accuracy costs Bell pairs

[Results](README.md) · [Model](model.md) · [Construction](construction.md) · [References](../references/RELATED_WORK.md)

A source can keep a copy of the entire input flag word. Decoupling requires the output word to become independent of that record. Even on a fixed positive-probability event where the input has unusually low Rényi entropy, the output must still look typical. We quantify the Bell pairs this requires. For exact preservation we can use one fixed Rényi order. For a small marginal error, the useful order approaches one.

## A test that applies to every protocol

Write $`X=x`$ for the input word and $`q_x=\bigotimes_{j=1}^n q_{x_j}`$ for its Schmidt probabilities. Give the source a classical record of $`X`$. This extension can also be obtained by measuring a purification. The protocol leaves the source untouched.

At the end, measure both output flag registers. If they disagree or fall outside the allowed words, replace the output by one fixed matching word and a product payload. This local procedure with classical communication fixes the ideal state, so both error bounds still hold. It counts every run. Let $`Y=y`$ denote the resulting word, and let $`P`$ be the joint law of $`X,Y`$. Write $`p^n`$ for the product law of one word and $`P_0=p^n\otimes p^n`$. With marginal trace distance at most $`\epsilon_n`$ and vanishing global trace distance,

```math
P_X=p^n,\qquad
d_{\mathrm{TV}}(P_Y,p^n)\le \epsilon_n,\qquad
d_{\mathrm{TV}}(P,P_0)\to 0.
```

Condition on the input word. Refine all local operations into individual Kraus outcomes, including local discards by resolving the discarded systems in a basis. This gives pure output payloads $`|\phi\rangle`$ with sorted Schmidt probabilities $`z`$. Refinement is only for the proof. The original protocol need never observe the extra labels. All expectations below include these outcomes with their actual probabilities.

For $`0\lt\alpha\lt 1`$ put $`u=1-\alpha`$ and define

```math
M_\alpha(q)=\sum_j q_j^\alpha
=2^{u H_\alpha(q)}.
```

On every input word,

```math
\mathbb E[M_\alpha(z)\mid X=x]
\le 2^{u(b_n+H_\alpha(q_x))}. \quad(1)
```

Indeed, at each local instrument the other party's reduced states average to the previous reduced state. The sum of the eigenvalue powers of order $`\alpha`$ is concave. To see this, take diagonals in an eigenbasis of the average, use scalar concavity, and note that taking a diagonal mixes the eigenvalues by a doubly stochastic matrix. For each pure branch either party has the same nonzero reduced spectrum. Iterating the inequality through the finite rounds proves (1), since the initial Bell supply multiplies the power sum by $`2^{u b_n}`$. Unused pairs may be discarded. The argument also works with outcome integrals.

Let $`|\psi_y\rangle`$ be the desired pure payload. Testing its projector within each matching output flag block succeeds with certainty on the ideal marginal. Thus

```math
\mathbb E[1-|\langle\phi|\psi_Y\rangle|^2]
\le \epsilon_n.
```

In particular, with lists sorted and zero padded,

```math
d=\|z-q_Y\|_1,\qquad
\mathbb E d\le 2\sqrt{\epsilon_n}. \quad(2)
```

For this step, take the partial trace of the two pure states and use the trace norm bound on the distance of their sorted eigenvalue lists. To verify that bound for matrices $`A,B`$, the matrix $`C=B+(A-B)_+`$ dominates both. Each ordered eigenvalue of $`C`$ dominates its counterparts by the min-max principle, so the list distance is at most $`\mathrm{Tr}(2C-A-B)=\|A-B\|_1`$. The pure-state trace norm formula and Cauchy–Schwarz give (2).

## Exact preservation detects every spectral difference

Suppose two populated Schmidt spectra differ, after sorting and deleting zeros. Some fixed $`\alpha\in(0,1)`$ distinguishes them. Otherwise their power sums, finite sums of exponentials in $`\alpha`$, agree by analyticity at every positive order. Sending the order to infinity recovers the largest probability by taking roots, then its multiplicity by division. Removing those terms and repeating recovers the entire spectrum.

Put $`h_i=H_\alpha(q_i)`$ and $`h(x)=\sum_j h_{x_j}`$. Under exact preservation, (2) gives $`z=q_Y`$ almost surely. Equation (1) and Markov's inequality imply

```math
P\{h(Y)-h(X)\ge b_n+s\}\le 2^{-us}
\qquad(s\gt 0).
```

Under $`P_0`$, the difference divided by $`\sqrt n`$ tends to a centered normal with variance $`2\,\mathrm{Var}_p(h_i)\gt 0`$. If $`b_n\le B\sqrt n`$ along a subsequence, take $`s=\sqrt n`$. The event has probability bounded away from zero under $`P_0`$ and vanishing probability under $`P`$. Hence decoupling requires $`b_n/\sqrt n\to\infty`$.

## A stable test when the marginal can change

Now assume common entropy $`H`$ in bits and nonconstant information variances $`V_i`$ in bits squared. Fix $`t=n^a`$ with $`0\lt a\lt 1`$ and $`\epsilon_n\le e^{-t}`$. Choose a small constant $`c\gt 0`$ and use

```math
u=c\sqrt{t/n},\qquad \alpha=1-u.
```

An estimate using the full output dimension would charge even the smallest Schmidt coefficients for the error in (2). Instead, for each word $`y`$, retain entries of $`q_y`$ whose self-information is at most $`nH+\sqrt{nt}`$. There are at most $`D=2^{nH+\sqrt{nt}}`$ such entries.

These entries retain at least a fraction $`1-e^{-\kappa t}`$ of $`M_\alpha(q_y)`$ for a constant $`\kappa\gt 0`$ uniform in $`y`$. Indeed, sample indices independently at each letter with probability proportional to $`q_i(j)^\alpha`$ on the positive support. The probability of an index string is its contribution to the power sum divided by the total. The random variables $`-\log_2 q_i(j)`$ are uniformly bounded and have means $`H+O(u)`$ under these tilted laws, by differentiability on the fixed finite alphabet. Choose $`c`$ small enough that the total mean is at most $`nH+\sqrt{nt}/2`$. Hoeffding's inequality gives the claim.

On the retained indices, use $`|v^\alpha-w^\alpha|\le |v-w|^\alpha`$ for nonnegative numbers and sum by Hölder's inequality. Every branch then satisfies

```math
M_\alpha(z)
\ge (1-e^{-\kappa t})M_\alpha(q_Y)-D^u d^\alpha.
```

Divide (1) and this lower bound by $`2^{u(b_n+H_\alpha(q_x))}`$. Since $`H_\alpha(q_x)\ge nH`$, the multiplier on $`d^\alpha`$ is at most $`2^{ct}`$. Shrink $`c`$ if necessary so $`c\ln 2\lt 1/8`$. By (2) and concavity,

```math
2^{ct}\mathbb E d^\alpha
\le 2^{ct}(2e^{-t/2})^\alpha
=O(e^{-\gamma t})
```

for some $`\gamma\gt 0`$. Define $`\Delta=H_\alpha(q_Y)-H_\alpha(q_X)-b_n`$. For every event $`A`$ determined by the input word, averaging the normalized inequalities gives

```math
(1-e^{-\kappa t})\mathbb E[\mathbf 1_A 2^{u\Delta}]
\le P(A)+O(e^{-\gamma t}).
```

Use $`2^v\ge 1+v\ln 2`$ and cancel the constant terms. For some $`\eta\gt 0`$,

```math
u\,\mathbb E[\mathbf 1_A\Delta]\le O(e^{-\eta t}). \quad(3)
```

This centering matters even for a fixed power law. When $`a\lt 1/2`$, a gap of order $`\sqrt t`$ in entropy gives an exponent of order $`t/\sqrt n\to 0`$. A constant loss in the retained moment would overwhelm the signal.

## A low-variance input event

Let $`k_i,l_i`$ count letter $`i`$ in $`X,Y`$ respectively. Put

```math
Z_X=\sum_i V_i\frac{k_i-np_i}{\sqrt n},\qquad
Z_Y=\sum_i V_i\frac{l_i-np_i}{\sqrt n}.
```

The second moments of all the normalized counts are bounded. This is immediate for the input. For the output, the square of a normalized count is at most $`n`$, so its expectation differs from the product-law value by at most $`n e^{-t}`$. Consequently, for every input event $`A`$,

```math
\mathbb E[\mathbf 1_A Z_Y]=o(1).
```

Indeed this expectation is zero under $`P_0`$. Truncating $`Z_Y`$ at magnitude $`M`$ costs $`O(1/M)`$ under either law, and for fixed $`M`$ the bounded expectations converge by total variation. This uses no rate for global decoupling.

The Taylor expansion of the log moment generating function of the self-information gives, uniformly in the letters,

```math
H_{1-u}(q_i)=H+\frac{\ln 2}{2}uV_i+O(u^2).
```

Since the two count vectors both sum to $`n`$, the common term cancels. The remainder in the difference has expected absolute value at most $`O(u^2\sqrt n)=o(\sqrt t)`$, by the count bounds. Thus, writing $`C=c(\ln 2)/2`$,

```math
\frac{\mathbb E[\mathbf 1_A\Delta]}{\sqrt t}
=-C\,\mathbb E[\mathbf 1_A Z_X]
-\frac{b_n}{\sqrt t}P(A)+o(1).
```

If $`b_n\le B\sqrt t`$ on a subsequence, fix $`L\gt B/C`$ and take $`A=\{Z_X\le -L\}`$. The central limit theorem gives a positive limiting probability since $`\mathrm{Var}_p(V_i)\gt 0`$. The last display is bounded below by $`(CL-B)P(A)+o(1)`$. The left side of (3) is therefore at least a positive constant times $`u\sqrt t=ct/\sqrt n`$. This exceeds its exponentially small upper bound for every fixed $`0\lt a\lt 1`$.

It follows that $`b_n/\sqrt t\to\infty`$ is necessary. The [construction](construction.md) explains how to achieve this scale.
