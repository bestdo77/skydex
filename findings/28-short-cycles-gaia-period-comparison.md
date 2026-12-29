---
id: 28-short-cycles-gaia-period-comparison
name: 28 short brightness cycles that differ from Gaia DR4 feature periods
batch_count: 28
short_description: TESS or ZTF independently recovers the strongest peak for 12 of the 28 stars.
claim: For 28 stars the strongest peak in a new search of Gaia G data corresponds to 37.59–72.15 minutes and differs from the DR4 classifier feature period. Independent survey searches recover 12 of these cycles.
claim_type: measurement
kind: Short-period stellar variability
uat:
  - Short period variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
coords:
  ra_deg: 220.637009
  dec_deg: -12.166224
identifiers:
  - Gaia DR4 6323754746771561344
  - TIC 1179845589
viewer: data-plot
images:
  fov_arcsec: 70
  survey: auto
summary_rows:
  - label: Gaia G visits
    value: "2336"
    dim: Across 28 stars
  - label: Both Gaia halves agree
    value: "27 of 28"
    dim: Separate period searches
  - label: External peak matches
    value: "12 of 28"
    dim: Timing check with finite angular resolution
reproduce:
  command: python3 findings/code/28-short-cycles-gaia-period-comparison/verify.py
  files:
    - path: findings/code/28-short-cycles-gaia-period-comparison/fold.csv
      label: The numbers in the chart
    - path: findings/code/28-short-cycles-gaia-period-comparison/catalog.csv
      label: Full source list and period comparison
    - path: findings/code/28-short-cycles-gaia-period-comparison/gaia.csv
      label: Relative G photometry
    - path: findings/code/28-short-cycles-gaia-period-comparison/external.csv
      label: External search results including non-recoveries
    - path: findings/code/28-short-cycles-gaia-period-comparison/verify.py
      label: Repeat Gaia searches and check matches
    - path: findings/code/28-short-cycles-gaia-period-comparison/README.md
      label: Archive queries and measurement definitions
  data_inputs: Relative Gaia G measurements and derived search results from TESS full-frame images and ZTF g, r and i
credit:
  observed_by: ESA Gaia / DPAC and NASA TESS via MAST, with ZTF data from IPAC IRSA
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77), period comparison. ESA Gaia / DPAC previously published the classifier features.
data:
  survey: Gaia, TESS and ZTF
  release: Gaia DR4 and TESS full-frame images and ZTF g, r and i
  usage_rules: Derived measurements with attribution to the original surveys.
