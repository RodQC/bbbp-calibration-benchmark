# Molecular Bioactivity & Probability Calibration Benchmark

Portfolio benchmark evaluating binary classification and probability calibration on the **BBBP** (blood-brain barrier penetration) dataset from MoleculeNet. The goal is to compare simple baselines against linear and gradient-boosted models across **stratified** and **group-aware** splits—and audit where probability estimates break down.

## Project Structure
- `src/features.py` - CSV loader, regex-based SMILES structural features, and coarse grouping helper
- `notebooks/` - Exploratory analysis, calibration curves, and threshold trade-off notebooks
- `reports/` - Saved figures (such as calibration plots)
- `data/raw/` - Local MoleculeNet CSVs (gitignored)