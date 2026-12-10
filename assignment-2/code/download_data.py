"""OPTIONAL - download more EEGMMIDB recordings from PhysioNet using MNE.

The lecturer's Example 7 archive already holds subjects 1-10 (runs 3, 7, 11).
Use this only to add subjects or the imagined-movement runs. Each run is
about 2.5 MB, so 109 subjects x 3 runs is about 0.8 GB.

Run from the assignment-2 folder:
    python code/download_data.py --subjects 1-20 --task actual
    python code/download_data.py --subjects 1-10 --task imagined

Files go to data/raw/MNE-eegbci-data/... which run_preprocessing.py also searches.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mne.datasets import eegbci  # noqa: E402

import eeg_pipeline as ep  # noqa: E402

A2 = Path(__file__).resolve().parent.parent


def parse_subjects(text):
    """'1-5,8' -> [1, 2, 3, 4, 5, 8]"""
    subjects = []
    for part in text.split(","):
        lo, _, hi = part.partition("-")
        subjects.extend(range(int(lo), int(hi or lo) + 1))
    if not all(1 <= s <= 109 for s in subjects):
        sys.exit("Subjects must be between 1 and 109.")
    return subjects


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--subjects", default="1-10", help="e.g. 1-10 or 1-5,8")
    parser.add_argument("--task", choices=list(ep.LEFT_RIGHT_RUNS), default="actual")
    parser.add_argument("--path", type=Path, default=A2 / "data" / "raw")
    args = parser.parse_args()

    args.path.mkdir(parents=True, exist_ok=True)
    runs = ep.LEFT_RIGHT_RUNS[args.task]
    for s in parse_subjects(args.subjects):
        files = eegbci.load_data(s, runs, path=args.path, update_path=False)
        print(f"S{s:03d}: {len(files)} files")


if __name__ == "__main__":
    main()
