---
id: two-red-hour-scale-variables
name: Two red Gaia variables with cycles of 64 and 66 minutes
batch_count: 2
short_description: Both cycles recur in split Gaia data. TESS also detects the 64-minute signal in a crowded aperture.
claim: Both halves of the Gaia G observations recover the catalog frequencies of two red variables. TESS also shows a 64.18-minute signal near Gaia DR4 27341040252326784, with uncertain source attribution.
claim_type: recovery
kind: Short-period stellar variability
uat:
  - Short period variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
coords:
  ra_deg: 44.79137
  dec_deg: 10.634473
identifiers:
  - Gaia DR4 27341040252326784
  - TIC 387599136
viewer: data-plot
images:
  fov_arcsec: 70
  survey: auto
summary_rows:
  - label: Gaia G visits
    value: "128"
    dim: Across 2 stars
  - label: Both Gaia halves agree
    value: "2 of 2"
    dim: Separate period searches
  - label: External peak matches
    value: "1 of 2"
    dim: Timing check with finite angular resolution
reproduce:
  command: python3 findings/code/two-red-hour-scale-variables/verify.py
  files:
    - path: findings/code/two-red-hour-scale-variables/fold.csv
      label: The numbers in the chart
    - path: findings/code/two-red-hour-scale-variables/catalog.csv
      label: Full source list and period comparison
    - path: findings/code/two-red-hour-scale-variables/gaia.csv
      label: Relative G photometry
    - path: findings/code/two-red-hour-scale-variables/external.csv
      label: External search results including non-recoveries
    - path: findings/code/two-red-hour-scale-variables/verify.py
      label: Repeat Gaia searches and check matches
    - path: findings/code/two-red-hour-scale-variables/README.md
      label: Archive queries and measurement definitions
  data_inputs: Relative Gaia G measurements and derived search results from TESS sector 71
credit:
  observed_by: ESA Gaia / DPAC and NASA TESS via MAST
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77), period comparison. ESA Gaia / DPAC previously published the classifier features.
data:
  survey: Gaia and TESS
  release: Gaia DR4 and TESS sector 71
  usage_rules: Derived measurements with attribution to the original surveys.
