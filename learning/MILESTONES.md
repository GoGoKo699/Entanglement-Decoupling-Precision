# Milestones for decoupling a flagged source

[Bridge to Watrous, *The Theory of Quantum Information* (2018)](BRIDGE.md) · [Results](../science/README.md) · [Model](../science/model.md) · [Qutrit example](../science/example.md)

Each question asks for a specific step in the argument. The prerequisite IDs identify earlier steps used directly. The first twelve cover background. The remaining eighteen build and compare the protocols and their limits.

## Background

### M01 · Local access to the labels

No prerequisites · [Source model](../science/model.md#a-readable-label-and-a-pure-payload)

Which part of a letter can Alice read without measuring the entangled payload? Separate the two matching orthogonal flags from the conditional pure state. This identifies the measurement whose effect on a reference needs checking.

### M02 · A pure conditional marginal

Requires M01 · [Removing a quantum record](../science/construction.md#removing-a-quantum-record)

Could a reference remain entangled with the payload once a word is known? Use the one-dimensional support of the conditional marginal to factor the joint state. The reference can still remember which word was observed.

### M03 · Two trace distances

Requires M02 · [Error criteria](../science/model.md#two-error-requirements)

Why can returning the input unchanged fail the task? Compare the returned marginal with the joint state when a reference stores a perfectly readable flag. Recover total variation from half the trace norm on classical registers. This gives a test for any proposed redraw.

### M04 · Squared Schmidt coefficients

Requires M01 · [Conditional states](../science/model.md#a-readable-label-and-a-pure-payload)

What remains invariant under separate basis changes? Recover the sorted probabilities from a partial trace and identify their positive support. Equal lists allow local alignment, while unequal lists raise a conversion problem.

### M05 · Spending a Bell pair

Requires M04 · [Exact replacements](../science/construction.md#exact-marginal-for-any-finite-ensemble)

How does a shared Bell pair change the input list? Split each weight into two equal parts. Contrast this with teleporting one qubit of a locally prepared state. Both uses must fit the budget on every branch of a protocol using local operations and classical communication (LOCC).

### M06 · The orientation of majorization

Requires M04, M05 · [Ordered prefixes](../science/model.md#conversion-convention)

Which list should have larger leading sums? Pad with zeros and apply Nielsen’s criterion to conversion from a Bell pair to a product state and back. The allowed direction fixes the sign of the distribution inequalities used later.

### M07 · Resolving a local operation

Requires M04, M05 · [Pure branches](../science/converse.md#a-test-that-applies-to-every-protocol)

Why can a converse reason about pure branches even if the protocol discards systems? Resolve each discard in a basis. Use the unchanged average state of the other party and concavity to bound the average entropy and the average power sum of order between zero and one. These bounds constrain random outputs.

### M08 · Information in a sampled coefficient

Requires M04, M05 · [Information variables](../science/construction.md#no-bell-pairs-when-the-marginal-error-may-vanish-freely)

How should an index be sampled to obtain entropy as mean self-information? Weight it by its Schmidt probability. Show that products add independent information variables and a Bell pair adds exactly one bit. The variance records fluctuations around that shift.

### M09 · Two qutrit spectra

Requires M06, M08 · [Worked spectra](../science/example.md#two-qutrit-pairs-with-one-entropy)

Can equal entropies coexist with incomparable lists? Compare the first two prefix sums for each qutrit letter. Calculate the common mean and unequal variances from the weighted information values. Use a local flag projection to exclude product vectors from the flagged support. A word’s letter counts now determine the size of its fluctuations.

### M10 · Random words and fixed types

Requires M08, M09 · [Word counts](../science/construction.md#exact-marginal-for-any-finite-ensemble)

Which randomness remains when the letter counts are fixed? Separate the multinomial variation of the counts from the conditional information sum. Bound the expected deviation of each empirical frequency from its mean by a constant times 1/√n. This makes a common neighborhood useful for many words.

### M11 · A normal approximation and its limits

Requires M10 · [Central approximation](../science/construction.md#no-bell-pairs-when-the-marginal-error-may-vanish-freely)

Why can Berry–Esseen apply to nonidentical letters? Check bounded third moments and a total variance bounded below by a positive multiple of n. Compare the resulting absolute error with a tail of size exp(−t). Very small tails need a relative estimate.

### M12 · Changing the sampling law

Requires M08, M11 · [Exponential tilting](../science/construction.md#proof-of-the-uniform-quantile-estimate)

How can a rare threshold become the mean of a new distribution? Reweight a finite product by an exponential of its sum. Differentiate the log normalizer to recover the tilted mean and variance. The same device will control both quantiles and the mass retained in the converse.

## The argument

### M13 · Rigidity without Bell pairs

Requires M02, M07, M09 · [Exact qutrit return](../science/example.md#optimal-error-at-zero-budget)

Why does exact marginal return force the input and output counts of the first qutrit letter to agree? Apply the conditional square-root sum bound to the pure output blocks. Equal input and output laws force equality in that bound. Use second moments to show that the sum itself is preserved, then recover the count by multiplicativity. The count survives even if the positions change.

### M14 · The surviving record

Requires M03, M10, M13 · [Zero-budget error](../science/example.md#optimal-error-at-zero-budget)

How much correlation is unavoidable for fair labels? Compare a copied count with two independent binomial counts. Sum their collision probability to obtain optimal distance 1 − binom(2n, n)/4ⁿ. Verify that uniformly permuting within a type attains it for arbitrary references. Reducing this error requires exchanges between types.

### M15 · A redraw that preserves the label law

Requires M02, M03, M14 · [Conditional redraw](../science/construction.md#removing-a-quantum-record)

Why leave exceptional inputs untouched? Replace a good word by an independent draw conditioned on the good set. Account for both parts of the output law. If the bad probability is β and each good conversion costs at most ε in distance, derive marginal error at most ε and joint error at most ε + 2β.

### M16 · An exact marginal by matching letters

Requires M05, M10, M15 · [Matching and teleportation](../science/construction.md#exact-marginal-for-any-finite-ensemble)

How many letters must be replaced between two typical words? Match the common multiset and charge teleportation for half the sum of absolute count differences. Explain why a budget growing faster than √n suffices, and why coincident spectra remove this cost. A converse must distinguish every unequal pair of spectra.

### M17 · A fixed order detects unequal lists

Requires M03, M07, M16 · [Exact converse](../science/converse.md#exact-preservation-detects-every-spectral-difference)

Why does some Rényi order between zero and one separate two different lists? Recover the largest weight and its multiplicity from the analytic power sums, then iterate. Compare the resulting Markov bound with the normal fluctuations of two independent words. This rules out every bounded multiple of √n under exact return.

### M18 · Converting a distribution bound into a state

Requires M06, M08 · [Prefix repair](../science/construction.md#from-information-tails-to-an-locc-protocol)

How does a one-sided information distribution error δ translate into trace distance? Integrate the excess above each probability threshold, minimize to obtain prefix sums, then move at most δ target mass to the first entry. Check that Nielsen’s criterion applies and the pure-state distance is at most √(2δ). Use the [one-letter test](../science/example.md#why-a-single-threshold-can-mislead) to see why the distribution bound is only sufficient.

### M19 · Free choice of vanishing marginal error

Requires M10, M11, M15, M18 · [Zero-pair approximation](../science/construction.md#no-bell-pairs-when-the-marginal-error-may-vanish-freely)

What changes when all letters have equal entropy? Compare normals with a common mean and nearby variances, then average the square-root conversion bound. Obtain an upper bound proportional to the inverse fourth root of n without Bell pairs. Handle zero variance separately. This estimate leaves faster prescribed decay unsettled.

### M20 · A common quantile for both words

Requires M18, M19 · [Required quantile comparison](../science/construction.md#exponentially-small-marginal-error)

Why compare both words at the same tail probability? Put t = nᵃ for fixed a between zero and one. Relate the required distribution error to the square of exp(−t). Identify why separate leading Gaussian estimates can lose the small difference in information that the Bell budget must cover.

### M21 · A smooth inverse rate function

Requires M12, M20 · [Rate coordinates](../science/construction.md#proof-of-the-uniform-quantile-estimate)

What prevents a singular inverse at the mean? Divide twice the rate function by squared displacement before taking the square root. Show that the inverse displacement vanishes at zero for every type, so its derivative in the type is bounded by a constant times the argument. This makes nearby types comparable throughout the tail.

### M22 · Relative control under the tilt

Requires M11, M12, M21 · [Relative tail estimate](../science/construction.md#a-relative-tail-estimate)

Where does the small tail probability enter the error bound? Undo the tilt and separate the exponential factor from the remaining normal integral. Bound that integral above and below on the scale 1/(1 + v). Check the bounded variation estimate for both strict and weak tests so that atoms at a threshold are included correctly.

### M23 · Inverting through ties

Requires M21, M22 · [Quantile inversion](../science/construction.md#inversion-including-ties)

How accurately can a discrete quantile be located? Bracket it with strict and weak tails at normal coordinates separated by order 1/√n. Convert that interval into a bounded number of bits, treat the center separately, and subtract the two inverse displacements. The resulting estimate is uniform over the chosen neighborhood.

### M24 · Paying for the common shift

Requires M15, M18, M23 · [Bell budget](../science/construction.md#exponentially-small-marginal-error)

How can a comparison of random quantiles give a deterministic protocol? Couple both words by a single normal draw out to three times √t. Choose the typical count width slowly enough to fit a budget growing faster than √t. Bound the discarded tails before taking the square root. The coupling proves feasibility without measuring a Schmidt index.

### M25 · A test of the returned payload

Requires M03, M07, M17 · [Marginal projector test](../science/converse.md#a-test-that-applies-to-every-protocol)

How can small marginal error constrain hidden branches? Repair invalid flag pairs locally and test the desired pure projector within each block. Convert average failure at most ε to mean list distance at most 2√ε by partial trace and the eigenvalue bound. The remaining challenge is the exponential size of the lists.

### M26 · Keeping the significant part of a power sum

Requires M12, M25 · [Truncated power sums](../science/converse.md#a-stable-test-when-the-marginal-can-change)

Why choose the order 1 − u with u = c√(t/n)? Under the corresponding tilted law, bound the probability of exceeding nH + √(nt) bits. Count the retained indices and use Hölder’s inequality on them. This gives a continuity bound whose size can be compared with the available marginal precision.

### M27 · Resolving a small exponent

Requires M07, M26 · [Centered inequality](../science/converse.md#a-stable-test-when-the-marginal-can-change)

Why is a constant-factor estimate too weak when a is below one half? Normalize by the input power sum and Bell factor, restrict to an input event, and cancel the constant term using the tangent bound for the exponential. Show that the remaining error decays exponentially in t even when the signal t/√n tends to zero.

### M28 · What joint convergence controls

Requires M03, M10, M25 · [Truncating count fluctuations](../science/converse.md#a-low-variance-input-event)

Can vanishing total variation alone control an unbounded normalized count? First bound the output second moment using the sharper marginal error. Truncate the variance-weighted count, apply joint convergence at a fixed cutoff, then remove the cutoff. This recovers its vanishing correlation with any input event without specifying a joint convergence rate.

### M29 · A low-variance input event

Requires M09, M27, M28 · [Variance witness](../science/converse.md#a-low-variance-input-event)

Which event rules out an arbitrarily large fixed multiple of √t? Expand the Rényi entropy near one and cancel the common mean. Bound the remainder with count fluctuations. Select a sufficiently low input variance fluctuation of positive limiting probability and show that its contribution contradicts the centered inequality.

### M30 · Three accuracy requirements

Requires M14, M16, M17, M19, M24, M29 · [Results](../science/README.md) · [Qutrit example](../science/example.md)

How does the same fair qutrit source exhibit three different costs? Reconcile the finite zero-pair error under exact return, the need to outgrow √n for exact return with decoupling, the need to outgrow √t for marginal error at most exp(−t), and the zero-pair protocol for freely vanishing error. Identify which conclusions survive if the two variances coincide.
