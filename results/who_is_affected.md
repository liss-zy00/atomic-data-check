# Who picks up the wrong sulfur weights

Checked on 30 December 2026 by searching public GitHub code for the S I level energies and for the ASD level query, then reading each file.
The fault is in the source table, not in these projects. GitHub search is not complete, so other users may exist.

## Stored copy with the wrong weights

| Project | File | Weights of the first levels |
|---|---|---|
| Vannadin/nearstars-db | `db/refs/atomic_lines.yaml` (June 2026), entry `S_I` | 4, 2, 1, 4, 1 (should be 5, 3, 1, 5, 1) |

This also shows that the error was already on the site in June 2026.

## Programs that download the weights from ASD when used

They get the wrong S I weights if the download happens while the error is live. Copies downloaded earlier may be right.

| Project | How we know |
|---|---|
| radis/radis (`NISTPFManager`) | ran the same query: g = 4, 2, 1, 4, 1 |
| nombac/optab (`get_nist.py`) | ran the same query: g = 4, 2, 1, 4, 1 |
| exoclime/HELIOS-K, JaXRTS/jaxrts, mgrau/atomphys, ChristianGoueguel/specProc | code read: asks ASD for g; query not run |

## Stored copies that are right

ExoAtom (NIST set dated 2024-09-01), Cloudy/Stout, OpenWD, UCLCHEM, AtomicData.jl and payne-zero keep g = 5, 3, 1, 5.
PyNeb, ColRadPy and barklem/Equilibrium store J, which is right.

## Quick test

The ground level of S I (3P2) must have g = 5. If your file says 4, replace g by 2J + 1.
