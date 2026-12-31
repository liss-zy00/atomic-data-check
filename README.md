# Atomic data check

**In the NIST Atomic Spectra Database, neutral sulfur (S I) has the wrong statistical weights: the partition function comes out 22 % too low.**

The NIST ASD is the reference for the energy levels and spectral lines of atoms, used in astronomy, plasma physics and
chemistry. This project checks 203 000 of its lines, for 250 atoms and ions, against rules of quantum mechanics that
must always hold.

## Findings

**1. Sulfur (S I): g is listed as 2J, not 2J + 1.** Seen on 30 December 2026 in ASD version 5.12.

| | NIST ASD 5.12 | Correct |
|---|---|---|
| Ground level ³P₂ | g = 4 | **g = 5** |
| Levels affected | 158 of 179 below the first limit (all with J > 0) | |
| Partition function at 0.5 eV (5 802 K), shown by the site | 7.09 | **9.10** |
| Same test for oxygen (O I) | 8.93 | 8.93 |

- **When it started:** the [ExoAtom](https://exomol.com/exoatom/?qf=S) copy of the NIST levels, dated 1 September 2024, has the right
  weights and Z(5000 K) = 8.877, the same as our corrected value. ASD 5.12 updated S I on 7 November 2024.
- **What is still right:** the f and log(gf) values follow 2J + 1 in the 159 lines tested (700–1100 nm).
- **Who should check:** anyone who took g or the partition function of S I from ASD 5.12, for example for Boltzmann or Saha
  calculations. The abundance or density error can reach ~20 %, depending on how g enters.
- **Where it has spread:** one public dataset stored the wrong weights, and at least two programs download them on demand:
  [`results/who_is_affected.md`](results/who_is_affected.md).

**2. Neodymium (Nd I) 468.345 nm is probably assigned to the wrong level.** ASD links J = 4 to J = 6 with A = 5.2 × 10⁷ s⁻¹, as an
ordinary allowed line. An electric dipole cannot change J by 2. A neighbouring level fits better:

| Upper level (cm⁻¹) | J | Predicted wavelength in air |
|---|---|---|
| 21345.572 (listed) | 6 | 468.3501 nm |
| 21345.837 | 4 | **468.3443 nm** |
| Observed | | 468.345 nm |

**3. Smaller flags.** 21 more lines change J in a forbidden way without a label, and 3 lines (I II, Pb II) have a weight that does not match J.
Some may be real lines enabled by external fields, so they are listed as questions, not errors:
[`results/flagged_lines.csv`](results/flagged_lines.csv).

**The rest is in good shape.** Where both terms are given, no line listed as allowed joins two levels of the same parity.

## Find what you need

| You want | Go to |
|---|---|
| Correct weights for sulfur | [`results/sulfur_levels.csv`](results/sulfur_levels.csv) |
| Software and data that use these weights | [`results/who_is_affected.md`](results/who_is_affected.md) |
| Other lines worth a look | [`results/flagged_lines.csv`](results/flagged_lines.csv) |
| The message to NIST | [`notice_to_nist.md`](notice_to_nist.md) |

## Reproduce

```bash
bash code/download.sh                          # neutral to doubly ionised atoms, one request every 1.5 s, into dados/
python code/check_all.py                       # parity, J, g, wavelength against energies
python code/sulfur_partition_function.py       # needs the ASD level tables of S I and O I at Te = 0.5 eV in fontes/
```

Python 3, numpy, pandas. Code comments are in Portuguese.

## Limits

- Independent work, not peer reviewed. Reported to NIST; not yet confirmed.
- Only the first three stages of each element (I, II, III) were checked, and only lines that list J, g or parity.
- A second test (`code/rydberg_series.py`) fits 505 series of energy levels in 65 species and looks for levels out of line. It flags 22. The ones we checked have a known cause, a nearby level of another series that pushes them, so none is reported as an error.
- The 28 "E2" lines of In II between levels of opposite parity are **not** errors: they are enabled by an electric field
  ([Kramida 2013](https://doi.org/10.6028/jres.118.004), Sec. 2.3).

## Cite and reuse

See [CITATION.cff](CITATION.cff). Code under the [MIT licence](LICENSE). Please also cite
[NIST ASD](https://doi.org/10.18434/T4W30F).
