---
id: j0416-alternating-cycles
name: Four TESS sectors confirm alternating cycles in J0416−5055
short_description: A red star varies every 62 minutes. A weaker signal repeats every two cycles in four TESS sectors.
claim: Four TESS sectors independently recover the 62.06-minute modulation of Gaia DR4 4782130283740997504 and support the weaker component in its Gaia half-frequency model. The alternation suggests a 124.12-minute photometric cycle. Its physical origin remains open.
claim_type: recovery
kind: Alternating cycles in a red variable star
uat:
  - Short period variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
coords:
  ra_deg: 64.242606
  dec_deg: -50.917798
identifiers:
  - Gaia DR4 4782130283740997504
  - Gaia DR3 4782130283740997504
  - TIC 219236493
summary_rows:
  - label: Main cycle
    value: 62.06 min
    dim: Strongest peak in each of four TESS sectors
  - label: Alternating pattern
    value: 124.12 min
    dim: Candidate photometric cycle
  - label: Half-frequency amplitude
    value: 9–12%
    dim: Relative to the main wave in TESS
images:
  fov_arcsec: 65
  survey: auto
viewer: data-plot
reproduce:
  command: python3 findings/code/j0416-alternating-cycles/verify.py
  files:
    - path: findings/code/j0416-alternating-cycles/residual.csv
      label: The numbers in the chart
    - path: findings/code/j0416-alternating-cycles/README.md
      label: Data access, tests and limitations
    - path: findings/code/j0416-alternating-cycles/verify.py
      label: Retrieve TESS cutouts and repeat the measurements
    - path: findings/code/j0416-alternating-cycles/gaia.csv
      label: Relative Gaia G measurements
    - path: findings/code/j0416-alternating-cycles/tests.csv
      label: Periods, amplitude ratios and pixel offsets
  data_inputs: Relative Gaia G photometry and public TESS full-frame images via MAST
credit:
  observed_by: ESA Gaia / DPAC and NASA TESS via MAST
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77), alternating-cycle analysis. Gaia DR4 already provides both the main and half-frequency fits.
data:
  survey: Gaia and TESS
  release: Gaia DR4 and TESS sectors 30, 31, 32 and 97
  usage_rules: Derived measurements with acknowledgement to ESA Gaia / DPAC, NASA TESS and MAST.
