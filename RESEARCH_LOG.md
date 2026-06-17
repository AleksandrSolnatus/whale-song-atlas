# Research Log

## 2026-06-17: Source Triage Begins

Goal: find a tiny set of legal, remote-first recordings and source pages for the first analysis pass.

### Starter Finding

The Discovery of Sound in the Sea humpback page has one direct humpback song recording:

- Page: https://dosits.org/galleries/audio-gallery/marine-mammals/baleen-whales/humpback-whale/
- Audio: https://dosits.org/wp-content/uploads/2023/01/hump1.mp3
- Species: humpback whale
- Location/context: Cordell Bank Canyon, off San Francisco, California
- Credit: Thomas R. Kieckhefer, as stated by DOSITS
- License note on page: Creative Commons, non-commercial attribution, International 3.0
- Local decision: keep remote-only for now

This is our first good "probe" clip: not enough for conclusions, but enough to test downloading, spectrogram generation, segmentation ideas, and note-taking.

### NOAA Passive Acoustic Data

NOAA NCEI has an official Passive Acoustic Data archive:

- Page: https://www.ncei.noaa.gov/products/passive-acoustic-data
- It provides access through a passive acoustic data map, Google Cloud Platform bucket, and project portals.
- It hosts raw audio files and data products, but individual datasets have their own citations and documentation.

Decision: treat NOAA as a high-quality archive to mine carefully after we pick a small target dataset. Do not bulk download.

### DOSITS Comparison Pages

DOSITS has useful context pages for orca, sperm whale, and blue whale vocalizations:

- Orca: https://dosits.org/galleries/audio-gallery/marine-mammals/toothed-whales/killer-whale-orca/
- Sperm whale: https://dosits.org/galleries/audio-gallery/marine-mammals/toothed-whales/sperm-whale/
- Blue whale: https://dosits.org/galleries/audio-gallery/marine-mammals/baleen-whales/blue-whale/

First pass did not find direct reusable audio files on those pages. The site footer says all rights reserved, so do not copy page media unless a specific recording has its own clear license.

### Next Step

Use the humpback probe clip to build a minimal script that:

1. reads the manifest,
2. fetches a selected remote clip into a temporary/cache folder,
3. generates a spectrogram image,
4. writes a tiny metadata summary,
5. keeps raw audio out of Git.
