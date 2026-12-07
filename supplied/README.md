# Supplied materials

Materials a paper needs that are missing from its paper and repo, found by us. Kept outside
`papers/<id>/` on purpose: that folder is mounted into every run at /paper, and plain runs must not see
these files. Each folder's SOURCE.md says where the files came from and how they were checked.

- `cleme/`: human EW scores from the cited Grundkiewicz et al. (2015), Table 3b.
- `langid/`: EuroGOV dataset, recovered from the Internet Archive (original host is dead).

Not needed for chrf: everything (system outputs, references, human judgments and the official
WMT14 scoring script) is public in https://www.statmt.org/wmt14/wmt14-metrics-task.tar.gz. Scoring the
repo's chrF++.py (commit e96ea86, -nw 0 -b 1) with that package's compute-segment-correlations
gives exactly 0.402 for fr-en.
