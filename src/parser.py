import json
import logging

logger = logging.getLogger(__name__)

def parse_line(line_number: int, raw_line: str) -> dict | None:
  try:
    data = json.loads(raw_line)
  except json.JSONDecodeError:
    logger.warning("Line %d: invalid JSON, discarded", line_number)
    return None

  if not isinstance(data, dict):
    logger.warning("Line %d: not a JSON object, discarded", line_number)
    return None

  return data