"""Open the .pkl files in the data folder and log their contents.

Usage:
    python datasets/inspect_data.py                      # all .pkl files in datasets/original/
    python datasets/inspect_data.py --files yelpAll_recagent.pkl --rows 10
    python datasets/inspect_data.py --log-file data_inspection.log
"""
import argparse
import logging
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).parent / "original"

logger = logging.getLogger("inspect_data")


def setup_logging(log_file=None):
    handlers = [logging.StreamHandler()]
    if log_file:
        handlers.append(logging.FileHandler(log_file, mode="w", encoding="utf-8"))
    logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s", handlers=handlers)


def truncate(value, max_len):
    text = repr(value)
    return text if len(text) <= max_len else text[:max_len] + f"... ({len(text)} chars)"


def log_dataframe(df, rows, max_len):
    logger.info("Type: DataFrame | shape: %s", df.shape)
    logger.info("Columns and dtypes:\n%s", df.dtypes.to_string())

    # Cells often hold long lists/strings, so shorten them for the table preview
    preview = df.head(rows).map(lambda v: truncate(v, 60))
    logger.info("First %d rows:\n%s", rows, preview.to_string())

    # Full value of each column for the first row (nested lists/dicts are common here)
    if len(df):
        logger.info("First row, column by column:")
        for col, val in df.iloc[0].items():
            logger.info("  %s (%s): %s", col, type(val).__name__, truncate(val, max_len))


def log_object(obj, rows, max_len):
    if isinstance(obj, pd.DataFrame):
        log_dataframe(obj, rows, max_len)
    elif isinstance(obj, pd.Series):
        log_dataframe(obj.to_frame(), rows, max_len)
    elif isinstance(obj, dict):
        logger.info("Type: dict | %d keys", len(obj))
        for i, (k, v) in enumerate(obj.items()):
            if i >= rows:
                break
            logger.info("  %r -> (%s) %s", k, type(v).__name__, truncate(v, max_len))
    elif isinstance(obj, (list, tuple)):
        logger.info("Type: %s | length %d", type(obj).__name__, len(obj))
        for i, item in enumerate(obj[:rows]):
            logger.info("  [%d] (%s) %s", i, type(item).__name__, truncate(item, max_len))
    else:
        logger.info("Type: %s | %s", type(obj).__name__, truncate(obj, max_len))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--files", nargs="*", help="Specific .pkl filenames in datasets/original/ (default: all)")
    parser.add_argument("--rows", type=int, default=5, help="Number of rows/items to log per file")
    parser.add_argument("--max-len", type=int, default=1000, help="Max characters logged per value")
    parser.add_argument("--log-file", help="Also write the log to this file")
    args = parser.parse_args()

    setup_logging(args.log_file)

    paths = [DATA_DIR / f for f in args.files] if args.files else sorted(DATA_DIR.glob("*.pkl"))
    if not paths:
        logger.info("No .pkl files found in %s", DATA_DIR)
        return

    for path in paths:
        logger.info("=" * 80)
        logger.info("File: %s (%.1f MB)", path.name, path.stat().st_size / 1e6)
        try:
            obj = pd.read_pickle(path)
        except Exception as e:
            logger.error("Failed to load %s: %s", path.name, e)
            continue
        log_object(obj, args.rows, args.max_len)
        del obj  # files are large; free memory before the next one


if __name__ == "__main__":
    main()
