# Redrawing the labels

[Results](README.md) · [Model](model.md) · [Converse](converse.md) · [References](../references/RELATED_WORK.md)

Keep the entanglement in the letters shared by two words. Change only what the new word requires. This preserves the output marginal exactly. Allowing a small error opens a second possibility. The two *whole words* can have very similar ordered Schmidt probabilities even when many of their letters differ.

## Removing a quantum record

Write $`\pi(x)=\prod_{h=1}^n p_{x_h}`$ and let $`\psi_x`$ denote the product of the conditional pure states. Let $`\omega_x`$ include both copies of the word flag, so that $`\omega^{\otimes n}=\sum_x\pi(x)\omega_x`$.

Alice measures her flags in the word basis and sends the outcome to Bob. In any extension of the input, the conditional state on the two parties is pure. It must factor from the reference. The measured state therefore has the form

```math
\sum_x \pi(x)\,\omega_x\otimes\rho_R^x,
\qquad \sum_x \pi(x)\rho_R^x=\rho_R.
```

The reference states can overlap. The parties never need to distinguish them. All classical transcripts, old flags and unused systems are discarded after the protocol.

Choose a set of words $`G`$ of positive probability and put $`\beta=1-\pi(G)`$. For an input in $`G`$, draw a fresh word $`y`$ from $`\pi(\cdot\mid G)`$ and send it to the other party. Outside $`G`$, return the original word and state. The law of the new word is **exactly** $`\pi`$. In particular, the rare inputs left unchanged supply precisely the rare output labels.

Suppose that for every pair in $`G`$ we can convert $`\psi_x`$ to within trace distance $`\epsilon`$ of $`\psi_y`$ and set both flags to $`y`$. Denote the final state by $`\sigma`$. Then

```math
\begin{aligned}
D(\sigma_{AB},\omega^{\otimes n}) &\le \epsilon,\\
D(\sigma_{ABR},\omega^{\otimes n}\otimes\rho_R)
 &\le \epsilon+2\beta.
\end{aligned}
```

Indeed, the ideal redraw preserves the marginal. Given any good input its ideal output is the target conditioned on $`G`$, at distance $`\beta`$ from the full target by orthogonality of the flags. On the remaining inputs use the bound one. Convexity and tensoring with the same $`\rho_R^x`$ give the joint estimate. These bounds are uniform over extensions, including a purification.

## Exact marginal for any finite ensemble

If all sorted Schmidt probabilities agree, draw the output word independently on the full alphabet. For each position, local unitaries send the input Schmidt bases to the requested bases. Both errors are zero at every block length without any Bell pairs.

Let $`k`$ and $`l`$ count the letters of $`x`$ and $`y`$. Use the good set

```math
G_n=\{x:\|k-np\|_1\le d_n\sqrt n\},
\qquad d_n\to\infty.
```

Its complement has probability $`O(d_n^{-2})`$ by the second moments of the counts. Local permutations match all but $`\|k-l\|_1/2\le d_n\sqrt n`$ positions of two good words. Discard the unmatched inputs. If the largest Schmidt rank of a letter is $`M`$, each replacement costs at most $`\lceil\log_2 M\rceil`$ Bell pairs. Alice prepares it locally and teleports Bob's share on its Schmidt support. Final local permutations put the letters in the required order.

For $`b_n/\sqrt n\to\infty`$, take $`d_n`$ growing slowly enough that this cost fits the budget on **every** branch. The redraw has $`\epsilon=0`$ and vanishing joint error. This part needs no entropy or variance assumption.

## From information tails to an LOCC protocol

For a probability vector $`P`$, sample $`J\sim P`$ and set $`S_P=-\log_2 P_J`$. Only positive entries are sampled. A tensor product with $`b`$ Bell pairs shifts this random variable by exactly $`b`$ bits.

Let $`P`$ be the input Schmidt probabilities including the Bell supply and $`Q`$ the desired output probabilities. Suppose their information distribution functions obey

```math
F_P(s)\le F_Q(s)+\delta
\quad\text{for all real }s.
```

This suffices for a deterministic pure output at trace distance at most $`\sqrt{2\delta}`$. To see why, write $`L_P(m)`$ for the mass of the largest $`m`$ entries. Pad both lists with zeros to equal length. For $`u\ge0`$,

```math
\begin{aligned}
\sum_j(P_j-u)_+ &= \mathbb E (1-u2^{S_P})_+,\\
L_P(m)&=\min_{u\ge0}\left[mu+\sum_j(P_j-u)_+\right].
\end{aligned}
```

