import pandas as pd

def load_bbbp(path: str = "data/raw/BBBP.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.dropna(subset=["smiles", "p_np"]).copy()
    df["p_np"] = df["p_np"].astype(int)
    return df.reset_index(drop=True)

def extract_structural_features(smiles_series: pd.Series) -> pd.DataFrame:
    s = smiles_series.fillna("")
    return pd.DataFrame({
        "smiles_len": s.str.len(),
        "c_upper": s.str.count("C"),
        "c_lower": s.str.count("C"),
        "n_count": s.str.count(r"[Nn]"),
        "o_count": s.str.count(r"[Oo]"),
        "s_count": s.str.count(r"[Ss]"),
        "f_count": s.str.count("F"),
        "cl_count": s.str.count("Cl"),
        "ring_digits": s.str.count(r"[1-9]"),
        "branches": s.str.count(r"\("),
        "aromatic_ratio": s.str.count("c") / s.str.len().clip(lower=1),
    })

def coarse_group_key(smiles_series: pd.Series) -> pd.Series:
    s = smiles_series.fillna("")
    return s.str.replace(r"[^A-Za-z]", "", regex=True).str[:8]