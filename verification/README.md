# Reproduce the finite checks

From the repository root, with Python 3.10 or later and its standard library, run

```sh
python3 verification/check.py
```

Expect six tests and a final `OK`. No input files, network, random seed or numerical optimizer are needed. Counts, rational moments, thresholds and the entropy identity use integers or rational arithmetic. The entropy and variance formulas also have floating-point checks to fourteen decimal places.

| Test in [check.py](check.py) | What it can catch |
|---|---|
| `test_spectra` | Wrong normalization, equal-entropy arithmetic, variance or power sums for the two [payloads](../science/example.md). |
| `test_type_resampling` | A missing count degeneracy or factor of two in the joint trace distance, through 24 copies. |
| `test_all_small_conversions` | Incorrect Bell splitting, tie handling or majorization direction. Compares explicit tensor prefixes with multinomial excess masses for all input and output counts through six copies, with budgets from zero to twice the length. |
| `test_shifted_raw_bound` | Wrong sign of a shift in an information tail bound, at every input jump through four copies. |
| `test_raw_order_is_stronger` | The false claim that ordering the unmodified information distributions is necessary for pure-state conversion. |
| `test_interior_obstruction` | A conversion at fourteen copies for which the leading probability fits but an interior threshold fails. |

## Two different distribution tests

The input includes the extra Bell pairs. For a threshold on probabilities, the excess mass subtracts the threshold from each larger entry before summing. This is the piecewise linear function in the [prefix proof](../science/construction.md#from-information-tails-to-an-locc-protocol). Comparing it at every knot is equivalent to comparing every sorted prefix. The raw test instead sums each qualifying probability in full.

For a feasible conversion, let $`m`$ count the input entries at least $`2^{-s}`$, so $`m\le2^s`$. Their mass cannot exceed the largest $`m`$ output entries' mass. Those output entries below $`2^{-s-h}`$ contribute at most $`2^{-h}`$. This proves the shifted test $`F_P(s)\le F_Q(s+h)+2^{-h}`$ for $`h\ge0`$.

These are finite checks. The [tail comparison](../science/construction.md#proof-of-the-uniform-quantile-estimate) and [arbitrary-protocol lower bound](../science/converse.md) depend on the analytical arguments.
