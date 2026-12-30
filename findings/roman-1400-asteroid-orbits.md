---
id: roman-1400-asteroid-orbits
name: 250 uncatalogued asteroids with orbits, one of them near-Earth
batch_count: 250
short_description: Five nights of Roman images give orbits for 250 asteroids missing from the catalogue, one near-Earth.
claim: 250 asteroids followed by Roman on 23–27 December 2026 match no catalogued asteroid in our checks. Each has
  a fitted orbit. One, XLA157, is a near-Earth asteroid.
claim_type: candidate detection
status: candidate
kind: asteroids
uat:
- Asteroids
- Near-Earth objects
- Main belt asteroids
- Centaur group
moving: true
discoverer: Ruturaj Bhosale (@RUTURAJROCks)
discovered_date: '2026-12-30'
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/roman-1400-asteroid-orbits/neo-73-1.webp
    label: XLA157 · 25 Dec 17:15 UTC · F129
    crosshair: [0.379, 0.402]
  - src: findings/assets/roman-1400-asteroid-orbits/neo-73-2.webp
    label: XLA157 · 25 Dec 17:21 UTC · F129
    crosshair: [0.499, 0.501]
  - src: findings/assets/roman-1400-asteroid-orbits/neo-73-3.webp
    label: XLA157 · 25 Dec 17:27 UTC · F129
    crosshair: [0.622, 0.597]
  - src: findings/assets/roman-1400-asteroid-orbits/neo-63-1.webp
    label: XLA157 · 27 Dec 19:31 UTC · F146
    crosshair: [0.39, 0.366]
  - src: findings/assets/roman-1400-asteroid-orbits/neo-63-2.webp
    label: XLA157 · 27 Dec 19:55 UTC · F146
    crosshair: [0.61, 0.634]
  - src: findings/assets/roman-1400-asteroid-orbits/neo-stack.webp
    label: XLA157 · 17 images shifted to follow it and averaged
    crosshair: [0.5, 0.5]
  fov_arcsec: 8
  scale_label: 8″ field · north up, east left
coords:
  ra_deg: 34.9995508
  dec_deg: -4.2795164
  epoch_mjd: 61399.7228983
identifiers:
- XLA157
- XLA236
- XLA008
- XLA100
- XLA004
summary_rows:
- label: asteroids with no catalogue match
  value: '250'
  dim: 4,527 positions · 4 to 11 visits each · up to 4.6 days
- label: also in an earlier public list
  value: 112 of 250
  dim: Philip Youssef, Roman Field Notes, 29 December · the other 138 are not in it
- label: false objects expected
  value: 0 of 250
  dim: 95% upper limit 0.35 · from 20 runs on shifted images
- label: near-Earth asteroid XLA157
  value: a 0.969 au · e 0.363 · i 13.5°
  dim: 21 positions · roughly 100 m · its orbit stays 0.16 au from Earth's
- label: known asteroids found again
  value: 243 of 274 (89%)
  dim: 218 of 221 where Roman looked eight or more times
viewer_data:
  el: {a: 0.969093, e: 0.362872, i: 13.53114, node: 225.17666, peri: 16.22308, M0: 206.47823, n: 1.0331322, epoch: 2461400.213}
  obs_jd: [2461398.0876, 2461398.0916, 2461398.8766, 2461398.8845, 2461399.4422, 2461399.4461, 2461399.4501, 2461399.7667, 2461399.7746, 2461400.2189, 2461400.2229, 2461400.2269, 2461400.5311, 2461400.5472, 2461401.0052, 2461401.0091, 2461401.0132, 2461401.3240, 2461401.9153, 2461402.3135, 2461402.3295]
  orbits_file: findings/code/roman-1400-asteroid-orbits/catalog.csv
reproduce:
  command: python3 findings/code/roman-1400-asteroid-orbits/fit_orbits.py
  files:
  - path: findings/code/roman-1400-asteroid-orbits/catalog.csv
    label: The 250 asteroids, with orbits, brightness and the matching Roman Field Notes track
  - path: findings/code/roman-1400-asteroid-orbits/positions.csv
    label: All 4,527 positions
  - path: findings/code/roman-1400-asteroid-orbits/exposures.csv
    label: Time and Roman's place for each image
  - path: findings/code/roman-1400-asteroid-orbits/fit_orbits.py
    label: Second orbit fit and the left-out-visit test
  - path: findings/code/roman-1400-asteroid-orbits/elements.py
    label: Orbital elements, tested against the sightings
  - path: findings/code/roman-1400-asteroid-orbits/near_earth.py
    label: How close the orbits of XLA157 and XLA236 come to Earth's
  - path: findings/code/roman-1400-asteroid-orbits/check.csv
    label: Result of the second fit for each asteroid
  - path: findings/code/roman-1400-asteroid-orbits/controls.json
    label: Runs on shifted images, and recovery of known asteroids
  - path: findings/code/roman-1400-asteroid-orbits/known_recovered.csv
    label: The 265 known asteroids found by the same search
  - path: findings/code/roman-1400-asteroid-orbits/less_certain.csv
    label: 27 weaker objects, not counted
  - path: findings/code/roman-1400-asteroid-orbits/search/RULE.md
    label: Selection rule and every change made to it (search code in the same folder)
  data_inputs: Public Roman WFI single-exposure source catalogues, program 1400, passes 61, 62, 63, 72, 73, 75 and 76, from MAST
