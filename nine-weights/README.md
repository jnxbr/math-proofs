Nine weights: minimum 161 g and a unique optimum
================================================

Read [the short proof](Proof.md) for the mathematical argument. The computer-assisted
classification rules out every middle order but one at 161 g. Exact algebra
pins down the nine weights in that order. A lighter solution would scale up
with all gaps strictly greater than 1 g, so it cannot exist.

The astra/ directory contains the original Astra 6.3 proof, Windows/C# replay,
and exact receipt. The additional C++17 checker independently reproduced
the classification on Linux: 16,828,561 nodes, 72,964,648 checked integer
contradictions, one surviving order. See replay-independent.log for the
per-profile record.

From the extracted directory, check the hashes and regenerate the profile
list, witness sums and nine-row identity, then rerun the C++ checker:

```sh
sha256sum -c SHA256SUMS
(cd astra && sha256sum -c SHA256SUMS && python3 -B rigidity.py)
g++ -O3 -ftrapv -std=c++17 equality-independent.cpp -o check-equality
python3 -B replay.py
```

The replay prints one line per profile and a final PASS. No network access or
Python packages are required. The Windows replay is documented in astra/README.md.

## Earlier work and attribution

- [Esther Notik, §7](https://arxiv.org/abs/2611.17360) treats real weights through eight and asks about nine.
- Earlier lower bounds: [Aafi Khan Malek](https://hexagonmath.org/2612.00485v1) and [Scott Schubr](https://doi.org/10.5281/zenodo.24803361).
- [Peter Borwein and Michael Mossinghoff, Table 5](https://www.cecm.sfu.ca/~pborwein/PAPERS/P170.pdf#page=14) record the previously known set attaining 161.
- Astra 6.3 found the computer-assisted classification. The second checker independently reproduced it. This is not a Lean formalization.
