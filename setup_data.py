
from pathlib import Path
import shutil
import subprocess
import sys

import kagglehub

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"


def prepare_data():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    required_files = [
        "tmdb_5000_movies.csv",
        "tmdb_5000_credits.csv"
    ]

    if not all(
        (DATA_DIR / file).exists()
        for file in required_files
    ):
        print("Downloading movie dataset...")

        dataset_path = Path(
            kagglehub.dataset_download(
                "tmdb/tmdb-movie-metadata/versions/2"
            )
        )

        for file in required_files:
            shutil.copy2(
                dataset_path / file,
                DATA_DIR / file
            )

        print("Dataset downloaded successfully.")

    if not (DATA_DIR / "processed_movies.csv").exists():

        print("Preprocessing movie dataset...")

        subprocess.run(
            [sys.executable,
             str(BASE_DIR / "preprocessing.py")],
            check=True
        )

    print("Movie dataset is ready!")


if __name__ == "__main__":
    prepare_data()
