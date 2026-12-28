---
id: j1039-70-minute-cycle
name: Gaia and both main ZTF bands recover a 70.29-minute cycle in J1039+3916
short_description: Four half-series from ZTF reproduce the same brightness cycle.
claim: The strongest peaks in Gaia G and the main ZTF g and r series agree near 70.29 minutes. This cycle also leads each chronological half of both ZTF series.
claim_type: recovery
kind: Photometric period candidate
uat:
  - Periodic variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 159.96078368462
  dec_deg: 39.269016089592
identifiers:
  - Gaia DR4 779199701349103616
summary_rows:
  - label: Gaia cycle
    value: 70.29 min
    dim: Photometric period
  - label: Gaia visits
    value: 49
    dim: G band
viewer: figure
images:
  fov_arcsec: 40
  survey: auto
  figure: findings/assets/j1039-70-minute-cycle/fold.webp
  figure_caption: Each curve fits the Gaia frequency with its own phase and amplitude. The vertical scales differ. Apparent alignment is by construction.
reproduce:
  command: python3 findings/code/j1039-70-minute-cycle/verify.py
  files:
    - path: findings/code/j1039-70-minute-cycle/README.md
      label: Archive links and selections
    - path: findings/code/j1039-70-minute-cycle/verify.py
      label: Independent searches and phase plot
    - path: findings/code/j1039-70-minute-cycle/measurements.csv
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

The strongest peaks in Gaia G and the main ZTF g and r series agree near 70.29 minutes. This cycle also leads each chronological half of both ZTF series.

## Introduction

Gaia flags a possible Delta Scuti or SX Phoenicis star. The frequency used as a Gaia classifier feature corresponds to 192.90 minutes. In G it gives a power of 0.490, compared with 0.768 at the shorter cycle.

## Methods

I searched the [Gaia](https://gea.esac.esa.int/archive/) and [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html) light curves independently over 0.002 to 80 cycles per day with weighted floating-mean Lomb–Scargle periodograms. I refined the ten strongest candidate peaks and repeated the search in chronological halves. I selected this source after examining a larger sample. The powers are fractions of weighted variance explained and carry no survey-wide significance estimate.

## Results

Gaia gives 70.289698 minutes from 49 measurements. ZTF g and r give 70.289759 and 70.289903 minutes from 261 and 489 measurements. The four separate ZTF half-series peaks span 70.28949 to 70.29020 minutes. In the full bands, the fitted peak-to-peak variations at their respective best frequencies are 0.393 and 0.301 mag.

## Discussion

The second half of Gaia alone favors 24.176 minutes in this wide search. The 48 ZTF i points favor 48.229 minutes. Applying the main field fits to a smaller second field with a free magnitude offset improves on a constant by 28% in g but worsens it by 31% in r. The main field supports a repeating signal. A pulsation mode and stellar class remain open.
