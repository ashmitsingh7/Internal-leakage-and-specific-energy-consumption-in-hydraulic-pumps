# Cross-Configuration Repeatability Comparison

Both configurations satisfy the within-run strict and provisional window criteria in all six required metrics. Independent-run repeatability is exact: each run in a configuration produces the same three qualifying window means.

| Configuration | Within-run 0.5% | Within-run 2.0% | Independent-run CV | Maximum pairwise difference | Repeatability |
|---|---|---|---|---|---|
| A | Passed | Passed | 0.0% | 0.0% | Established |
| B | Passed | Passed | 0.0% | 0.0% | Established |

Configuration A late windows are approximately 938.204, 939.310, and 940.322 crank rpm. Configuration B late windows are approximately 1008.472, 1009.497, and 1010.470 crank rpm. The 72.266 rpm mean crank-speed separation reflects the separated reference implementations and is not a repeatability uncertainty.

No within-configuration disagreement required source investigation because all preserved window metrics and run outputs agree exactly at reported precision. The exact MAT files have different hashes, as normal metadata or archive timestamps differ, but the extracted metric data are identical. Numerical repeatability is established for the model run set; physical accuracy remains unresolved.
