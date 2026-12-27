# Two kicks and the orientation ceiling

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) — equal proposers (50% each including equal supervision and computing resources).

[22-page proof](proof.pdf) · [Text](proof.md) · [Audit](log.md) · [Selected development records](development.jsonl)

We ask whether quantum evolution can strictly beat the classical supremum of the absolute mean direction cosine with two ideal dipole kicks. We provide a computer-assisted classical enclosure, a proof that Q is at least C, and quantum witnesses. The reverse inequality is open in this submission.

## Run the certificates

Tested with Python 3.12.3, python-flint 0.9.0 and GNU C++17. Use assertions and integer overflow checks. From this directory:

```sh
python -m pip install python-flint==0.9.0
python -B compact.py
g++ -O3 -std=c++17 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all cover.cpp -o cover
./cover
python -B peak.py
python -B quantum.py
```

- [Variation bounds](compact.py): 512 tests and a failed small-cutoff control.
- [Integer subdivision](cover.cpp): 32,439 boxes, 73,593,075 sample cells, with two near-peak controls that must survive the pruning tests. See Sections 12–15 for the ranges and integer error analysis.
- [Final quadrature](peak.py): 46,481 box visits including the local test. All three classical programs plus the analytic inequalities are needed.
- [Quantum witnesses](quantum.py): ball arithmetic on Legendre polynomials with an explicit operator remainder. The last witness exceeds 0.97036.

Optional: [classical search](classical.py) and [finite quantum search](search.py) use NumPy 2.5.5 and SciPy 1.18.1. These are exploratory only. Do not use finite-basis optimization to certify a counterexample.

PDF build: Pandoc with pdflatex, [layout.tex](layout.tex), 12 pt newtxtext, A4 and 1.15 inch margins.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