known_check:
  date: '2026-12-29'
  sources:
    - Gaia DR3, DR4 classifier features, DR4 short-timescale and eclipsing-binary tables
    - VizieR VSX, ASAS-SN, Chen ZTF variables and TESS eclipsing binaries
    - Skydex public index, GitHub issue search and cached Flanagan tables
  result: Gaia DR4 lists the main frequency, half-frequency model and amplitudes. This is an independent test with TESS. WISEA J041658.21-505504.1 matches the position. Literature coverage was incomplete. No priority claim.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/j0416-alternating-cycles/residual.csv", "x": "minutes", "y": ["mean"], "line": ["fit"], "err": "se"}
    mode: "scatter"
    x_label: "Time in double cycle (min)"
    y_label: "Residual flux (electrons/s)"
    series:
      - label: "TESS S97"
        style: points
        points:
          [[1.29, 0.0479, 0.1225], [3.88, 0.219, 0.1278], [6.46, 0.1081, 0.1233], [9.05, 0.1653, 0.1292], [11.64, -0.0616, 0.1249], [14.22, -0.0512, 0.1273], [16.81, 0.0208, 0.1248], [19.39, -0.2277, 0.1277],
           [21.98, -0.1504, 0.1175], [24.57, -0.0925, 0.1208], [27.15, -0.2253, 0.1206], [29.74, -0.1274, 0.1251], [32.32, -0.2774, 0.1179], [34.91, -0.1807, 0.1278], [37.49, 0.1368, 0.1318], [40.08, 0.0057, 0.1159],
           [42.67, -0.1835, 0.1188], [45.25, 0.1251, 0.1259], [47.84, -0.1003, 0.1296], [50.42, -0.123, 0.1107], [53.01, -0.0643, 0.1184], [55.6, -0.1108, 0.1051], [58.18, -0.1894, 0.1189], [60.77, -0.1676, 0.122],
           [63.35, -0.1509, 0.1219], [65.94, -0.1187, 0.1154], [68.52, -0.0743, 0.13], [71.11, 0.0669, 0.1182], [73.7, -0.1055, 0.1151], [76.28, 0.0056, 0.1249], [78.87, 0.0028, 0.1164], [81.45, 0.1523, 0.1098],
           [84.04, 0.1747, 0.1285], [86.63, 0.1361, 0.1283], [89.21, 0.252, 0.1153], [91.8, 0.2246, 0.1157], [94.38, 0.1146, 0.1111], [96.97, 0.1284, 0.1227], [99.55, -0.0605, 0.1227], [102.14, 0.0662, 0.1173],
           [104.73, -0.0225, 0.12], [107.31, 0.0391, 0.1276], [109.9, 0.0867, 0.1151], [112.48, 0.2121, 0.1245], [115.07, 0.0612, 0.1227], [117.66, -0.022, 0.1156], [120.24, 0.2192, 0.1105], [122.83, 0.116, 0.1175]]
      - label: "Alternating component"
        style: line
        points:
          [[1.29, 0.1538], [3.88, 0.1401], [6.46, 0.1114], [9.05, 0.0697], [11.64, 0.0194], [14.22, -0.0343], [16.81, -0.0853], [19.39, -0.1282],
           [21.98, -0.1585], [24.57, -0.1737], [27.15, -0.1733], [29.74, -0.159], [32.32, -0.1345], [37.49, -0.0751], [40.08, -0.0508], [42.67, -0.036],
           [45.25, -0.0328], [47.84, -0.0416], [50.42, -0.0606], [53.01, -0.086], [55.6, -0.113], [58.18, -0.1362], [60.77, -0.1505], [63.35, -0.152],
           [65.94, -0.1386], [68.52, -0.1104], [71.11, -0.0693], [73.7, -0.0195], [76.28, 0.0337], [78.87, 0.0844], [81.45, 0.1272], [84.04, 0.1576],
           [86.63, 0.1729], [89.21, 0.1727], [91.8, 0.1586], [94.38, 0.1342], [99.55, 0.0748], [102.14, 0.0505], [104.73, 0.0357], [107.31, 0.0327],
           [109.9, 0.0418], [112.48, 0.0612], [115.07, 0.0871], [117.66, 0.1145], [120.24, 0.138], [122.83, 0.1524]]
---
## Plain-language summary

This red star brightens and fades about once an hour. After removing that wave, I measured a smaller pattern that repeats about every two hours. The pattern shows up in both Gaia and TESS.

## Introduction

[Gaia DR4](https://gea.esac.esa.int/archive/) lists a frequency near 23.203 cycles per day for this star. Its vari_classifier_feature table also gives a half-frequency model at 11.601686 cycles per day. Its first two amplitudes are 0.00758 and 0.07238 mag. I tested whether that weaker component appears independently in TESS. Alternating maxima could arise from two different views of a rotating star or a tidally distorted binary.

## Methods

I searched 79 Gaia G visits spanning 1,927 days and independently searched each of four [TESS sectors](https://mast.stsci.edu/tesscut/). I then fixed the main frequency to the Gaia estimate. The first model fits a sinusoid and its second harmonic. The second adds terms at one half and three halves of the main frequency, allowing adjacent cycles to differ.

I tested the improvement with 9,999 random sign changes of the residuals in six-hour blocks. These are local tests at a selected frequency. They do not measure the false-alarm rate of the original survey search.

## Results

The strongest peak in every sector and each of eight sector halves was within 1.2 seconds of 62.06 minutes. The half-frequency amplitude was 11.8% of the main amplitude in Gaia G and 9.4–12.4% in TESS. The extra terms improved the fit in each sector, most clearly in sector 97, where none of the randomized trials matched the improvement.

The chart shows sector 97 after subtracting the first model. Points are means in 48 time bins over a 124.12-minute cycle. Bars show within-bin standard errors. The line shows the difference between the two models.

## Discussion

In each sector the strongest pixels at both frequencies lay within 0.64 TESS pixel of the target position. The nearest other Gaia DR3 source is about 23 arcseconds away. A TESS pixel spans about 21 arcseconds, so blending remains possible.

The weaker pattern varies in phase and is inconclusive in the second half of Gaia alone. I cannot identify either cycle as an orbital period. Resolved photometry and radial velocities over several hours could distinguish rotation from orbital motion.
