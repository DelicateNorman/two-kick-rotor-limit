# Audit — 27 December 2026

## Prior work

Checked the kick and free operators, initial state, timing and target distinction in Dion, Keller and Atabek. Checked Ortigoso on the physical qualification about propagating pulses, and related work on longer trains, anti-alignment and echoes. Searched arXiv, Crossref, OpenAlex (including citing papers) and DataCite. Checked the Commons catalog and GitHub issues. We found no answer to this exact two-kick supremum comparison. We concern ourselves with the ideal model only.

## Cross-checks

1. The rotor time variable equals 2 pi times the fractional revival time. Using the earlier paper's two strengths and the interval from its second kick to its reported observation gives 0.9077625330974, as opposed to its target projection 0.9886.
2. Differentiating angular momentum and position in Heisenberg coordinates yields a skew generator on three-component columns. The classical meridian map agrees with the two successive leading rotations. Reversing h conjugates the complete quantum sequence, excluding a real first-order term.
3. The paired and direct integrals at the decimal witness agree in 60-digit mpmath evaluation. Initial double-precision digits were inadequate and a too-low endpoint was rejected. Analytic bounds handle both unbounded parameters, including the rescaled control ac near zero. The interval tests in the finite part include both signs and incomplete boxes cause failure. Runtime checks for integer overflow and two near-witness non-rejection tests passed.
4. The last quadrature uses an explicit error estimate on function values. The Hessian test concerns the quadrature, not the exact integral. Exclusion outside the small neighborhood uses the lower benchmark. The two signs of orientation were checked by the absolute-value upper bound.
5. Legendre Taylor enclosures in the full space and independent tridiagonal diagonalizations agree. For A=25, B=249, s=.1074, t=.0056, the two floating results were 0.9703662690612966 and 0.9703662690612946. The infinite-dimensional result exceeds 0.97036, well short of showing an advantage.

OpenAI Codex (gpt-6.3-astra xhigh) assisted with searches, proofs, code, tests and writing. Tools included Python, python-flint (Arb), NumPy, SciPy, mpmath, GNU C++, Ruff, Pandoc, TeX Live, Poppler, curl, Git and GitHub CLI. The trajectory selects development excerpts including exploratory tests and subsequent refinements; it is not a full transcript. See the guide for credits and licensing.
