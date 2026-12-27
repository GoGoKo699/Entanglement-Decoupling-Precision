# Two accuracy requirements and one Bell budget

[Overview](../README.md) · [Model](model.md) · [Example](example.md) · [Construction](construction.md) · [Converse](converse.md)

## Statements

Use the [model](model.md) with a fixed finite ensemble of pure payloads and an orthogonal flag at each laboratory. The source may hold any extension of the independent deliveries. Choose a nonnegative integer budget $`b_n`$ for every block length. Every assertion below requires a sequence of deterministic LOCC protocols with joint error $`g_n\to0`$.

**Theorem 1 · Equal entropies.** Suppose all populated payloads have the same entropy of entanglement.

1. With no additional constraint on the marginal error, zero extra Bell pairs suffice. The construction gives $`g_n=O(n^{-1/4})`$.
2. If the information variances differ, fix any $`0\lt a\lt1`$. A sequence with $`\epsilon_n\le e^{-n^a}`$ exists exactly when $`b_n/n^{a/2}\to\infty`$.

The variance is computed *within* each letter's squared Schmidt probabilities. Even with identical entropies the fluctuations can differ. For instance $`\lceil n^{1/4}\ln(n+1)\rceil`$ pairs suffice for $`a=1/2`$, whereas any constant times $`n^{1/4}`$ fails. No optimal error at a fixed multiple is asserted.

**Theorem 2 · Exact marginal.** For arbitrary payload entropies, suppose the entire output marginal must equal the entire input marginal. If two populated payloads have distinct sorted Schmidt probabilities, the necessary and sufficient condition is $`b_n/\sqrt n\to\infty`$. If all lists agree, zero pairs give zero joint error at every length. Indeed Alice and Bob may measure the original label, draw an independent label and apply local changes of Schmidt bases. After discarding the original record the conditional output no longer depends on it.

**Finite example.** For the [two equiprobable qutrit payloads](example.md), exact preservation at zero extra cost gives minimum joint error $`1-4^{-n}\binom{2n}{n}`$. The source can always detect that the number of occurrences of each letter has been preserved. This is stronger than a failure to converge to zero.

## Proof map

| Step | Role in the argument |
|---|---|
| [Measure the input flags](construction.md#removing-a-quantum-record) | Conditioning on a pure payload removes its correlations with any reference. Redraw within a typical set to keep the word law stationary. |
| [Compare information distributions](construction.md#from-information-tails-to-an-locc-protocol) | A uniform distribution-function deficit bounds all ordered prefix deficits and permits a deterministic conversion. |
| [Control rare quantiles](construction.md#proof-of-the-uniform-quantile-estimate) | A common tilt calculation tracks how a tail quantile changes with the letter counts, even at jumps. |
| [Test arbitrary protocols](converse.md#a-test-that-applies-to-every-protocol) | A classical reference supplies a necessary test. Concavity bounds the conditional Schmidt power sums of every LOCC output. |
| [Center the tilted moment](converse.md#a-stable-test-when-the-marginal-can-change) | The near-one Rényi entropy detects variance differences without requiring a rate for joint decoupling. |
| [Require exact preservation](converse.md#exact-preservation-detects-every-spectral-difference) | One fixed Rényi order detects any pair of different spectra. Replacing the mismatched letters gives [sufficiency](construction.md#exact-marginal-for-any-finite-ensemble). |

## Interpretation and limits

The typical counts fluctuate on the square-root scale. Replacing every differing letter is enough for the exact task. With a small tolerance, equal means allow collective conversion to exploit the similarity of the spectra. A demand for better precision makes more distant tails relevant, so the variance of each letter begins to matter.

The ideal joint state always uses the original laboratory marginal. Requiring a fast rate only for the marginal leaves the residual source correlation free to decay slowly. This distinction is essential to both bounds. The construction does not promise that the source loses its record at the same exponential rate. A reference that receives the discarded transcript would define another task.

For equal entropy and equal variance but different spectra, the ordinary and exact endpoints still apply. The intermediate threshold in that case remains open here. The statements do not extend by assumption to hidden labels or mixed conditional payloads. See the [literature comparison](../references/RELATED_WORK.md).