known_check:
  date: '2026-12-29'
  sources:
    - Gaia DR4 classifier features, eclipsing binaries and short time scale variables
    - VizieR VSX, ASAS-SN, Chen ZTF variables and Gaia DR3 neighbourhoods
    - Skydex public index and local Flanagan Zenodo tables
  result: Gaia DR4 already tabulates both dominant frequencies. These are recovery tests without a discovery claim.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-red-hour-scale-variables/fold.csv", "x": "phase", "y": ["bright"], "err": "error"}
    mode: "scatter"
    x_label: "Cycle phase"
    y_label: "Relative brightness (mag)"
    series:
      - label: "Gaia G"
        style: points
        points:
          [[0, 0.0219, 0.0352], [0.0009, 0.018, 0.0324], [0.0207, 0.0224, 0.045], [0.0218, 0.0686, 0.0151], [0.0499, 0.082, 0.0201], [0.0666, 0.2095, 0.0255], [0.0769, 0.0748, 0.0267], [0.0977, 0.0702, 0.0324],
           [0.1086, 0.0951, 0.0145], [0.1174, 0.1566, 0.0317], [0.1241, 0.1251, 0.0293], [0.1571, 0.1275, 0.0317], [0.1646, 0.1019, 0.038], [0.1876, 0.1034, 0.0208], [0.2204, 0.0663, 0.024], [0.2242, 0.0493, 0.0403],
           [0.264, 0.0729, 0.0194], [0.274, 0.1128, 0.0202], [0.2766, 0.1448, 0.0282], [0.2894, 0.0802, 0.0232], [0.3038, 0.1114, 0.0321], [0.312, 0.0776, 0.0277], [0.3146, 0.0811, 0.0206], [0.3189, 0.0998, 0.0254],
           [0.3264, 0.0977, 0.0447], [0.351, 0.0711, 0.0266], [0.3568, 0.0505, 0.0274], [0.3591, 0.0605, 0.0267], [0.36, 0.0438, 0.0134], [0.3782, 0.037, 0.0251], [0.4371, 0, 0.0208], [0.4482, 0.006, 0.0282],
           [0.4507, -0.0388, 0.0419], [0.5, 0.0314, 0.1369], [0.5028, -0.0671, 0.0288], [0.5224, -0.0812, 0.0173], [0.5392, -0.0918, 0.0259], [0.5444, -0.07, 0.0276], [0.5506, -0.0902, 0.0342], [0.5982, -0.1088, 0.032],
           [0.6036, -0.1604, 0.0439], [0.6141, -0.1665, 0.0366], [0.6144, -0.0912, 0.0255], [0.6241, -0.043, 0.0648], [0.6453, -0.1619, 0.0383], [0.6507, -0.1101, 0.0304], [0.6614, -0.1438, 0.0337], [0.6897, -0.1266, 0.0268],
           [0.6968, -0.1392, 0.0204], [0.7061, -0.1258, 0.0338], [0.7112, -0.1591, 0.023], [0.7184, -0.1751, 0.0134], [0.7186, -0.1819, 0.0243], [0.7198, -0.1352, 0.0257], [0.7248, -0.1825, 0.0134], [0.7369, -0.1094, 0.0295],
           [0.7699, -0.1475, 0.0363], [0.7776, -0.0275, 0.0259], [0.8397, -0.0535, 0.0211], [0.8488, -0.0912, 0.0284], [0.862, -0.0842, 0.0163], [0.8647, -0.09, 0.0177], [0.8846, -0.0133, 0.0259], [0.89, -0.06, 0.0327],
           [0.9098, -0.0451, 0.0236], [0.9171, 0.0505, 0.0556], [0.9316, -0.0131, 0.0296], [0.9504, -0.0392, 0.0254], [0.9541, -0.0354, 0.021], [0.9637, -0.0362, 0.0356], [0.9746, 0.0547, 0.0164], [0.9747, 0.0471, 0.0327],
           [0.9847, 0.0203, 0.0222]]
---
## Plain-language summary

Two red stars show large brightness changes in about an hour. Gaia already lists both frequencies. We checked whether they persist when the observations are split by date and whether a second telescope sees them.

## Introduction

I selected two red objects with Gaia BP minus RP above 2.6 and fitted brightness ranges above 0.25 magnitude. Fast rotation and orbital modulation offer possible explanations. Neither has been established.

## Methods

I searched each [Gaia G series](https://gea.esac.esa.int/archive/) and both time-ordered halves separately using a weighted Lomb–Scargle periodogram from 0.05 to 100 cycles per day. I repeated the fit at the selected frequency after removing the two points farthest from the median. The external searches used [TESS cutouts](https://mast.stsci.edu/tesscut/) without fixing the peak to the Gaia result. A match requires a frequency difference smaller than half the inverse time span of the tested series.

## Results

For Gaia DR4 27341040252326784, 73 G measurements yield a 64.178-minute cycle with a fitted range of 0.272 mag. TESS sector 71 gives 64.185 minutes in 10,022 measurements. Its two halves separately give peaks near the Gaia period.

For Gaia DR4 730302808649432832, 55 G measurements yield 66.298 minutes with a fitted range of 0.310 mag. No usable external time series was available for this entry. For each star the fit still explained more than 92% of the weighted variance after trimming.

The chart shows the individual Gaia measurements for the 64-minute source. Positive values indicate brighter visits.

## Discussion

A brighter Gaia source lies 16.16 arcseconds from the 64-minute target, inside one TESS pixel width. The TESS peak supports the timing but cannot by itself identify the star. The other target has a Gaia neighbour at 24.72 arcseconds. These observations do not establish that either star is in a close binary. Resolved colour photometry and velocity measurements could test that interpretation.
