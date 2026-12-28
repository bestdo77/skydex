# J1039+3916 measurements

Run python3 findings/code/j1039-70-minute-cycle/verify.py from the repository root with NumPy, pandas, SciPy, Astropy, matplotlib and Pillow.

[Gaia DR4](https://gea.esac.esa.int/archive/) source 779199701349103616 contributes G magnitudes at times relative to its first retained transit in days. Gaia errors were capped at 0.15 mag before adding the error floor. The frequency comparison uses vari_classifier_feature.ls_frequency = 7.464934 cycles/day.

[IRSA ZTF](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20159.96078368462%2039.269016089592%200.00083333&FORMAT=CSV) object IDs are 712106400001396, 712206400002487, 712306400007949. Additional field 1711 uses 1711116400002120 and 1711216400005183. Require catflags zero, 0 < magerr < 0.35 and distinct HJD per object. Time is HJD minus 2459000. Bands ending in 2 identify the smaller field. The main searches require at least 40 points per band. The second field checks the first field fit with only a free magnitude shift. The printed gain is the fractional reduction of weighted squared residuals against a constant and is descriptive for small samples.

The columns are band, time in days, magnitude and fit uncertainty in magnitudes. Both surveys include a 0.02 mag error floor in quadrature. Absolute phases across surveys are not compared. Credit to ESA Gaia and DPAC, the Zwicky Transient Facility collaboration and Caltech/IPAC IRSA.