The test in the expectation is nonincreasing and takes values in $`[0,1]`$. Integrating its level sets therefore gives $`L_P(m)\le L_Q(m)+\delta`$. For the minimum formula, take the threshold at the entry of rank $`m`$.

Move up to $`\delta`$ mass from the end of the sorted target to its first entry, stopping if that entry reaches one. The new prefix masses are $`\min(1,L_Q(m)+\delta)`$ for $`m\ge1`$. Hence the new vector majorizes $`P`$. Nielsen's theorem provides an exact LOCC conversion to this vector in the target Schmidt bases. Its overlap with the desired state is at least the common probability mass $`1-\delta`$, proving the trace bound. This is the steep approximation from approximate majorization. The information test uses every threshold, so no rank discretization error is needed.

## No Bell pairs when the marginal error may vanish freely

From now on all letters have the same entropy $`H`$ in bits. Write $`Z_i=-\log_2 q_{i,J}`$ for $`J\sim q_i`$, and put

```math
V_i=\mathbb E(Z_i-H)^2,
\qquad V(r)=\sum_i r_i V_i .
```

For a word of type $`r=k/n`$ the information sum $`S_r`$ has mean $`nH`$ and variance $`nV(r)`$. If $`V(p)=0`$, all letters are uniform on Schmidt supports of equal size. Local basis changes then allow an independent redraw on all words exactly. Otherwise fix a small closed convex neighborhood of $`p`$ in the simplex on which $`V(r)`$ is bounded below by a positive constant.

Draw $`y`$ independently on all words. For types $`r=k/n`$ and $`s=l/n`$ in that neighborhood, the Berry–Esseen theorem for independent summands gives

```math
\sup_u |F_{S_r}(u)-F_{S_s}(u)|
 \le C\big(n^{-1/2}+\|r-s\|_1\big).
```

Indeed the centered letters are bounded. The two approximating normals share a mean, and the derivative of their distribution functions with respect to the variance per letter is uniformly bounded. Outside the neighborhood use error one. Each random type has expected distance $`O(n^{-1/2})`$ from $`p`$ and leaves the neighborhood with probability $`O(n^{-1})`$. The preceding conversion and concavity of the square root give average trace error $`O(n^{-1/4})`$. The independent ideal redraw is a product with the reference, so the same bound holds jointly. This estimate makes no claim of an optimal polynomial rate.

## Exponentially small marginal error

Fix $`0\lt a\lt1`$ and $`t=n^a`$. The absolute Berry–Esseen error above is too large for a marginal tolerance $`e^{-t}`$. Instead compare the information quantiles at the same tail probability. The key is that all terms of the rate function vary smoothly with the type. Approximating each quantile separately by its leading Gaussian term could lose more bits than the budget permits.

Let $`Q_r(u)=\inf\{v:\Pr(S_r\le v)\ge u\}`$, and let $`\Phi`$ be the standard normal distribution function. Uniformly over the neighborhood and $`|z|\le3\sqrt t`$ we will show

```math
|Q_r(\Phi(z))-Q_s(\Phi(z))|
 \le C\big(1+\sqrt n\,|z|\,\|r-s\|_1\big).
\quad(1)
```

First apply (1) to two good words. Use the same standard normal draw $`z`$ to generate both quantiles. Except on a set of probability at most $`\delta=2\Phi(-3\sqrt t)`$, the input plus $`C'(1+d_n\sqrt t)`$ bits is at least the target information. This coupling proves the one-sided distribution inequality above. It is a proof of majorization, so the parties need no observation of a Schmidt index.

If $`b_n/\sqrt t\to\infty`$, choose $`d_n\to\infty`$ with $`d_n=o(\sqrt n)`$ and $`d_n\sqrt t=o(b_n)`$. Then all good types lie in the neighborhood for large $`n`$, and the available integer budget covers the shift. The trace error on each good pair satisfies

```math
\sqrt{2\delta}\le \sqrt{2}\,e^{-9t/4}\le e^{-t}.
```

The conditional redraw now gives the required marginal precision and vanishing joint error. One may return the input unchanged at any exceptional small block lengths. The construction bounds Bell consumption. It does not bound classical computation or the complexity of implementing the majorization protocol.

## Proof of the uniform quantile estimate

We use natural exponentials for tilting, with the information variables still in bits. Fix a sign $`h\in\{-1,1\}`$. The signed centered sum $`T=h(S_r-nH)`$ has log moment generating function $`nK_r(\lambda)`$, where the dependence on the sign is suppressed and

