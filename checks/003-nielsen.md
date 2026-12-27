# Reproducing Evaluation 003

**Which phase does a detector lose?**  
Josh E. Baker · December 27, 2026

[Evaluation in Markdown](../evaluations/003-nielsen.md) · [Illustrated PDF](../print/R2D-Evaluation-003-Nielsen.pdf) · [Python checks](check_003.py) · [Expected output](003-results.txt)

## Run the checks

From the repository root, run

```sh
python3 checks/check_003.py
```

Python 3.9 or later with the standard library suffices. Keep assertions enabled. A failed assertion stops the program. Success prints “All finite checks passed.” The results in [003-results.txt](003-results.txt) came from this script.

## What is being counted?

The three labels 0, 1 and 2 give nine ordered states of a pair of labelled systems. With one angle shared by both systems, rule W groups these states by the sum of their labels. Under D the two systems also share the same draw, but each label receives its own independent phase. This preserves relationships only inside classes with the same number of each label. Each class of size $s$ allows $s^2$ ordered matrix entries, including its diagonal.

| Total winding | W class | D classes inside it | W entries | D entries |
|---|---|---|---:|---:|
| 0 | 00 | 00 | 1 | 1 |
| 1 | 01, 10 | 01, 10 | 4 | 4 |
| 2 | 02, 11, 20 | {02, 20} and {11} | 9 | 5 |
| 3 | 12, 21 | 12, 21 | 4 | 4 |
| 4 | 22 | 22 | 1 | 1 |
| **Total** | | | **19** | **15** |

The script performs two independent calculations. It enumerates the permitted entries by their labels, then averages phase factors over a five-position clock. This finite average is exact here. For W the largest absolute difference of two sums is four. For D any one channel count changes by at most two. No nonzero difference is divisible by five. Every such linear phase therefore visits all five roots of unity equally often, giving zero. Counting residues avoids floating-point errors. These bounds apply to the one- and two-system examples with labels 0, 1 and 2.

For the threshold theorem the script enumerates label counts at successive lengths. A W total that occurs twice for distinct count lists is the first place W and D disagree. The program locates the first such length before comparing it with the formula for all 120 triples drawn from the integers −3 through 6.

## Scope and limits

| Evaluation sections | Independent checks in the program |
|---|---|
| 2 and 6 | Clocks of 2 to 8 positions and 1 to 4 occupied marks. The two versions of the Hopf map are compared on 624 nonzero Gaussian integer pairs, including the poles. The unnormalized map retains total count. |
| 4 and 5 | Integer turns from −10 to 10, clock sizes 2 to 32, three sample sets for the cap polynomial and exact phase unwrapping for the equator family without noise. |
| 7 | Exact six-count comparisons using the two preparations of Addendum 204. |
| 8 to 10 and 12 | Matrix entry counts for 1 to 8 consecutive modes, exact three-mode averages, joint test probabilities, balanced input and independent-draw control. The three-label threshold is checked separately. |
| 11 | One rational tilt in each of four open intervals, the three ties and the two squared clock factors. |

The continuous arguments appear in the evaluation. The script checks finite examples. It does not establish a detector coupling, select a physical winding, verify the other claims of a unified field theory or report experimental data. The candidate averaging rules and joint test are proposals in this evaluation. The source versions under review are recorded in §12.
