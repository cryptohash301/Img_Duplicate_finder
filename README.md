# Visual Image Duplicate Organizer

A Python-based utility to clean up large image collections by identifying and isolating visually similar images using Perceptual Hashing (pHash).

## Overview
Unlike standard duplicate finders that rely on file names or exact byte-for-byte comparisons, this tool uses **Perceptual Hashing (pHash)**. This means it can detect duplicates even if they have:
* Different filenames.
* Different file sizes or slight compression differences.
* Minor resizing.

It is particularly useful for managing massive galleries where manual sorting is impossible.

## Key Features
- **Visual Similarity Detection:** Powered by `imagehash` for high accuracy.
- **Automated Organization:** Moves duplicates to a dedicated `detected_duplicates` folder instead of permanent deletion (Safety First).
- **Progress Tracking:** Real-time progress bar using `tqdm`.

## Installation

1. Clone this repository:
   ```bash
   git clone [https://github.com/cryptohash301/Img_Duplicate_finder.git](https://github.com/cryptohash301/Img_Duplicate_finder.git)
   cd Img_Duplicate_finder