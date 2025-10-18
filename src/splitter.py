
"""
A safer, CLI-friendly chunked CSV splitter.

Usage:
    python src/splitter.py --input "D:/ML_python_project/itineraries.csv" --output "D:/ML_Final_Project/chunks" --chunk-size 1000000
"""
import argparse
import os
import pandas as pd

def split_csv(file_path: str, output_path: str, chunk_size: int = 10**6) -> None:
    os.makedirs(output_path, exist_ok=True)
    for i, chunk in enumerate(pd.read_csv(file_path, chunksize=chunk_size)):
        out_file = os.path.join(output_path, f"chunk_{i}.csv")
        chunk.to_csv(out_file, index=False)
        print(f"Saved: {out_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Split a large CSV into multiple chunk files.")
    parser.add_argument("--input", required=True, help="Path to the large CSV file.")
    parser.add_argument("--output", required=True, help="Directory to store chunk CSVs.")
    parser.add_argument("--chunk-size", type=int, default=10**6, help="Rows per chunk (default: 1,000,000).")
    args = parser.parse_args()

    split_csv(args.input, args.output, args.chunk_size)
