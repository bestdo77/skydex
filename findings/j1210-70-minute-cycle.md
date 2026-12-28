---
id: j1210-70-minute-cycle
name: Gaia and ZTF green light agree on a 70.47-minute cycle in J1210+0944
short_description: Separate searches in two full light curves give periods within 0.01 second.
claim: Gaia G and the full ZTF g series have their strongest peaks near 70.465 minutes. The ZTF r series does not independently recover this peak.
claim_type: recovery
kind: Photometric period candidate
uat:
  - Periodic variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 182.62506797235
  dec_deg: 9.7346487807159
identifiers:
  - Gaia DR4 3905940226460175744
summary_rows:
  - label: Gaia cycle
    value: 70.47 min
    dim: Photometric period
  - label: Gaia visits
    value: 67
    dim: G band
viewer: figure
images:
  fov_arcsec: 40
  survey: auto
  figure: findings/assets/j1210-70-minute-cycle/fold.webp
  figure_caption: Each curve fits the Gaia frequency with its own phase and amplitude. The vertical scales differ. Apparent alignment is by construction.
reproduce:
  command: python3 findings/code/j1210-70-minute-cycle/verify.py
  files:
    - path: findings/code/j1210-70-minute-cycle/README.md
      label: Archive links and selections
    - path: findings/code/j1210-70-minute-cycle/verify.py
      label: Independent searches and phase plot
    - path: findings/code/j1210-70-minute-cycle/measurements.csv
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

Gaia G and the full ZTF g series have their strongest peaks near 70.465 minutes. The ZTF r series does not independently recover this peak.

## Introduction

Gaia flags a possible Delta Scuti or SX Phoenicis star. Its classifier frequency gives power 0.277 in G. The 70.465-minute signal gives 0.652.

## Methods

I searched the [Gaia](https://gea.esac.esa.int/archive/) and [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html) light curves independently over 0.002 to 80 cycles per day with weighted floating-mean Lomb–Scargle periodograms. I refined the ten strongest candidate peaks and repeated the search in chronological halves. I selected this source after examining a larger sample. The powers are fractions of weighted variance explained and carry no survey-wide significance estimate.

## Results

The 67 Gaia visits give 70.465167 minutes. The 147 ZTF g measurements give 70.465071 minutes. The difference is 0.006 second, a comparison of peaks rather than a timing uncertainty. At the Gaia frequency the green measurements give power 0.291. The 126 red measurements give 0.078 and favor 19.527 minutes in the wide search.

## Discussion

The second Gaia half favors 70.637 minutes. Neither green half separately selects the full-series period. The repeated peak in the two full series merits a continuous light curve, especially because a small number of seasons might dominate the signal. The physical class remains uncertain.
