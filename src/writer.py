import csv
from typing import TextIO
from .models import Club, Player

class CsvWriters:
  def __init__(self, clubs_file: TextIO, players_file: TextIO):
    self._clubs_writer = csv.writer(clubs_file)
    self._players_writer = csv.writer(players_file)
    self._clubs_writer.writerow(Club.CSV_HEADER)
    self._players_writer.writerow(Player.CSV_HEADER)

  def write_club(self, club: Club) -> None:
    self._clubs_writer.writerow(club.to_row())

  def write_players(self, players: list[Player]) -> None:
    self._players_writer.writerows(p.to_row() for p in players)