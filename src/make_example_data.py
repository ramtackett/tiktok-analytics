from pathlib import Path
import numpy as np
import pandas as pd

def make_example_tiktok_data(n_rows: int = 50) -> pd.DataFrame:
    rng = np.random.default_rng(42)  # reproducible

    # Fake video IDs
    video_ids = [f"vid_{1000 + i}" for i in range(n_rows)]

    # Fake dates over ~60 days
    dates = pd.date_range("2025-01-01", periods=60, freq="D")
    post_datetimes = rng.choice(dates, size=n_rows)

    # Some example content pillars
    pillars = [
        "mental_health_humor",
        "marriage_real_talk",
        "midlife_crisis_bits",
        "philosophy_snacks",
        "family_chaos_comedy",
    ]
    content_pillar = rng.choice(pillars, size=n_rows)

    # Example captions per pillar (simple mapping)
    caption_templates = {
        "mental_health_humor": [
            "POV: your anxiety has its own anxiety 😂",
            "When the intrusive thoughts start doing improv.",
        ],
        "marriage_real_talk": [
            "Married people: what’s the dumbest thing you’ve argued about?",
            "He said 'I’m fine' and I believed him. Rookie move.",
        ],
        "midlife_crisis_bits": [
            "Buying skincare like it’s gonna fix my existential dread.",
            "Is this a midlife crisis or am I just bored?",
        ],
        "philosophy_snacks": [
            "Nietzsche would have LOVED TikTok, fight me.",
            "Explaining existentialism in 30 seconds or less.",
        ],
        "family_chaos_comedy": [
            "Family group chat: where logic goes to die.",
            "Thanksgiving: the original psychological thriller.",
        ],
    }

    captions = []
    for pillar in content_pillar:
        templates = caption_templates[pillar]
        captions.append(rng.choice(templates))

    # Fake hashtags
    hashtags_options = [
        "#tiktok", "#relatable", "#fyp", "#midlife",
        "#mentalhealth", "#marriagetok", "#comedy",
        "#storytime", "#over40", "#deepthoughts",
    ]

    hashtag_strings = []
    for _ in range(n_rows):
        k = rng.integers(2, 5)  # 2-4 hashtags
        tags = rng.choice(hashtags_options, size=k, replace=False)
        hashtag_strings.append(" ".join(tags))

    # Views skewed towards smaller numbers but with some bigger ones
    views = rng.integers(50, 800, size=n_rows)
    # Occasionally simulate a "mini-viral"
    spike_indices = rng.choice(n_rows, size=max(1, n_rows // 10), replace=False)
    views[spike_indices] *= rng.integers(5, 15, size=len(spike_indices))

    # Likes/comments/shares correlated with views
    likes = (views * rng.uniform(0.03, 0.15, size=n_rows)).astype(int)
    comments = (views * rng.uniform(0.005, 0.03, size=n_rows)).astype(int)
    shares = (views * rng.uniform(0.002, 0.02, size=n_rows)).astype(int)

    # Fake duration between 10 and 60 seconds
    duration_seconds = rng.integers(10, 60, size=n_rows)

    df = pd.DataFrame({
        "video_id": video_ids,
        "post_datetime": post_datetimes,
        "content_pillar": content_pillar,
        "caption": captions,
        "hashtags": hashtag_strings,
        "views": views,
        "likes": likes,
        "comments": comments,
        "shares": shares,
        "duration_seconds": duration_seconds,
    })

    # Engagement rate
    df["engagement_rate"] = (
        df["likes"] + df["comments"] + df["shares"]
    ) / df["views"].clip(lower=1)

    # Sort by date
    df = df.sort_values("post_datetime").reset_index(drop=True)

    return df


def main():
    base = Path(__file__).resolve().parent.parent
    out_dir = base / "data" / "example"
    out_dir.mkdir(parents=True, exist_ok=True)

    df = make_example_tiktok_data(n_rows=50)

    # Save as both parquet and csv for convenience
    df.to_parquet(out_dir / "tiktok_example.parquet", index=False)
    df.to_csv(out_dir / "tiktok_example.csv", index=False)

    print("Wrote:")
    print(" -", out_dir / "tiktok_example.parquet")
    print(" -", out_dir / "tiktok_example.csv")


if __name__ == "__main__":
    main()
