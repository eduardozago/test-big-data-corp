from .models import Club, Player
from . import rules

def build_club(data: dict) -> Club | None:
  club_id = data.get("club_id")
  if not club_id:
    return None
  if not rules.is_target_championship(data.get("championship")):
    return None

  return Club(
    club_id=rules.safe_str(club_id),
    name=rules.safe_str(data.get("name")),
    championship=rules.safe_str(data.get("championship")),
    founding_date=rules.format_date(data.get("founding_date")),
    city=rules.safe_str(data.get("city")),
    state=rules.safe_str(data.get("state")),
    country=rules.safe_str(data.get("country")),
    stadium=rules.safe_str(data.get("stadium")),
    president=rules.safe_str(data.get("president")),
    nickname=rules.safe_str(data.get("nickname")),
    colors=rules.join_colors(data.get("colors")),
  )

def build_players(club_id: str, raw_players) -> list[Player]:
  if not isinstance(raw_players, list):
    return []

  players = []
  for raw in raw_players:
    if not isinstance(raw, dict):
      continue
    player_id = raw.get("player_id")
    if not player_id:
      continue
    players.append(Player(
      club_id=club_id,
      player_id=rules.safe_str(player_id),
      name=rules.safe_str(raw.get("name")),
      age=rules.safe_str(raw.get("age")),
      goals=rules.safe_str(raw.get("goals")),
      debut_date=rules.format_date(raw.get("debut_date")),
      position=rules.safe_str(raw.get("position")),
      shirt_number=rules.safe_str(raw.get("shirt_number")),
    ))
    
  return players