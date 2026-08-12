import logging
from .reader import read_jsonl
from .parser import parse_line
from .transform import build_club, build_players
from .writer import CsvWriters

logger = logging.getLogger(__name__)

def run_pipeline(input_path: str, clubs_file, players_file) -> dict:
  writers = CsvWriters(clubs_file, players_file)
  stats = {"lines_read": 0, "clubs_written": 0, "players_written": 0, "discarded": 0}

  for line_number, raw_line in read_jsonl(input_path):
    stats["lines_read"] += 1

    data = parse_line(line_number, raw_line)
    if data is None:
      stats["discarded"] += 1
      continue

    club = build_club(data)
    if club is None:
      continue

    writers.write_club(club)
    stats["clubs_written"] += 1

    players = build_players(club.club_id, data.get("players"))
    writers.write_players(players)
    stats["players_written"] += len(players)

  return stats