credit:
  observed_by: NASA Roman Space Telescope, WFI program 1400
  measured_by: Ruturaj Bhosale (@RUTURAJROCks)
  found_by: Ruturaj Bhosale (@RUTURAJROCks)
data:
  survey: Roman WFI, XMM-LSS field
  release: Program 1400, 23–27 December 2026 UTC
  usage_rules: Public data via STScI MAST
known_check:
  date: '2026-12-30'
  sources:
  - MPCORB of 30 December 2026 (1,604,187 orbits)
  - JPL Small-Body Database, comets and unusual asteroids (eight unusual orbits only)
  - Skydex moving-object entries in this field
  - Roman Field Notes, 133 tracks (Philip Youssef)
  result: No catalogued asteroid matches these 250. 112 are also in Roman Field Notes, nine of them published in roman-1400-nine-tracks.
    The Minor Planet Center's file of unlinked observations was not checked.
reported_to: not yet
---

## Plain-language summary

Roman looked at one patch of sky for five days, and 250 of the moving dots in its images match no asteroid in the catalogue. We worked out an orbit for each one. The most interesting is XLA157, roughly 100 metres across, whose path crosses Earth's distance from the Sun but never comes closer to Earth's orbit than about 24 million km.

## Introduction

This field was imaged for distant galaxies and supernovae, but it also catches everything passing through it. Following one asteroid over several days is what turns a moving dot into an orbit.

Philip Youssef (@phyous) searched the same images first. His [Roman Field Notes](https://phyous.github.io/roman-1400/) list 133 tracks, and nine are published with distances in [roman-1400-nine-tracks](https://skydex.org/roman-1400-nine-tracks). We did our search without his list and compared afterwards: 112 of our 250 are in it, including all nine. The other 138 are not, XLA157 among them.

## Methods

We took the source catalogues of all 20,736 detector images (12 visits, about 11 square degrees), removed everything that stayed in place, and linked the rest into orbits around the Sun, allowing for Roman's own motion. An object counts here if it was seen on four or more visits over more than two days and fits one orbit cleanly.

- **False objects:** we shifted whole visits on the sky and ran the same search 20 times, equal to 8.6 full fields. No object passed the rule used here. That puts the expected number of false ones at zero, with a 95% upper limit of 0.35.
- **Known asteroids:** the search found 243 of the 274 known asteroids it should have seen.
- **Second fit:** separately written orbit code agrees on the size of all 250 orbits within 2%. When one visit is left out and predicted from the others, the typical miss is 0.07″.

## Results

| Asteroid | a (au) | e | i (°) | Nearest to Sun (au) | Note |
|---|---:|---:|---:|---:|---|
| XLA157 | 0.969 | 0.363 | 13.5 | 0.62 | Near-Earth. 21 positions over 4.2 days, H about 23.0 |
| XLA236 | 1.75 | 0.18 | 21.5 | 1.43 | Mars-crosser or near-Earth (24% chance). Orbit still loose, H about 21.4 |
| XLA008 | 12.63 | 0.59 | 15.3 | 5.17 | Centaur-type orbit. Field Notes track X039 |
| XLA100 | 7.09 | 0.21 | 18.0 | 5.59 | Between Jupiter and Saturn. Track X041 |
| XLA054 | 11.89 | 0.37 | 18.2 | 7.50 | Centaur-type orbit. Published as X014 |
| XLA004 | 5.13 | 0.54 | 16.9 | 2.34 | Comet-like path, no tail or haze seen. Track X065 |

Most of the rest are ordinary main-belt asteroids. Nine more have orbits the size of Jupiter's. The median brightness is about V 23.5.

XLA157 is not a hazard. Of 200 orbits drawn from the fit, the middle 90% stay 0.162 to 0.165 au from Earth's orbit. XLA236 first looked near-Earth, but two more sightings measured in the images moved its orbit outward. None of its 200 drawn orbits passes within 0.05 au of Earth's orbit.

## Discussion

"Not catalogued" is not the same as discovered. These have not been sent to the Minor Planet Center, which decides that. We did not search its file of unlinked observations, so some may already have been seen by others.

- **Short arcs:** the orbits rest on at most 4.6 days. They are good enough to sort asteroids into families of orbits, not to find them again in a year.
- **Brightness and size:** V and H are converted from infrared, and the 100 metres assumes a typical surface.
- **Pictures:** we looked at images of 59 of the search's 277 unmatched objects, 32 of them among the 250. All 32 passed. Three failed, all weaker objects not counted here. One more, XLA285, was doubtful and failed the left-out-visit test, so we moved it out of the count.
- **Weaker objects:** 27 are listed separately and not claimed.
- **Changed after a first look:** the first full run missed too many known asteroids near the field edges, so we loosened how links start and ran it again. The rule for accepting an object did not change.

**What would settle it:** another night on XLA157. The fit places it within about 1 arcminute until late January 2027, at about V 23. XLA236 needs another night too: its orbit is the least certain of the ones named here.
