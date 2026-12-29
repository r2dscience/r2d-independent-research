# Evaluation 005 · Sources and reproducible checks

[Read the evaluation](../evaluations/005-mcculloch.md) · [Print edition](../print/R2D-Evaluation-005-McCulloch.pdf) · [Python checks](check_005.py) · [Recorded output](005-results.txt)

From the repository root run the following command with Python 3.9 or later and assertions enabled. Only the standard library is required.

~~~sh
python3 checks/check_005.py
~~~

The two figures are included. To regenerate them, [the optional plotting script](figures_005.py) uses NumPy and Matplotlib 3.5 or later. It uses IBM Plex Sans when installed.

## What is being compared

The article uses the galaxy prescription stated in 2017 and invoked again in the October 2026 blog. The 2020 horizon-width account and the corrected 2023 information manuscript give distinct routes to the same normalized fraction. All propositions numbered 005, the binary and orbit examples, and both averaging rules are the evaluator’s constructions.

| Source | Exact use |
|---|---|
| M. E. McCulloch, [*Galaxy rotations from quantised inertia and visible matter only*](https://doi.org/10.1007/s10509-017-3128-6), *Astrophysics and Space Science* 362, 149 (2017). [Open manuscript](https://arxiv.org/pdf/1709.04918#page=3). | Equations 1 and 3–8. Section 2 explicitly replaces the right-hand acceleration by the baryonic value after equation 6. Section 3 gives the adopted present diameter. The two curves here retain or change that substitution. Equation 9 and the redshift model are outside the comparison. |
| M. E. McCulloch and J. Giné, [*Deriving Quantised Inertia Using Horizon-Widths in the Uncertainty Principle*](https://www.m-hikari.com/astp/astp2020/astp1-4-2020/p/gineASTP1-4-2020.pdf), *Advanced Studies in Theoretical Physics* 14, 1–8 (2020 volume). | Equations 5–12. The comparison uses the explicit reciprocal widths in equations 6–8. It does not require naming the widths by the changing subscripts in the surrounding prose. |
| M. E. McCulloch, [*Quantised Inertia from Information Theory (Corrected)*](https://www.researchgate.net/publication/345459726_Quantised_Inertia_and_Galaxy_Rotation_from_Information_Theory), dated July 5, 2023. | Use the July 2023 full text under the 2020 publication record. Equations 2–9 fix the logarithm, length count and normalization. Section 3 discusses recovery on deceleration. |
| Mike McCulloch, [*Responding to Criticisms*](https://physicsfromtheedge.blogspot.com/2026/), August 30, 2026, and [*Quantised Inertia & Galactic Lensing*](https://physicsfromtheedge.blogspot.com/2026/10/quantised-inertia-galactic-lensing.html), October 6, 2026. | The first identifies the two later arguments. The second explicitly uses the 2017 equation 7 and characterizes the lensing comparison as qualitative. The orbital test supplies no light propagation law. |
| A. Bérut et al., [*Experimental verification of Landauer’s principle linking information and thermodynamics*](https://doi.org/10.1038/nature10872), *Nature* 483, 187–189 (2012). | The symmetric memory example. A change of readable domain alone specifies no physical memory operation. |
| S. S. McGaugh, F. Lelli and J. M. Schombert, [*The Radial Acceleration Relation in Rotationally Supported Galaxies*](https://arxiv.org/abs/1609.05917) (2016). P. Li et al., [*Fitting the radial acceleration relation to individual SPARC galaxies*](https://arxiv.org/abs/1803.00022) (2018). | The relationship between baryonic and orbital accelerations and the handling of common parameters in individual galaxies. The evaluation proposes a test. No galaxy data were fitted. |

## Where the R²D premises enter

- [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), §§3.1–3.8. The enclosing relation specifies the domain and classification. A multiplicity counts the realizations in one class. Giving complete records equal weight and choosing a specific measurement are explicit conditions here.
- [Addendum 170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), §§1–3, and [Addendum 178](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-178-information-and-recursive-replacement.md), §§2–4. An inaccessible place can remain determined by the enclosing rule. Information measures a specified replacement. The ordered places in §2 and the binary records in §3 have different underlying multiplicities.
- [Addendum 186](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md), §§2–4, and [Addendum 217](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-217-what-must-different-intelligences-agree-upon.md), §§11–13. The substitution test in §6 first preserves a mean, then asks whether it preserves the mean after additional compatible records are admitted.
- [Part IV](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iv.md), §§3.22–23, 10.34–36 and 10.75, and [Addendum 110](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-110-the-inferred-gravitational-source-is-not-an-occupied-object.md), §§2 and 6–7. The gravitational frequency comparison assumes matched backgrounds and invariant dimensionless calibration. The two-ring obstruction concerns a common fixed calibration used as the sole explanation in the stipulated scalar model.

## What the tests establish

1. Enumerate every positive multiplicity list of length one through six with entries one through four. Verify the finite difference identity at every cut and count the losses in the two four-by-four examples.
2. Enumerate every nonempty binary catalog through length three, and every prefix. Count all completions and compare with full admission of the hidden suffixes. Check the switch and reset examples at three and eight places.
3. Work in exact fractions for the 9, 40 example, including the weighted extension. Test 1,024 positive pairs $(b,g-b)$, inferring the two required values of $q$. Check the constant and variable residual constructions, the sharp and strict fluctuation examples, and source, inertia and area ratios.
4. Test the speed extremum identity at 2,519 rational values of $g_1/b$. Verify the rounding of the peak using fourth powers and $`c=299\,792\,458\ \mathrm{m\,s^{-1}}`$. Check the calibration sequence for 32 radii.

The integer and rational examples check the formulas independently of the general proofs. They do not identify a physical register at a horizon or establish the motion of a star.

## Using the proposed observational comparison

Fix the domain, mass model, epoch and criterion for using the edge approximation before inspecting the residuals. At each radius use $g=v_{\rm circ}^2/r$ and the modeled radial baryonic field $b>0$. In a disk, use the field of the extended baryonic distribution. The substitution $G_0M_b/r^2$ would impose spherical symmetry.

For $q=2c^2/\Theta$, predict $v_1=\sqrt{r(b+\sqrt{b^2+4bq})/2}$ and $v_2=\sqrt{r\sqrt{b(b+q)}}$. Compare the predictions to the same measured speeds with the same galaxy-level uncertainties. The derived quantities $q_1$ and $q_2$ are useful diagnostics but share measurements and have correlated errors. In a statistical test, fit in the space of measured speeds with a common error model. A radial interval where the two predictions coincide within uncertainty gives no discrimination. A successful curve test would still leave the microscopic mechanism open.
