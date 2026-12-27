# What the precision requirement adds

[Results](../science/README.md) · [Model](../science/model.md) · [Bibliography](sources.bib)

## Distributed decoupling

[Lami, Li, Regula, Wang and Zhu](https://arxiv.org/abs/2612.29274v1) establish product optimality for entanglement cost at prescribed pair marginals. Section IV.C examines correlated binary flags in dilution. In that task the laboratories prepare a target from an entanglement supply. Here they already hold the block, and its source retains a reference. The question is how well they can remove that correlation without changing the block. Section I.A of their paper points to a separate distributed decoupling argument.

The closest operational comparison is [Zhu's public decoupling repository](https://github.com/Chengkai-Zhu/loccdecoupling/tree/339bb267d17e80ac1c68a49e2a9f818d597ca984). Its statements give a universal sublinear construction, a square-root threshold for entangled inputs with a product vector in their support and [a finite solution for a flagged Bell or product payload](https://github.com/Chengkai-Zhu/loccdecoupling/blob/339bb267d17e80ac1c68a49e2a9f818d597ca984/docs/FLAGGED.md). That account uses the full trace norm for joint error, twice our distance. We compare the stated results and derive our bounds independently.

The [two qutrit payloads](../science/example.md) have no product vector in their flagged support. The one-error converse above therefore does not apply to them. Requiring a small joint error on the scale of the marginal tolerance would be sufficient but would charge the same accuracy for two different objectives. Here correlations can disappear arbitrarily slowly while the whole block returns with a prescribed precision. This is why even the zero-budget endpoint can coexist with a positive cost at every stretched exponential precision.

[Mazzola, Renner and Sutter](https://arxiv.org/abs/2612.25104), Lemma 2.3, control the entanglement increase of a decorrelation channel for a full-rank simple spectrum. We require a concrete LOCC implementation with a hard supply of auxiliary Bell pairs. The [protocol](../science/construction.md) uses readable flags and pure conditional states throughout.

## Conversion ingredients

- [Nielsen](https://arxiv.org/abs/quant-ph/9811053) supplies the deterministic pure-state conversion criterion. [Horodecki, Oppenheim and Sparaciari](https://arxiv.org/abs/1706.05264) give steep approximations under majorization. We use the prefix form and account for the change from probability mass to quantum trace distance.
- [Jonathan and Plenio](https://arxiv.org/abs/quant-ph/9903054), [Vidal](https://arxiv.org/abs/quant-ph/9807077) and [Hayden, Terhal and Uhlmann](https://arxiv.org/abs/quant-ph/0011095) develop ensemble transformations, monotones and mixed-output approximations. The [conditional power-sum argument](../science/converse.md) uses the concavity principle. The additional step is to keep its error exponentially small after conditioning and centering.
- [Kumagai and Hayashi](https://arxiv.org/abs/1306.4166) analyze second-order conversions. [Chubb, Tomamichel and Korzekwa](https://arxiv.org/abs/1809.07778), Theorem 1, treat moderate deviations for fixed source and target distributions. At tolerance $`e^{-n^a}`$, the latter expansion is on a total scale of $`n^{(1+a)/2}`$. An unspecified smaller-order remainder there could exceed $`n^{a/2}`$. Our two word compositions approach each other with block length. The [uniform quantile estimate](../science/construction.md#proof-of-the-uniform-quantile-estimate) compares their inverse rate functions directly.
- [Adesso and Fang](https://arxiv.org/abs/2612.26557), Theorem 7, examine fixed-error preparation for qubit–qudit states. The cost of synthesizing a state from Bell pairs and the cost of removing a source's record from an already delivered state have different inputs.

## Probability estimates

The independent, non-identically distributed form of [Berry–Esseen](https://arxiv.org/abs/2602.06234) bounds the uniform distribution error by a constant times the sum of third absolute centered moments divided by the total variance to the three-halves power. We apply it under both the original and tilted laws. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) gives exponential concentration for the bounded tilted information variables in the converse. The [learning bridge](../learning/BRIDGE.md) covers the quantum prerequisites.

These comparisons concern the specified tasks and versions. They give no priority guarantee or general classification of mixed-state decoupling.
