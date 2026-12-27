# From a single conversion to a protected batch

[Milestones](MILESTONES.md) · [Overview](../README.md) · [Scientific results](../science/README.md)

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018), in the author's standard-layout manuscript. It develops the operational meaning of trace distance and the direction of pure-state majorization in one notation. Both matter when a source can remember a label.

## Start with one pair

In [Section 3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), view trace distance through a binary decision. Here a measurement first reads the labels and then asks whether the conditional payload passes its target projector. An ideal delivery always passes. A rejection probability lower-bounds the distance from it. The [model](../science/model.md) uses half the trace norm, so there is no extra factor of two in that probability bound.

In [Section 4.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) sum the largest coordinates of a real vector. Apply this to the eigenvalues of a reduced pure state. If the Schmidt coefficients are square roots of probabilities, the probabilities belong in these sums. Write them in decreasing order and pad the shorter list with zeros.

In [Section 6.2, Theorem 6.33](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf), translate the reduced density operators of the input and output to those lists. For conversion to be possible the input list must be majorized by the desired output list. Check the direction with a Bell pair and a product state. The largest input probability is one half and the largest target probability is one. In the reverse direction the first inequality already fails.

## Add a record and a budget

The [qutrit example](../science/example.md) has a classical label next to each pure payload. A measurement of this label gives a pure conditional laboratory state even if the source initially held a purification. The source may still know the measurement result. Reusing the result as the new label would preserve the laboratory distribution and leave a correlation.

A Bell pair halves every Schmidt probability and repeats it twice. It therefore adds one bit to every value of the sampled self-information. That makes a horizontal shift in its distribution function a resource the laboratories can purchase. The [prefix argument](../science/construction.md#from-information-tails-to-an-locc-protocol) turns a sufficient shift into a physical transformation. A coupled draw of two information values is used only in the proof.

## Beyond the textbook

For M01–M12 connect the one-pair facts to independent sums and conditional records. For M13–M30 follow two directions through the argument.

- **Construct a protocol.** Compare two typical words using the same normal quantile. Tilting makes the rare event central under a different probability law. The error of a normal approximation under that law becomes useful even for tiny probabilities under the original one.
- **Bound every protocol.** Measure only the final flags and test how much Schmidt power can appear on average. The [converse](../science/converse.md) chooses the power close to one, so that the first distinction between equal-entropy letters is their variance.

The [probability references](../references/RELATED_WORK.md#probability-estimates) supply the independent-sum bounds. The uniform comparison between neighboring word types and the separation of the two accuracy requirements are developed in the research pages.
