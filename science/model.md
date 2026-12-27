# A shared state and an inaccessible source

[Results](README.md) · [Example](example.md) · [Construction](construction.md) · [Converse](converse.md)

Imagine a source that distributes entangled pairs and keeps a record. Alice and Bob want a fresh batch with the same statistics. Their agreement covers everything either laboratory could measure jointly on the batch. They also want to eliminate the source's ability to predict those measurements. A specification on one copy at a time would miss changes in the correlations among copies.

## A readable label and a pure payload

Fix a finite alphabet with probabilities $`p_i\gt 0`$. Alice and Bob each have an orthogonal label register and one share of a pure state $`|\psi_i\rangle`$. A single delivery has density matrix

```math
\omega=\sum_i p_i |ii\rangle\langle ii|
 \otimes |\psi_i\rangle\langle\psi_i|.
```

All systems are finite dimensional. The state and the local Schmidt bases are known. The positive eigenvalues of either reduced payload, sorted in decreasing order, form $`q_i`$. These are probabilities, the **squares** of Schmidt coefficients. For $`J\sim q_i`$ define

```math
Z_i=-\log_2 q_i(J),\qquad
H_i=\mathbb E Z_i,\qquad V_i=\mathrm{Var}(Z_i).
```

We measure $`H_i`$ in bits and $`V_i`$ in bits squared. The logarithm $`\ln`$ is natural. A word $`x`$ has probability $`\pi(x)=\prod_j p_{x_j}`$, conditional pure payload $`|\psi_x\rangle=\bigotimes_j|\psi_{x_j}\rangle`$ and Schmidt law $`q_x=\bigotimes_j q_{x_j}`$, sorted as needed. Its type is its vector of letter counts divided by the word length.

## Two error requirements

At block length $`n`$, write $`AB`$ for all retained registers, including flags. The input $`\rho_{ABR}`$ may be **any extension** of $`\omega^{\otimes n}`$. The source holds $`R`$ and never participates. An allowed purification is

```math
\sum_x\sqrt{\pi(x)}\,|xx\rangle|\psi_x\rangle|x\rangle_R .
```

Thus an initially classical label in the laboratory marginal can be coherent with a source. Every extension can be obtained by a channel on this purifying system. A lower bound may choose a classical word record, and an upper bound must also handle the coherent input.

One deterministic protocol is chosen before the extension. It uses finite rounds of local operations and classical communication (LOCC) on the block and at most $`b_n`$ independent extra Bell pairs on every branch. Each pair is a maximally entangled pair of qubits. Local ancillas, randomness and classical messages are free. There is no borrowed entanglement, postselection, external quantum link or access to the source. Outcomes are averaged. Only the prescribed registers are returned, with discarded systems and laboratory transcripts inaccessible to the source.

For output $`\sigma`$ use the half trace norm $`D(\rho,\tau)=\|\rho-\tau\|_1/2`$. Define

```math
\begin{aligned}
\epsilon_n&=D(\sigma_{AB},\omega^{\otimes n}),\\
g_n&=\sup_{\rho_{ABR}}
 D(\sigma_{ABR},\omega^{\otimes n}\otimes\rho_R).
\end{aligned}
```

The marginal is the same for all extensions. Discarding the source establishes $`\epsilon_n\le g_n`$. Every task requires $`g_n\to0`$. We can separately impose a faster decay on $`\epsilon_n`$ or require it to be zero. Exact preservation leaves room for residual correlation at finite block length. Measuring all input flags and independently drawing new flags is easy. Matching the new payloads with the available entanglement is the operational constraint.

## Conversion convention

For probability vectors padded by zeros, $`P\prec Q`$ means every sum of the largest entries of $`P`$ is at most the corresponding sum for $`Q`$. Nielsen's theorem makes this the criterion for a deterministic pure-state conversion **from** $`P`$ **to** $`Q`$ under LOCC. For example a Bell pair can become a product state. This criterion applies to one conditional transformation. The [converse](converse.md) covers protocols without any such prescribed decomposition, including those that process flags coherently.
