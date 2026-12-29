# Two red Gaia variables with cycles of 64 and 66 minutes

Use Python 3 with NumPy, SciPy and Astropy. From the repository root run

    python3 findings/code/two-red-hour-scale-variables/verify.py

The script repeats the Gaia searches, checks the trimmed fits and counts matches in the supplied independent period summaries. It does not re-download the external images. The external extraction recipe follows. Preserve source_id as a string or 64-bit integer.

## Gaia

Use the listed source IDs in the ESA Gaia archive. Query gaiadr4.vari_classifier_feature for ls_frequency, hybrid_frequency and model_half_frequency, all in cycles/day. The half-frequency model does not determine the physical period. The Gaia DR4 short-timescale and eclipsing-binary queries returned no rows for these IDs. For each epoch series, retain finite G visits with flux over error above three. Subtract the first time in days and the median magnitude. Use errors of 1.0857362 divided by flux over error with a floor at half their median. The chart is minus delta_G against phase modulo trial_min from the first retained time.

The original selected peak was refined with two harmonics to give trial_min. Compare it with the unrestricted sinusoidal blind_min and the two independent halves. The amplitude is the fitted magnitude range with the tabulated number of harmonics, using two when adding the second harmonic gave a nominal F test p below 0.001. Trimmed R squared uses the same frequency and harmonic count. at_DR4_LS_power uses the tabulated classifier LS frequency on the supplied data. Published digits facilitate comparisons, not error estimates.

The neighbour column uses Gaia DR3 sources between 0.55 and 28 arcseconds from the input position. A blank indicates none returned in that interval. It does not establish isolation.

## External timing checks

Rows in external.csv refer to the specified sectors or filters. Compare absolute dfT, the difference between the external and trial frequencies times the baseline in days, with 0.5. Split by observation count, re-search each half over the same range and use each half's own span. External fields without rows lack usable data. Null recoveries are retained.

For each TESS row request a 7 by 7 pixel MAST TESScut at the catalog position and sector. Keep finite frames with QUALITY zero. Subtract the median of the outer pixels beyond 2.5 pixels with below-median baseline flux. Subtract a 0.4 day running mean in cadence order using the nearest lower even count plus one, with reflected boundaries. Sum pixels within 1.45 pixels of the WCS coordinate, clip beyond ten median absolute deviations, and scan uniformly weighted sinusoids over 0.5 to min(100, 0.495 divided by the median cadence in days) cycles/day. Use seven samples per peak and refine the maximum locally. peak_pixel_distance is the distance of the largest fitted sinusoidal amplitude pixel at the trial frequency from the target position. The 21 arcsecond pixels allow confusion.
