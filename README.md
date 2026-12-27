# R²D Evaluations of Independent Research

*One bit of what?*

**Josh E. Baker** · Series introduction · Revised December 27, 2026

[Read the evaluations](#evaluations) · [Introduction in PDF](print/R2D-Independent-Research.pdf) · [R²D canon](https://r2dscience.github.io/r2d-canon-publication/)

A repair crew gets a call. One of four valves needs attention. Two are on the east water line and two are on the west. The crew has room for one tool kit. The east kit fits both east valves. The west kit fits both west valves.

I can send the crew one bit before they leave. **Which bit should I send?**

I could tell them “east” or “west.” I could just as easily tell them “valve 1” or “valve 2.” Suppose each valve is equally likely to need repair. Either message cuts four possibilities down to two. Each gives the crew exactly one bit about the request.

Only the first tells them which kit to take.

![One repair can be on the east or west line. Each line has its own valve 1 and valve 2. One bit identifies the line. A second bit identifies the valve on that line.](assets/one-repair.png)

**Information theory measures how much the message narrows the count of possibilities. R²D describes what that count means.**

Recursively Realized Distinguishability (R²D) is a **unitless, dimensionless framework for recursive counting**. It is both **geometry-agnostic and information-agnostic**. We can count the ways to do this job before we draw a map, measure a length or decide how to encode a message. The same count works for a different layout, a different alphabet or a different physical scale.

That is why I use R²D to evaluate independent research. Two investigators can draw very different pictures of nature, or describe it in different symbols, and both recover the same result. I want to know what each has preserved, what each makes visible and where their answers first differ.

<!-- page -->

## How two ones count as One

Suppose the crew hears “east.” At the scale of choosing a kit, East 1 and East 2 count as the same job. Either valve can replace the other in the request without changing the preparation. At the scale of doing the repair, the distinction matters again.

I use **One** for the multiplicity of compatible ways to realize a common identity. I call the alternatives beneath it the **ones**. The requirement that makes them count together is the *enclosing relation*. Here the fit of the tools to the valves determines which repairs belong together.

At the scale of the whole request there are two possible lines. East is one of those two. Look within East and it is itself a One with two subordinate possibilities. The same is true of West. **What counts as One at one scale counts as one at the next.** This is recursive replacement.

### How much is one bit?

A doubling of the count has the same logarithmic size at either scale. In [Shannon’s terminology](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), the choice of logarithm sets the unit.

$$
\log_2 2=1,\qquad 1\ \text{bit}=(\ln 2)\ \text{nats}.
$$

One bit distinguishes the two lines. Within either line, one more bit distinguishes its two valves. We follow one branch, so the complete request takes two bits.

Look at East from both scales. **East counts once in the choice of a line. Within East there is a whole bit of choice.** West has the same structure. The number “one bit” tells us how much choice there is. It leaves open what we are choosing between and why the two possibilities count together.

### What does information describe?

I can replace “East 1” and “East 2” with a single mark, E. Information is the metaphor we use to account for what such replacement preserves or loses. The mark counts as one answer. The line tells us one bit about which kit to take. The valve number tells us zero. The fit of the tools gives those answers their meaning.

Give the crew a universal kit. The same message still gives one bit about the request. The crew now needs **zero bits to choose a kit**. The letters and their frequencies stayed the same. The relationship changed.

[Addendum 178, §§3–4](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-178-information-and-recursive-replacement.md#information-required-for-continuation) develops the calculation. [Addendum 189, §§1–2](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-189-entropy-as-squared-length.md) follows the change in what counts as one.

<!-- page -->

## Where did the crossing go?

Take those same four valves and label them A, B, C and D. Suppose a new job requires two valves to be serviced together. Allow every pair. There are six choices. Draw a line for each pair.

![The six pairs of A, B, C and D drawn on a circle and on a tetrahedron. AC and BD cross only on the left.](assets/six-choices.png)

Place the labels around a circle. The lines $AC$ and $BD$ cross. Put the same labels at the vertices of a tetrahedron. Those two edges now pass clear of one another.

I lost the crossing. I kept every choice. I even kept the three ways of dividing the four labels into complementary pairs.

The circle makes cyclic order visible. A regular tetrahedron makes all six distances equal. If I claim that something happens at the crossing, I owe you a way to distinguish that occurrence.

### Why so many pictures of nature?

The Wolfram Physics Project describes space with an [evolving hypergraph](https://wolframphysics.org/technical-introduction/potential-relation-to-physics/basic-concepts/). Bilson-Thompson, Markopoulou and Smolin represent particle properties with [braided ribbons](https://arxiv.org/abs/hep-th/0603022). Christoph Schiller describes particles, space and black holes with [fluctuating strands](https://www.motionmountain.net/quantumgravity.html).

How can investigators recover the same law and disagree about what nature is made of? Different geometries can preserve the same relationships among possibilities. They can also introduce different features, just as the circle introduced a crossing.

**R²D gives no geometry privileged status.** I ask the same question of an unconventional geometry and a familiar one. Which of the distinctions in the drawing does nature require?

<!-- page -->

## What the mathematics counts

In the repair example, the crew can read a request as one kit choice. In the drawing, any one of six pairs satisfies the requirement to mark two places. In each case the enclosure defines which distinctions count and which can occur together.

Let $\pi_n$ assign each compatible realization at scale $n$ to the result we can read. The multiplicity of result $i$ counts how many realizations give that result.

$$
W_{n,i}=\left|\pi_n^{-1}(i)\right|.
$$

For the east kit, $W=2$. For the requirement “service any two of four valves,” $W=6$. Each whole counts as one when a larger comparison uses only its common identity.

**Geometry and information are projections of this same counting structure.** Nature occupies the possibilities. We read their occupied relationships as position, distance and direction. We read a distinction retained through replacement as one result and use information to measure how much that reading resolves.

### Where does π enter?

The subscripted $\pi_n$ above names a classification. The number $\pi$ enters through a separate counting result.

Take $2m$ places with two possible marks at each place. Of the $4^m$ assignments, $B_m=\binom{2m}{m}$ are evenly divided. Make a second comparison and admit every pairing of the two assignments. In the imbalance unit $1/\sqrt m$ on each comparison, the total count relative to the joint middle count gives

$$
U_m=\frac{16^m}{mB_m^2},
\qquad
\left(1-\frac{1}{4m}\right)U_m\leq\pi\leq U_m.
$$

At four places, $m=2$ and $B_2=6$. The bounds are $28/9$ and $32/9$. As the count grows, the bounds close on $\pi$. We have measured no circumference and assigned no physical radius.

[Addendum 206](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-206-pi-before-geometry.md) shows how reversible exchanges of the two readings select a disk. The count supplies a coefficient. The permitted changes of reference select a geometry. Repeated planetary returns make an ellipse readable. Retaining two separately replaceable recurrence marks gives a richer [Hopf representation](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-209-recursive-orbital-replacement-and-the-hopf-fibration.md).

<!-- page -->

## What an evaluation should give its author

An investigator can spend years developing a proposal, publish it and still be left wondering whether anyone has worked through the argument. This series is my way of giving that work a careful reading.

I came to this question through muscle. A biophysicist can resolve the cycle of a single molecular motor and still have to explain what sustains the force of a muscle. I want to know what an investigator has succeeded in making visible and what larger relation makes it possible.

The [R²D canon](https://r2dscience.github.io/r2d-canon-publication/) develops the counting framework and its mappings to familiar geometries. This independent series has its own numbering and editorial record. An evaluation carries no canonical authority.

### A common standard

**Reconstruct the result.** Begin with the author’s question, vocabulary and version of the work. Reproduce a specific achievement.

**Translate the description.** Specify what counts once, which changes preserve the reading and which realizations the boundary admits together. If only a coefficient agrees, say so.

**Find the first difference.** Hold the shared result fixed and change one condition. Show where the predictions separate. Apply the same test to assumptions introduced by R²D.

**Return something useful.** Offer a proof, a counterexample, a reproducible calculation or a measurement that would decide between alternatives. Name a result that would change the evaluation.

If I have missed a constraint that changes a count, I would especially value the equation, example or observation that supplies it. With your permission, a dated response can accompany the evaluation. Corrections will identify what changed and why. Silence implies no agreement.

### Evaluations

[001 · What does a strand crossing count?](evaluations/001-schiller.md) · **Christoph Schiller** · [PDF](print/R2D-Evaluation-001-Schiller.pdf)

Which distinctions survive when a strand geometry describes a physical horizon?

[002 · What must a closure carry forward?](evaluations/002-marr.md) · **R. Wade H. Marr** · [PDF](print/R2D-Evaluation-002-Marr.pdf)

When can a record carry the next operation, and how does the act of connecting two systems change what that record must retain?

[Counting foundations](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md) · [Evaluation template](TEMPLATE.md) · [Reproducible checks](checks/README.md)
