# Test Instructions

Run focused Python tests from the project root:

```bash
PYTHONPATH=02_Experimental_Study python3 -m pytest 02_Experimental_Study/tests -q
```

For a smoke reproduction, run the experimental command in `experimental_reproduction.md` into a new output directory and compare the manifest, counts, effect sizes and hashes. MATLAB model loading is a separate check and requires a compatible MATLAB/Simscape installation.
