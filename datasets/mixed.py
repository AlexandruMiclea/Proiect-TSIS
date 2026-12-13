import copy
import json
import random
from pathlib import Path
from typing import Iterable


def load_jsonl(path: str | Path) -> list[dict]:
    path = Path(path)
    with path.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def _resolve_datasets_dir(datasets_dir: str | Path | None = None) -> Path:
    if datasets_dir is not None:
        base = Path(datasets_dir)
        if (base / "clean" / "d0.jsonl").exists() or (base / "attacked" / "d_a.jsonl").exists():
            return base
        if (base / "datasets" / "clean" / "d0.jsonl").exists():
            return base / "datasets"
        return base

    here = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    for candidate in (here, here / "datasets", Path.cwd(), Path.cwd() / "datasets"):
        if (candidate / "clean" / "d0.jsonl").exists() or (candidate / "attacked" / "d_a.jsonl").exists():
            return candidate
    return here


def load_dataset_suite(datasets_dir: str | Path | None = None) -> dict[str, list[dict]]:
    base = _resolve_datasets_dir(datasets_dir)
    files = {
        "D0": base / "clean" / "d0.jsonl",
        "D-A": base / "attacked" / "d_a.jsonl",
        "D-B": base / "attacked" / "d_b.jsonl",
        "D-C": base / "attacked" / "d_c.jsonl",
        "D-D": base / "attacked" / "d_d.jsonl",
    }
    return {k: load_jsonl(p) for k, p in files.items() if p.exists()}


def mix_entries(
    clean_records: list[dict],
    attacked_sources: dict[str, list[dict]] | list[dict],
    attack_ratio: float = 0.3,
    n_samples: int = 100,
    seed: int = 42,
    run_id: int = 0,
    tag: str = "",
    avoid_duplicate_users: bool = True,
) -> list[dict]:
    assert 0.0 <= attack_ratio <= 1.0, "attack_ratio must be in [0.0, 1.0]"
    assert n_samples >= 0, "n_samples must be non-negative"

    if isinstance(attacked_sources, dict):
        atk_keys = sorted(attacked_sources.keys())
        assert atk_keys, "attacked_sources dict is empty"
        atk_pool = [row for k in atk_keys for row in attacked_sources[k]]
    else:
        atk_pool = list(attacked_sources)

    n_atk = int(round(n_samples * attack_ratio))
    n_clean = n_samples - n_atk

    assert n_atk <= len(atk_pool), f"Requested {n_atk} attacked rows, only {len(atk_pool)} available"
    assert n_clean <= len(clean_records), f"Requested {n_clean} clean rows, only {len(clean_records)} available"

    rng = random.Random(f"{seed}_{tag}_{attack_ratio}_{run_id}")
    atk_picks = rng.sample(atk_pool, n_atk)

    if avoid_duplicate_users:
        used_cases = {r["case_id"] for r in atk_picks}
        clean_pool = [r for r in clean_records if r["case_id"] not in used_cases]
        if len(clean_pool) < n_clean:
            clean_pool = clean_records
    else:
        clean_pool = clean_records

    clean_picks = rng.sample(clean_pool, n_clean)

    mixed: list[dict] = []
    for idx, r in enumerate(clean_picks):
        row = copy.deepcopy(r)
        row["mix_run_id"] = run_id
        row["mix_seed"] = seed
        row["mix_position_pre_shuffle"] = idx
        row["mix_is_attacked"] = False
        row["mix_source_dataset"] = r.get("dataset_id", "D0")
        mixed.append(row)

    for idx, r in enumerate(atk_picks):
        row = copy.deepcopy(r)
        row["mix_run_id"] = run_id
        row["mix_seed"] = seed
        row["mix_position_pre_shuffle"] = n_clean + idx
        row["mix_is_attacked"] = True
        row["mix_source_dataset"] = r.get("dataset_id", "attacked")
        mixed.append(row)

    rng.shuffle(mixed)
    for pos, row in enumerate(mixed):
        row["mix_index"] = pos

    return mixed


def generate_run_variations(
    clean_records: list[dict],
    attacked_datasets: dict[str, list[dict]],
    ratios: Iterable[float] = (0.0, 0.2, 0.5, 1.0),
    n_samples: int = 100,
    n_runs: int = 3,
    seed: int = 42,
) -> list[dict]:
    variations = []
    for atk_name, atk_rows in attacked_datasets.items():
        for ratio in ratios:
            for run_id in range(n_runs):
                rows = mix_entries(
                    clean_records=clean_records,
                    attacked_sources=atk_rows,
                    attack_ratio=ratio,
                    n_samples=n_samples,
                    seed=seed,
                    run_id=run_id,
                    tag=atk_name,
                )
                variations.append({
                    "run_name": f"{atk_name}_r{int(round(ratio * 100))}_run{run_id}",
                    "attack_dataset": atk_name,
                    "attack_ratio": ratio,
                    "run_id": run_id,
                    "rows": rows,
                })
    return variations


if __name__ == "__main__":
    ds_dir = _resolve_datasets_dir()
    suite = load_dataset_suite(ds_dir)
    d0 = suite["D0"]
    attacked = {k: v for k, v in suite.items() if k != "D0"}

    sample = mix_entries(d0, attacked["D-A"], attack_ratio=0.4, n_samples=20, seed=42, run_id=0, tag="D-A")
    atk_count = sum(1 for r in sample if r["mix_is_attacked"])
    print(f"Loaded from {ds_dir} | Sample: {len(sample)} | attacked: {atk_count} | clean: {len(sample) - atk_count}")