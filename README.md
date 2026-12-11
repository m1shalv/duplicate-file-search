# Duplicate File Search

A Python command-line tool for finding duplicate files in a directory by comparing their content.

The project includes two implementations:
- **Baseline:** compares files directly, one pair at a time.
- **Optimized:** groups files by size and SHA-256 hash before confirming their content.

## Requirements

- Python 3.10 or newer

## Usage

Run the baseline implementation:

```bash
python src/baseline.py tests
```

Run the optimized implementation:

```bash
python src/optimized.py tests
```

Run the main CLI application:

```bash
python src/main.py tests
```

## Testing

The `tests/` directory contains sample files used to verify the correctness of duplicate detection.

The test cases include:
- Files with identical content.
- Files with different content.
- Files with different sizes.
- Empty files.
- Files with different names but identical content.

## Benchmark Dataset

A dataset can be generated using:

```bash
python benchmark/generate_dataset.py
```

The generator creates 1,770 files, including 770 duplicate copies, using a fixed random seed to ensure reproducibility.

## Implementation Details

### Baseline

The baseline implementation compares file contents directly using pairwise comparisons. It checks each file against the remaining files to identify duplicates.

### Optimized

The optimized implementation improves performance through two filtering stages:

1. Files are grouped by their size.
2. Files with matching sizes are grouped by their SHA-256 hashes.
3. Files with matching hashes are compared by their actual content to confirm duplicates.

This approach reduces unnecessary file comparisons while preserving correctness.