import unicodedata
from datetime import datetime

VALID_CHAMPIONSHIPS = {"SERIE A", "SERIE B"}

def _normalize(text: str) -> str:
  without_accents = unicodedata.normalize("NFKD", text)
  return "".join(c for c in without_accents if not unicodedata.combining(c))

def format_date(raw_value) -> str:
  if not isinstance(raw_value, str):
    return ""
  try:
    return datetime.strptime(raw_value, "%Y-%m-%d").strftime("%Y-%m-%d")
  except ValueError:
    return ""

def join_colors(colors) -> str:
  if not isinstance(colors, list):
    return ""
  return "|".join(str(c) for c in colors)

def is_target_championship(championship) -> bool:
  if not isinstance(championship, str):
    return False
  return _normalize(championship).strip().upper() in VALID_CHAMPIONSHIPS

def safe_str(value) -> str:
  return "" if value is None else str(value)