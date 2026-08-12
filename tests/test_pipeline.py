import io
import csv
import json

from src.pipeline import run_pipeline


def _run(tmp_path, jsonl_text: str):
  input_path = tmp_path / "input.jsonl"
  input_path.write_text(jsonl_text, encoding="utf-8")

  clubs_file = io.StringIO()
  players_file = io.StringIO()
  stats = run_pipeline(str(input_path), clubs_file, players_file)

  clubs_rows = list(csv.reader(io.StringIO(clubs_file.getvalue())))
  players_rows = list(csv.reader(io.StringIO(players_file.getvalue())))
  return stats, clubs_rows, players_rows


class TestRunPipeline:
  def test_full_sample_matches_expected_rows(self, tmp_path):
    jsonl = "\n".join([
      '{"club_id":"SCCP","name":"Corinthians","championship":"SERIE A","founding_date":"1910-09-01","city":"São Paulo","state":"SP","country":"Brasil","stadium":"Neo Química Arena","president":"Augusto Melo","nickname":"Timão","colors":["preto","branco"],"players":[{"player_id":"SCCP-10","name":"Rodrigo Garro","age":26,"goals":8,"debut_date":"2024-01-18","position":"Meia","shirt_number":10}]}',
      '{"club_id":"AVA","name":"Avaí","championship":"SERIE B","founding_date":"1923-09-01","city":"Florianópolis","state":"SC","country":"Brasil","stadium":"Ressacada","president":"Júlio Heerdt","nickname":"Leão da Ilha","colors":[],"players":[]}',
      '{"club_id":"NAC","name":"Nacional","championship":"SEM CAMPEONATO","founding_date":"1919-06-04","city":"São Paulo","state":"SP","country":"Brasil","stadium":"Nicolau Alayon","president":"Antônio Carlos","nickname":"Naça","colors":["azul"],"players":[]}',
    ])
    stats, clubs_rows, players_rows = _run(tmp_path, jsonl)

    assert stats == {
      "lines_read": 3,
      "clubs_written": 2,
      "players_written": 1,
      "discarded": 0,
    }
    # header + SCCP + AVA; NAC (other championship) must be absent
    assert len(clubs_rows) == 3
    assert [r[0] for r in clubs_rows[1:]] == ["SCCP", "AVA"]
    # club without players contributes no row, but still exists in clubs.csv
    assert len(players_rows) == 2
    assert players_rows[1][0] == "SCCP"

  def test_malformed_json_line_is_discarded_without_aborting(self, tmp_path):
    jsonl = "\n".join([
      '{"club_id":"SCCP","name":"Corinthians","championship":"SERIE A",invalid}',
      '{"club_id":"AVA","name":"Avaí","championship":"SERIE B","players":[]}',
    ])
    stats, clubs_rows, players_rows = _run(tmp_path, jsonl)

    assert stats["discarded"] == 1
    assert stats["clubs_written"] == 1
    assert [r[0] for r in clubs_rows[1:]] == ["AVA"]

  def test_blank_lines_are_skipped(self, tmp_path):
    jsonl = '{"club_id":"AVA","name":"Avaí","championship":"SERIE B","players":[]}\n\n\n'
    stats, clubs_rows, players_rows = _run(tmp_path, jsonl)

    assert stats["lines_read"] == 1
    assert stats["clubs_written"] == 1

  def test_comma_in_field_is_rfc4180_escaped(self, tmp_path):
    jsonl = '{"club_id":"CRU","name":"Cruzeiro","championship":"SERIE A","president":"Pedro Lourenço, Filho","players":[]}'
    _, clubs_rows, _ = _run(tmp_path, jsonl)

    # csv.reader já desfaz o escaping RFC 4180: a vírgula precisa voltar
    # como parte de um único campo, não quebrar a linha em duas colunas.
    president_column = 8
    assert clubs_rows[1][president_column] == "Pedro Lourenço, Filho"

  def test_quotes_and_embedded_newline_are_rfc4180_escaped(self, tmp_path):
    raw_name = 'Clube com "Aspas" e\nquebra de linha'
    data = {"club_id": "X1", "name": raw_name, "championship": "SERIE A", "players": []}
    jsonl = json.dumps(data, ensure_ascii=False)
    _, clubs_rows, _ = _run(tmp_path, jsonl)

    name_column = 1
    assert clubs_rows[1][name_column] == raw_name

  def test_club_missing_optional_fields_yields_empty_columns(self, tmp_path):
    jsonl = '{"club_id":"X1","championship":"SERIE A","players":[]}'
    _, clubs_rows, _ = _run(tmp_path, jsonl)

    # todas as colunas exceto "Id do Clube" e "Campeonato" ficam vazias
    assert clubs_rows[1] == ["X1", "", "SERIE A", "", "", "", "", "", "", "", ""]

  def test_player_missing_optional_fields_yields_empty_columns(self, tmp_path):
    jsonl = '{"club_id":"X1","championship":"SERIE A","players":[{"player_id":"X1-1"}]}'
    _, _, players_rows = _run(tmp_path, jsonl)

    assert players_rows[1] == ["X1", "X1-1", "", "", "", "", "", ""]
