# Roadmap

## Phase 0: Project Setup

- Create public repository.
- Decide whether GitHub, Hugging Face, or both should be canonical.
- Add data license notes before downloading anything.

## Phase 1: Listening Notebook

- Gather 5-10 legal sample clips by URL.
- Create spectrogram previews.
- Write short human observations for each clip.

## Phase 2: Feature Extraction

- Extract basic acoustic features:
  - duration
  - peak frequency
  - frequency range
  - energy contour
  - inter-call interval
  - spectrogram embedding

## Phase 3: Segmentation

- Detect candidate units.
- Export unit boundaries to a reviewable table.
- Listen to segments manually and mark obvious mistakes.

## Phase 4: Pattern Discovery

- Cluster units.
- Find repeated sequences.
- Compare sequences within a recording and across recordings.

## Phase 5: Cross-Species Probe

- Run the same analysis on a tiny sample from sperm whales, orcas, and one baleen whale species.
- Compare whether repeated units appear and whether the same features are useful.

## Phase 6: Interface

- Build a small browser tool to inspect:
  - waveform
  - spectrogram
  - detected units
  - cluster labels
  - notes

## Phase 7: Public Writeup

- Publish findings as careful, non-hype notes.
- Separate observations from interpretation.
- Invite critique from people who study bioacoustics.
