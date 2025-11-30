from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

def load_tiktok_data(use_example: bool = False) -> pd.DataFrame:
    """
    If use_example=True: load FAKE public dataset from data/example/.
    If use_example=False: load your REAL dataset from data/processed/.
    """
    if use_example:
        example_path = BASE_DIR / "data" / "example" / "tiktok_example.parquet"
        if not example_path.exists():
            raise FileNotFoundError(
                f"Example dataset not found at {example_path}. "
                "Run src/make_example_data.py first."
            )
        return pd.read_parquet(example_path)

    # Real, private dataset – this file should never be tracked in git
    real_path = BASE_DIR / "data" / "processed" / "tiktok_posts.parquet"
    if not real_path.exists():
        raise FileNotFoundError(
            f"Real dataset not found at {real_path}. "
            "Create it locally from your raw TikTok export."
        )
    return pd.read_parquet(real_path)
