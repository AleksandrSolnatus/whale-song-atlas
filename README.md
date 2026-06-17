# Whale Song

An open, beginner-friendly attempt to study structure in whale vocalizations.

This project does not assume we can "translate" whale song directly. The first goal is more grounded: build tools and notes that help us compare recordings, find repeated units, visualize patterns, and ask better questions.

## Focus

Primary species:

- Humpback whale, because song structure is rich, public recordings are available, and repeated units/phrases are a natural first target.

Comparison species:

- Sperm whale, for coda-like click patterns.
- Orca, for call repertoires and group-specific dialects.
- Blue whale or fin whale, for lower-frequency patterned calls.

The comparison set is intentionally small. It lets us ask whether similar analysis methods reveal recurring units across species without letting the project become "all whale sounds at once."

## Repository Strategy

This repository should store:

- Code
- Notes
- Metadata
- Dataset links
- Dataset manifests
- Small example clips only when licensing and file size make sense
- Generated figures when useful

This repository should not store:

- Large audio archives
- Unlicensed recordings
- Raw datasets that can be referenced by URL or dataset ID

Large files should live in a remote dataset host such as Hugging Face Datasets, Zenodo, Kaggle, or the original public archive.

## First Milestones

1. Find public recordings and licenses.
2. Create a tiny manifest of remote audio files.
3. Generate spectrograms from a small sample.
4. Try basic segmentation into notes/calls.
5. Cluster repeated units.
6. Build a small listening and labeling interface.
7. Compare a few examples from other species.

## Scientific Posture

We are looking for structure, not claiming translation.

Useful questions:

- Which units repeat?
- Which units appear in stable sequences?
- How do songs change over time?
- Do recordings from different regions share motifs?
- Can machine clustering recover patterns that humans hear?
- Do different species need totally different features, or do some representations transfer?

Risky claims to avoid:

- "This sound means X" without behavioral context.
- "Whales have words" without evidence.
- "The model decoded whale language."

## Local Storage Promise

The project is designed so a laptop can participate without storing a large audio collection locally. Scripts should stream, cache lightly, or process small selected clips.

## First Probe

Install analysis dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Generate the first spectrogram from the manifest:

```bash
python3 scripts/analyze_probe.py dosits_humpback_ca_001
```

This writes temporary audio under `data/cache/` and generated outputs under `outputs/`, both of which are ignored by Git.
