# Datasets

This folder stores dataset manifests, not large recordings.

## Current Rule

- `manifest.csv` can list candidate recordings, archives, and metadata.
- Raw audio should stay remote unless a clip is small, legal to redistribute, and intentionally added as an example.
- Anything with `license_status` set to `to_verify` is not approved for redistribution yet.

## Workflow

1. Add a candidate source to `manifest.csv`.
2. Verify access and licensing.
3. Mark whether it should remain remote-only.
4. Process only tiny selected samples locally.
5. Store generated metadata or features, not giant audio archives.
