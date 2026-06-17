#!/usr/bin/env python3
"""Fetch one manifest entry and generate a basic spectrogram."""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import urllib.request

import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np


ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "datasets" / "manifest.csv"
CACHE_DIR = ROOT / "data" / "cache" / "audio"
OUTPUT_DIR = ROOT / "outputs" / "probes"


def read_manifest() -> dict[str, dict[str, str]]:
    with MANIFEST.open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        return {row["id"]: row for row in rows}


def download(entry: dict[str, str]) -> pathlib.Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    suffix = pathlib.Path(entry["source_url"]).suffix or ".audio"
    target = CACHE_DIR / f"{entry['id']}{suffix}"
    if not target.exists():
        urllib.request.urlretrieve(entry["source_url"], target)
    return target


def analyze(entry: dict[str, str], audio_path: pathlib.Path) -> dict[str, object]:
    y, sr = librosa.load(audio_path, sr=None, mono=True)
    duration = float(librosa.get_duration(y=y, sr=sr))

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stem = entry["id"]
    image_path = OUTPUT_DIR / f"{stem}_spectrogram.png"
    metadata_path = OUTPUT_DIR / f"{stem}_metadata.json"

    n_fft = 2048
    hop_length = 512
    spectrogram = np.abs(librosa.stft(y, n_fft=n_fft, hop_length=hop_length))
    spectrogram_db = librosa.amplitude_to_db(spectrogram, ref=np.max)

    fig, ax = plt.subplots(figsize=(12, 5))
    img = librosa.display.specshow(
        spectrogram_db,
        sr=sr,
        hop_length=hop_length,
        x_axis="time",
        y_axis="hz",
        ax=ax,
    )
    ax.set_title(f"{entry['species']} - {entry['id']}")
    fig.colorbar(img, ax=ax, format="%+2.0f dB")
    fig.tight_layout()
    fig.savefig(image_path, dpi=160)
    plt.close(fig)

    metadata = {
        "id": entry["id"],
        "species": entry["species"],
        "source_name": entry["source_name"],
        "source_url": entry["source_url"],
        "license_status": entry["license_status"],
        "notes": entry["notes"],
        "sample_rate_hz": int(sr),
        "duration_seconds": round(duration, 3),
        "audio_cache_path": str(audio_path.relative_to(ROOT)),
        "spectrogram_path": str(image_path.relative_to(ROOT)),
    }
    metadata_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("entry_id", help="Manifest id to analyze")
    args = parser.parse_args()

    manifest = read_manifest()
    if args.entry_id not in manifest:
        raise SystemExit(f"Unknown manifest id: {args.entry_id}")

    entry = manifest[args.entry_id]
    if entry["license_status"] == "to_verify":
        raise SystemExit("Refusing to analyze an entry whose license is still to_verify.")

    audio_path = download(entry)
    metadata = analyze(entry, audio_path)
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
