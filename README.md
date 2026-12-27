# Entanglement decoupling precision

**How much entanglement does it take to erase a source's record while keeping the shared state intact?**

Alice and Bob receive many entangled pairs. Each pair comes with a label they can both read. A source may hold a purification of the entire delivery. Alice and Bob want a batch that looks the same in their laboratories and is independent of the source.

For [two qutrit states](science/example.md) with **the same entropy and Schmidt rank**, the answer depends on how precisely Alice and Bob must preserve their state. With no extra Bell pairs, the best joint error tends to **zero** if the output may converge at its own pace and to **one** if the output must be preserved exactly.

## What determines the cost?

All rows require vanishing joint trace distance from the original block state times the source marginal. The extra requirement concerns the **entire laboratory block** of $`n`$ copies.

| Allowed error in the laboratory block | Extra Bell pairs $`b_n`$ |
|---|---|
| No separate rate requirement | Zero suffice |
| At most $`e^{-\sqrt n}`$ | $`b_n/n^{1/4}\to\infty`$ |
| At most $`e^{-n^a}`$ for fixed $`0\lt a\lt1`$ | $`b_n/n^{a/2}\to\infty`$ |
| Exactly zero | $`b_n/\sqrt n\to\infty`$ |

The ratio conditions are necessary and sufficient. A fixed multiple of the displayed scale fails. The table applies to any fixed finite ensemble of locally flagged pure states with equal entanglement entropy and unequal information variances. The exact-preservation result extends to every such flagged ensemble with at least two distinct Schmidt spectra.

## How the protocol works

Read the labels and choose a fresh typical word. Reuse the shared entanglement through a collective pure-state conversion, paying for the difference between the tails of the two Schmidt distributions. Leaving rare words untouched preserves their correct probabilities. To see why cheaper protocols fail, examine an input with an unusually low count of the higher-variance letter. Independence requires typical output labels even then.

The budget applies on every branch of local operations and classical communication. There is no postselection, entangled catalyst or access to the source. The result prices entanglement. It gives no efficient circuit bound.

## Read and reproduce

- [Results and proof map](science/README.md) lead to the [model](science/model.md), [construction](science/construction.md) and [converse](science/converse.md).
- [Worked example](science/example.md) gives the optimal finite-block error with exact preservation and zero extra Bell pairs.
- [Learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md) connect pure-state conversion to the precision law.
- [Related work](references/RELATED_WORK.md) separates existing conversion and decoupling results from the two error requirements here. [Reading routes](llms.txt) give direct paths by question.

Run `python3 verification/check.py` with Python 3.10 or later. The [six finite checks](verification/README.md) include independent comparisons of sorted Schmidt probabilities and sums above a threshold. The asymptotic thresholds are proved analytically.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
