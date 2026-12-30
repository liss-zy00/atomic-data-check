Subject: NIST ASD 5.12: statistical weights of S I listed as 2J instead of 2J+1

Dear Dr. Kramida,

In ASD version 5.12, the levels of neutral sulfur (S I) appear with g = 2J instead of g = 2J + 1. For example, the ground level 3P2 has g = 4 instead of 5. This affects all levels with a single J > 0 that I could read (158 of 179 below the first limit), in both the Levels and Lines output.

The partition function shown by the site is affected too. For S I at Te = 0.5 eV it gives Z = 7.09. The same levels with g = 2J + 1 give 9.10. For O I the site and my calculation agree (8.93).

It may date from the S I update in version 5.12. The ExoAtom copy of the NIST levels, dated 1 September 2024, has the correct weights. The f and log(gf) values of S I that I checked are consistent with 2J + 1.

A second, smaller point: the Nd I line at 468.345 nm is listed as 4f4.6s2 5I4 (0.000) - 21345.572 cm-1, J = 6, with A = 5.2e7 s-1 and no forbidden-line label. The nearby level at 21345.837 cm-1, J = 4, predicts 468.3443 nm in air and seems a better match.

Details, code and a list of other lines that may deserve a look:
https://github.com/liss-zy00/atomic-data-check

If these are already known, please ignore this message. Thank you for maintaining the database.

Best regards,
Lizzy
