---
id: j1921-125-minute-cycle
name: Gaia shows a possible 124.86-minute brightness cycle near J1921−1118
short_description: Two halves of Gaia agree, while both ZTF bands favor other periods.
claim: Gaia G gives a candidate 124.86-minute signal in both halves of the time series. ZTF shows power at that frequency but favors different peaks. The varying source remains uncertain.
claim_type: recovery
kind: Photometric period candidate
uat:
  - Periodic variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 290.37759119615
  dec_deg: -11.316217229706
identifiers:
  - Gaia DR4 4199749112293868928
summary_rows:
  - label: Gaia cycle
    value: 124.86 min
    dim: Photometric period
  - label: Gaia visits
    value: 73
    dim: G band
viewer: figure
images:
  fov_arcsec: 40
  survey: auto
  figure: findings/assets/j1921-125-minute-cycle/fold.webp
  figure_caption: Each curve fits the Gaia frequency with its own phase and amplitude. The vertical scales differ. Apparent alignment is by construction.
reproduce:
  command: python3 findings/code/j1921-125-minute-cycle/verify.py
  files:
    - path: findings/code/j1921-125-minute-cycle/README.md
      label: Archive links and selections
    - path: findings/code/j1921-125-minute-cycle/verify.py
      label: Independent searches and phase plot
    - path: findings/code/j1921-125-minute-cycle/measurements.csv
      label: Derived photometry
  data_inputs: Gaia DR4 G and ZTF magnitudes with times and fitting uncertainties.
credit:
  observed_by: ESA Gaia / DPAC and ZTF
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and IRSA ZTF light curves
  usage_rules: Derived photometry with credit to the surveys and archives.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR4 classifier features and Gaia DR3 variability catalogs
    - AAVSO VSX, Chen et al. 2020 and ASAS-SN via VizieR
    - Selected SkyDex and Zenodo tables by Gaia identifier
  result: The listed external variability catalogs did not yield this period at the target position. Identifier searches can miss other names. No claim of priority.
reported_to: not yet
---
## Plain-language summary

Gaia G gives a candidate 124.86-minute signal in both halves of the time series. ZTF shows power at that frequency but favors different peaks. The varying source remains uncertain.

## Introduction

The Gaia classifier frequency has power 0.327 in G. A shorter cycle gives 0.620. A nearby red star about 3.83 arcseconds away raises the possibility of blended light.

## Methods

I searched the [Gaia](https://gea.esac.esa.int/archive/) and [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html) light curves independently over 0.002 to 80 cycles per day with weighted floating-mean Lomb–Scargle periodograms. I refined the ten strongest candidate peaks and repeated the search in chronological halves. I selected this source after examining a larger sample. The powers are fractions of weighted variance explained and carry no survey-wide significance estimate.

## Results

The full 73-point Gaia series gives 124.86084 minutes. Its halves give 124.86168 and 124.85728 minutes. At the Gaia frequency the 178 green and 270 red ZTF measurements give powers 0.120 and 0.126. Their highest peaks instead correspond to 1490.47 and 165.69 minutes.

## Discussion

The ZTF measurements provide only a check at a chosen frequency. They do not independently identify the cycle. Time-resolved difference imaging would determine which source varies. The period and host assignment are provisional.
