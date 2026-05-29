from pathlib import Path
import sys
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "worldbank_raw.csv"


def safe_print(text):
    """
    Print text safely on Windows terminals that may not support all Unicode characters.
    """
    text = str(text)
    text = text.replace("\ufeff", "[BOM]")
    print(text.encode("ascii", errors="replace").decode("ascii"))


def inspect_raw_file(file_path):
    """
    Print the first few lines exactly as they appear in the file,
    but safely for Windows terminals.
    """
    safe_print("\n=== FIRST 15 LINES OF FILE ===\n")

    with open(file_path, "r", encoding="utf-8-sig", errors="replace") as f:
        for i in range(15):
            line = f.readline()

            if not line:
                break

            safe_print(f"Line {i + 1}:")
            safe_print(line.strip())
            safe_print("-" * 80)


def read_csv_safely(file_path):
    """
    Find the real World Bank header row automatically.
    """
    encodings = ["utf-8-sig", "utf-8", "latin1"]

    for encoding in encodings:
        try:
            with open(file_path, "r", encoding=encoding, errors="replace") as f:
                lines = f.readlines()

            header_row = None

            for i, line in enumerate(lines):
                if "Country Name" in line and "Country Code" in line:
                    header_row = i
                    break

            if header_row is None:
                continue

            safe_print(f"\nHeader row found at line: {header_row + 1}")

            df = pd.read_csv(
                file_path,
                encoding=encoding,
                skiprows=header_row
            )

            return df

        except Exception as e:
            safe_print(f"Failed with encoding {encoding}: {e}")
            continue

    raise ValueError("Could not identify the World Bank header row.")


def main():
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"File not found:\n{RAW_FILE}"
        )

    inspect_raw_file(RAW_FILE)

    df = read_csv_safely(RAW_FILE)

    safe_print("\n=== DATASET INFO ===")
    safe_print(f"Rows: {df.shape[0]:,}")
    safe_print(f"Columns: {df.shape[1]:,}")

    safe_print("\n=== COLUMN NAMES ===")
    for col in df.columns:
        safe_print(col)

    safe_print("\n=== FIRST 5 RECORDS ===")
    safe_print(df.head().to_string())

    safe_print("\n=== MISSING VALUES ===")
    safe_print(df.isna().sum().sort_values(ascending=False).head(20).to_string())


if __name__ == "__main__":
    main()