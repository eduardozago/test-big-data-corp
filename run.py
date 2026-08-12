import argparse
import logging
import os
from src.pipeline import run_pipeline

def main():
  parser = argparse.ArgumentParser(description="Convert clubs/players from JSONL to CSV")
  parser.add_argument("input_path", help="Path to the input JSONL file")
  parser.add_argument("--output-dir", default="output", help="Output directory (default: output/)")
  args = parser.parse_args()

  logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
  os.makedirs(args.output_dir, exist_ok=True)
  clubs_path = os.path.join(args.output_dir, "clubs.csv")
  players_path = os.path.join(args.output_dir, "players.csv")

  with open(clubs_path, "w", newline="", encoding="utf-8") as clubs_file, \
      open(players_path, "w", newline="", encoding="utf-8") as players_file:
    stats = run_pipeline(args.input_path, clubs_file, players_file)

  print(f"Lines read: {stats['lines_read']}")
  print(f"Clubs written: {stats['clubs_written']}")
  print(f"Players written: {stats['players_written']}")
  print(f"Lines discarded (invalid JSON): {stats['discarded']}")

if __name__ == "__main__":
  main()