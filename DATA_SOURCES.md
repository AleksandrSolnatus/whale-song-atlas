# Data Sources

This file tracks candidate sources for whale recordings and their licensing status.

## Candidate Sources

| Source | Species | Data Type | License / Access | Notes |
| --- | --- | --- | --- | --- |
| Watkins Marine Mammal Sound Database | Many | Audio clips | To verify | Strong candidate for early examples. |
| NOAA / NCEI passive acoustic archives | Many | Audio recordings | To verify | Potentially large; use metadata-first approach. |
| Kaggle whale audio datasets | Varies | Audio / labels | To verify per dataset | Useful for starter experiments if licenses are clear. |
| Hugging Face datasets | Varies | Audio / metadata | To verify per dataset | Good target for remote-hosted dataset manifests. |
| Project CETI public materials | Sperm whale | Research outputs / examples | To verify | Useful context; do not assume raw data access. |

## Manifest Format

Use a small CSV or JSONL manifest rather than storing large audio files locally.

Suggested fields:

- `id`
- `species`
- `source`
- `source_url`
- `license`
- `duration_seconds`
- `sample_rate_hz`
- `location`
- `date`
- `notes`

## Storage Rule

Only commit files that are small, legal to redistribute, and useful as examples. Prefer remote links for everything else.
