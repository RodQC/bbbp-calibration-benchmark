# Molecular Bioactivity & Probability Calibration Benchmark

Portfolio benchmark evaluating binary classification and probability calibration on the **BBBP** (blood-brain barrier penetration) dataset from MoleculeNet. The goal is to compare simple baselines against linear and gradient-boosted models across **stratified** and **group-aware** splits—and audit where probability estimates break down.

## Project Structure
- `src/features.py` - CSV loader, regex-based SMILES structural features, and coarse grouping helper
- `notebooks/` - Exploratory analysis, calibration curves, and threshold trade-off notebooks
- `reports/` - Saved figures (such as calibration plots)
- `data/raw/` - Local MoleculeNet CSVs (gitignored)

## Benchmark Results (BBBP)

Evaluated on `p_np` using regex-derived SMILES features (`src/features.py`); lower Brier score indicates better probability calibration.

| Evaluation Split | Model | ROC-AUC | PR-AUC | Brier Score |
| :--- | :--- | :---: | :---: | :---: |
| Stratified Holdout (80/20) | Dummy (prior) | 0.500 | 0.763 | 0.181 |
| Stratified Holdout (80/20) | LogReg (scaled) | 0.920 | 0.970 | 0.092 |
| Stratified Holdout (80/20) | HistGB | 0.947 | 0.981 | 0.077 |
| Stratified Holdout (80/20) | Calibrated HistGB (sigmoid, Brier only) | — | — | 0.070 |
| Grouped 5-Fold OOF (prefix proxy) | HistGB | 0.934 | 0.977 | 0.086 |

### Key Takeaways
- **Split delta:** Switching from a stratified 80/20 holdout to 5-fold grouped OOF reduced `HistGB` ROC-AUC by 0.013 (0.947 to 0.934) and increased Brier score from 0.077 to 0.086, indicating minor group/prefix sensitivity.
- **Calibration effect:** Sigmoid calibration improved holdout Brier score from 0.077 to 0.070, while the reliability curve (`reports/calibration_stratified.png`) shows overconfidence in mid-to-upper probability bins (including a sharp dip near ~0.55) that warrants threshold and bin-count checks.
