# Checking the alternating cycles of J0416−5055

From the repository root run

    python3 findings/code/j0416-alternating-cycles/verify.py

Python 3, NumPy, SciPy, Astropy and requests are required. Online runs request four 7 by 7 pixel TESS cutouts from MAST. To use cached cutouts, supply one directory containing tess01_30.fits, tess01_31.fits, tess01_32.fits and tess01_97.fits as the first argument. The script regenerates tests.csv and residual.csv. No TESS images are bundled.

## Data and period search

* Gaia DR4 source 4782130283740997504. The derived table uses G transit times relative to the first accepted observation, in days, and magnitudes relative to the sample median. Use finite values with flux over error above three. The magnitude error is 1.0857362 divided by flux over error with a floor at half the median error. Time offsets do not affect these tests.
* TESS sectors 30, 31, 32 and 97 at ICRS 64.242606, −50.917798 degrees. Keep finite frames with quality zero. Subtract the median among outer pixels beyond 2.5 pixels with below-median baseline. Subtract a running mean of about 0.4 day in cadence order. Sum within 1.45 pixels of the WCS position. Discard samples more than ten median absolute deviations from the median. Retain native TESS times. No inter-survey timing fit or dilution correction.
* Scan a floating-mean sinusoid independently in each full set and each time-ordered half with seven samples per peak. The range is 0.05 to 100 cycles/day for Gaia and 0.5 to the smaller of 100 and 0.495 divided by the median cadence in days for TESS. Refine the top peak locally. Extra digits allow numerical comparison, not a measurement of the period error.

## Alternating-cycle test

The test frequency f is 1440 divided by 62.05994157576468 in cycles/day, from the original Gaia two-harmonic fit near the selected peak. Compare constant plus sine and cosine at f and 2f with the same terms plus sine and cosine at f/2 and 3f/2. These four additional coefficients permit alternating cycles. The amplitude ratio is the norm of the f/2 pair divided by the norm of the f pair in the extended fit.

The statistic is the reduction in weighted residual sum of squares. The simulation flips signs of restricted-model residuals in nonoverlapping six-hour blocks, with both models refitted by projection each time. The reported local p is (1 + exceedances) / 10000 for 9999 trials. Blocks start at the first retained time. The run uses one seeded random sequence across the five data sets. Results can vary slightly with implementation. This diagnostic assumes block sign symmetry and does not account for the initial search or all instrumental systematics. A p value of 0.0001 means no simulated exceedance at this resolution.

Offsets are distances from the WCS position to the pixel of largest fitted amplitude, in TESS pixels, across the entire cutout. These are coarse checks, not subpixel astrometry. The chart shows S97 after subtracting the restricted model. Points average residual flux in 48 bins over two cycles from the first kept timestamp. Bars are within-bin standard errors and ignore time correlations. The line is the difference of the two fitted models at bin centres. It is a fit to these data, not an independent prediction.

[ESA Gaia archive](https://gea.esac.esa.int/archive/) · [NASA MAST TESScut](https://mast.stsci.edu/tesscut/) · [Gaia DR3 neighbourhood](https://vizier.cds.unistra.fr/viz-bin/VizieR-4?-source=I/355/gaiadr3&-c=64.242606%20-50.917798&-c.rs=28)
