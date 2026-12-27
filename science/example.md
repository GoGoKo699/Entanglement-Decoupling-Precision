# How much of a word survives exact preservation?

[Results](README.md) · [Model](model.md) · [Finite checks](../verification/README.md)

## Two qutrit pairs with one entropy

Take a fair label. In the indicated local bases a probability list $`q`$ represents $`\sum_j\sqrt{q_j}|jj\rangle`$. Use

```math
q_A=(12,3,3)/18,\qquad q_B=(9,8,1)/18 .
```

Here the letters A and B name payloads. Each laboratory needs a binary flag and a qutrit per copy. Both payloads have rank three. Their entropy agrees exactly because

```math
12^{12}3^6=9^9 8^8 1^1=2^{24}3^{18}.
```

Writing $`s=\log_2 3`$, direct summation gives

```math
\begin{aligned}
H_A=H_B&=s-1/3,\\
V_A&=8/9,\\
V_B&=s^2-8s/3+20/9 .
\end{aligned}
```

In particular $`V_B=(s-4/3)^2+4/9\lt 8/9`$ since $`1\lt s\lt2`$. The distinction already appears in the square-root sums, which are $`4\sqrt3/\sqrt{18}`$ and $`(4+2\sqrt2)/\sqrt{18}`$. The flagged support contains no product vector. Projecting any nonzero vector in the support onto a populated flag by local projections would give an entangled pure payload, impossible starting from a product.

## Optimal error at zero budget

**Claim.** At $`b_n=0`$ with exact laboratory output, the least possible worst-extension global error is

```math
g_n^\star=1-\frac{\binom{2n}{n}}{4^n}.
```

For the lower bound let the source retain the classical word $`X`$. Measure the output word $`Y`$. Both have the same distribution by exact preservation. The conditional moment inequality in the [converse](converse.md) gives

```math
\mathbb E[W(Y)\mid X]\le W(X),\qquad
W(x)=\sum_j\sqrt{q_x(j)} .
```

The two expectations agree, so there is equality almost surely. The mixed second moment is then $`\mathbb E[W(X)W(Y)]=\mathbb E W(X)^2`$. Equal second moments force $`W(X)=W(Y)`$ almost surely. The product rule for $`W`$ and the different one-letter values imply that the number of A labels is preserved on every populated transition.

For independent words the counts agree with probability

```math
\sum_{k=0}^n\left(2^{-n}\binom nk\right)^2
=4^{-n}\binom{2n}n .
```

Testing agreement gives the claimed lower bound. To attain it, measure the input flags, draw a uniform new word with the same count, and permute the pairs locally. For a classical record of the original word, the conditional distance to the independent word law is one minus the probability of its count class. Average this distance. For a quantum record the post-measurement state is obtained from that classical record by preparing a conditional reference state, as in the [construction](construction.md). Contractivity gives the same upper bound.

Already at two copies the optimal error is $`5/8`$. By Stirling's formula it tends to one, with deficit asymptotic to $`1/\sqrt{\pi n}`$. In contrast, allowing the marginal to converge without a rate constraint gives a zero-budget protocol whose global error tends to zero. The difference is visible without changing the state, the source or the allowed operations.

## Why a single threshold can mislead

A one-letter conversion from either payload to the other with one Bell pair passes every sorted prefix test. Yet the information distribution functions cross. For instance, in the A to B direction the input probabilities after splitting include two entries of size $`1/3`$. At threshold $`1/12`$ the input contributes unit mass, while the target contributes $`17/18`$. The distribution comparison used in the construction is sufficient and can fail for a perfectly feasible conversion.

The opposite shortcut, testing just the largest coefficient, can admit impossible conversions. For fourteen B letters and one extra Bell pair aimed at fourteen A letters, the largest entry fits. At the probability threshold $`u=39182082048/(2\cdot18^{14})`$, however, the input sum of excesses $`\sum_j(P_j-u)_+`$ exceeds the output sum by $`2214792305011668/(2\cdot18^{14})`$. This violates majorization. The [integer test](../verification/check.py) constructs both lists by multiplicities.