```math
K_r(\lambda)=\sum_i r_i\ln\mathbb E e^{\lambda h(Z_i-H)} .
```

Near zero, $`K_r'(0)=0`$ and $`K_r''(0)=V(r)`$ is uniformly positive. For a small nonnegative displacement $`y`$ per letter, solve $`K_r'(\lambda)=y`$ and define

```math
I_r(y)=\lambda y-K_r(\lambda),
\qquad w=\sqrt{2nI_r(y)} .
```

The inverse displacement $`y=g_r(w/\sqrt n)`$ is smooth in both arguments. In fact $`2I_r(y)/y^2`$ extends analytically to $`1/V(r)`$ at zero. Inverting $`y\sqrt{2I_r(y)/y^2}`$ there gives

```math
g_r(0)=0,\qquad g_r'(0)=\sqrt{V(r)},
\qquad \|\nabla_r g_r(v)\|\le C v
```

for small $`v\ge0`$. The last estimate follows from a bounded mixed derivative in simplex coordinates. Compactness and finite support make the bounds uniform for both signs.

### A relative tail estimate

Tilt the product law by $`e^{\lambda T-nK_r(\lambda)}`$. Under this law the summands remain independent and bounded. The sum has mean $`ny`$ and variance $`nK_r''(\lambda)`$ comparable to $`n`$. Write

```math
U=\frac{T-ny}{\sqrt{nK_r''(\lambda)}},
\qquad v=\lambda\sqrt{nK_r''(\lambda)}.
```

Undo the tilt and apply Berry–Esseen under the tilted law. Write $`\diamond`$ for either a strict or a weak upper-tail comparison. In both cases

```math
\begin{aligned}
\Pr(T\diamond ny)
 &= e^{-w^2/2}\mathbb E_\lambda
  [e^{-vU}\mathbf 1_{\{U\diamond0\}}]\\
 &= e^{-w^2/2}\big[ M(v)+O(n^{-1/2})\big],\\
M(v)&=\int_0^\infty e^{-vu}\,d\Phi(u)
      =e^{v^2/2}\Phi(-v).
\end{aligned}
```

The test against the tilted distribution has total variation at most two, including its jump at zero. Thus the bound applies to both choices of endpoint, even for a lattice distribution.

For $`v\ge0`$, the integral gives $`M(v)\asymp(1+v)^{-1}`$ and $`|M'(v)|\le C(1+v)^{-2}`$. For the lower bound integrate up to $`1/(1+v)`$. For the upper bounds use the bounded normal density for $`v\ge1`$ and the finite normal moments otherwise. Taylor expansion at zero gives $`v=w+O(w^2/\sqrt n)`$. Consequently, for $`0\le w\le4\sqrt t`$,

```math
\ln\Pr(T\diamond ny)
 =\ln\Phi(-w)+O\big((1+w)/\sqrt n\big).
\quad(2)
```

Indeed the relative Berry–Esseen error is $`O((1+v)/\sqrt n)=o(1)`$, and the logarithms of $`M(v)`$ and $`M(w)`$ differ by $`O(w/\sqrt n)`$.

### Inversion including ties

Set $`u=\Phi(z)`$, $`z_0=|z|`$ and choose $`h`$ according to the sign of $`z`$, using the positive sign at zero. The definition of a quantile places $`c=h(Q_r(u)-nH)`$ between the strict and weak tail tests in the sense that

```math
\Pr(T\gt c)\le\Phi(-z_0)\le\Pr(T\ge c).
```

For $`1\le z_0\le3\sqrt t`$ use (2) at $`w=z_0\pm L/\sqrt n`$. The magnitude of the derivative of $`\ln\Phi(-w)`$ is comparable to $`1+w`$ by the bounds on $`M`$. A sufficiently large fixed $`L`$ makes the strict tail at the lower threshold larger than $`\Phi(-z_0)`$ and the weak tail at the upper threshold smaller. Thus the corresponding two displacements bracket $`c`$. The derivative of $`g_r`$ is bounded, so the resulting uncertainty in the sum is only $`O(1)`$ bits.

For $`z_0\le1`$, ordinary Berry–Esseen and the positive normal density on a fixed central interval give a Gaussian quantile error of $`O(1)`$ bits. Taylor expansion of $`g_r`$ gives the same expression in both ranges,

```math
Q_r(\Phi(z))=nH+h n g_r(z_0/\sqrt n)+O(1).
```

Subtract this expression for the two types and use the derivative bound in the type variable. This proves (1), including repeated Schmidt probabilities.

[Continue to the converse](converse.md) · [Return to the results](README.md)
