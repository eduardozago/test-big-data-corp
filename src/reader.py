from typing import Iterator, Tuple

def read_jsonl(path: str) -> Iterator[Tuple[int, str]]:
  with open(path, "r", encoding="utf-8") as f:
    for line_number, raw_line in enumerate(f, start=1):
      stripped = raw_line.strip()
      if stripped:
        yield line_number, stripped