known_check:
  date: '2026-12-29'
  sources:
    - Gaia DR4 classifier features, eclipsing binaries and short time scale variables
    - VizieR VSX, ASAS-SN, Chen ZTF variables and Gaia DR3 neighbourhoods
    - Skydex public index and local Flanagan Zenodo tables
  result: All 28 sources have DR4 classifier features. The reported cycles differ from the archived LS and hybrid choices. This is a comparison of measurements. Earlier periods under other names or in unsearched attachments remain possible. No priority claim.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/28-short-cycles-gaia-period-comparison/fold.csv", "x": "phase", "y": ["bright"], "err": "error"}
    mode: "scatter"
    x_label: "Cycle phase"
    y_label: "Relative brightness (mag)"
    series:
      - label: "Gaia G"
        style: points
        points:
          [[0, 0.0145, 0.0051], [0.0089, 0.0185, 0.0051], [0.043, 0.0545, 0.0088], [0.0586, 0.0663, 0.0063], [0.0588, 0.0617, 0.004], [0.0706, 0.054, 0.0074], [0.0747, 0.0713, 0.0081], [0.0758, 0.0529, 0.0082],
           [0.1027, 0.0672, 0.006], [0.1062, 0.0875, 0.0083], [0.1222, 0.0768, 0.0051], [0.1313, 0.08, 0.0048], [0.1527, 0.0919, 0.0055], [0.1539, 0.079, 0.0066], [0.1691, 0.0928, 0.0064], [0.1697, 0.0897, 0.0069],
           [0.201, 0.0923, 0.0064], [0.2133, 0.0913, 0.0078], [0.2168, 0.1037, 0.0033], [0.2259, 0.0964, 0.0053], [0.2309, 0.1468, 0.1093], [0.279, 0.0739, 0.0044], [0.2949, 0.066, 0.0087], [0.3362, 0.0589, 0.0103],
           [0.357, 0.0594, 0.0266], [0.3721, 0.0473, 0.0064], [0.3956, 0.0174, 0.0073], [0.4107, 0.0033, 0.0085], [0.4342, 0.0125, 0.0086], [0.4501, 0.0087, 0.0046], [0.4586, -0.0167, 0.0097], [0.4599, 0.0359, 0.035],
           [0.4658, 0.009, 0.0041], [0.4732, -0.0084, 0.0048], [0.475, -0.0019, 0.005], [0.5106, -0.0183, 0.0033], [0.5112, -0.017, 0.005], [0.5122, -0.0152, 0.0093], [0.5289, -0.0271, 0.0068], [0.541, -0.0283, 0.0055],
           [0.543, -0.0522, 0.0051], [0.5597, -0.0432, 0.0124], [0.5893, -0.0536, 0.0054], [0.5901, -0.0474, 0.005], [0.599, -0.0433, 0.0061], [0.6068, -0.0338, 0.0088], [0.6149, -0.0509, 0.0093], [0.6352, -0.0655, 0.007],
           [0.638, -0.0587, 0.0069], [0.6392, -0.0211, 0.0472], [0.6533, -0.0574, 0.0056], [0.6676, -0.0626, 0.007], [0.6681, -0.0558, 0.0062], [0.6832, -0.0859, 0.0162], [0.6929, -0.0579, 0.0072], [0.7147, -0.0716, 0.0041],
           [0.7331, -0.0648, 0.0046], [0.746, -0.0708, 0.0046], [0.7472, -0.0678, 0.0092], [0.7627, -0.0645, 0.0091], [0.8078, -0.0645, 0.0148], [0.8229, -0.051, 0.0082], [0.8626, -0.0504, 0.0062], [0.9028, -0.0411, 0.0065],
           [0.9133, -0.0244, 0.0065], [0.9193, -0.0291, 0.0084], [0.9503, -0.0075, 0.0076], [0.9566, -0.0064, 0.0065], [0.9644, 0.0019, 0.0059], [0.9772, 0.0089, 0.0103], [0.9808, 0.0054, 0.0061], [0.9959, 0.0114, 0.0037]]
---
## Plain-language summary

The strongest cycle in a fresh search of each star differs from the period associated with a Gaia classification feature. Twelve of the shorter cycles also turn up in observations by another telescope. We include the other sixteen as candidates with less evidence.

## Introduction

The Gaia DR4 classifier uses frequency measurements among many inputs. I compared those measurements with an independent search of the same G observations. I selected this sample for strong short cycles that disagree with the catalog features. This selection cannot measure a catalog error rate.

## Methods

I searched each [Gaia G series](https://gea.esac.esa.int/archive/) and both time-ordered halves separately using a weighted Lomb–Scargle periodogram from 0.05 to 100 cycles per day. I repeated the fit at the selected frequency after removing the two points farthest from the median. The external searches used [TESS cutouts](https://mast.stsci.edu/tesscut/) and available [ZTF photometry](https://irsa.ipac.caltech.edu/) without fixing the peak to the Gaia result. A match requires a frequency difference smaller than half the inverse time span of the tested series.

## Results

All 28 fits retained at least 80% of the weighted variance after trimming. Both halves recovered the cycle in 27 stars. For Gaia DR4 3968143443238498432 the first half favours 54.292 minutes over the full series value of 54.867 minutes.

Eleven TESS fields and one ZTF source agree with the Gaia search. Nine of those twelve also agree in both halves of at least one external series. For the star shown, Gaia DR4 6323754746771561344, the catalog LS feature corresponds to 123.48 minutes. Gaia and ZTF g, r and i separately favour 50.892 minutes. Only g and r pass both ZTF half tests. The chart shows individual Gaia visits with brighter points higher.

## Discussion

TESS pixels span about 21 arcseconds. A brighter neighbour 14.6 arcseconds from Gaia DR4 6190952055877480576 complicates attribution of its 71.68-minute cycle. External non-recovery is inconclusive for faint or blended sources. The catalog includes the competing peak, the single-survey cases and the independent checks. A period alone does not determine the stellar type or establish an orbit.
