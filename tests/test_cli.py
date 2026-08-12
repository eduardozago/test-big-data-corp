import csv
import subprocess
import sys


def _run_cli(output_dir, input_path="data/sample_clubes.jsonl"):
  return subprocess.run(
    [sys.executable, "run.py", input_path, "--output-dir", str(output_dir)],
    capture_output=True,
    text=True,
    check=True,
  )


class TestCli:
  def test_generates_both_csvs_with_exact_expected_headers(self, tmp_path):
    _run_cli(tmp_path)

    with open(tmp_path / "clubs.csv", encoding="utf-8", newline="") as f:
      clubs_header = next(csv.reader(f))
    with open(tmp_path / "players.csv", encoding="utf-8", newline="") as f:
      players_header = next(csv.reader(f))

    assert clubs_header == [
      "Id do Clube", "Nome", "Campeonato", "Data de Fundação", "Cidade",
      "Estado", "País", "Estádio", "Presidente", "Apelido", "Cores",
    ]
    assert players_header == [
      "Id do Clube", "Id do Jogador", "Nome", "Idade", "Gols",
      "Data de Estreia", "Posição", "Número da Camisa",
    ]

  def test_only_serie_a_and_b_clubs_are_written(self, tmp_path):
    _run_cli(tmp_path)

    with open(tmp_path / "clubs.csv", encoding="utf-8", newline="") as f:
      club_ids = [row[0] for row in csv.reader(f)][1:]

    # NAC ("SEM CAMPEONATO") não pode aparecer; os demais 5 clubes sim.
    assert club_ids == ["SCCP", "SEP", "SFC", "CRU", "AVA"]
    assert "NAC" not in club_ids

  def test_club_without_players_has_no_rows_in_players_csv(self, tmp_path):
    _run_cli(tmp_path)

    with open(tmp_path / "players.csv", encoding="utf-8", newline="") as f:
      player_club_ids = {row[0] for row in csv.reader(f)}

    # AVA está em clubs.csv mas não tem jogadores.
    assert "AVA" not in player_club_ids

  def test_prints_summary_stats(self, tmp_path):
    result = _run_cli(tmp_path)

    assert "Lines read: 6" in result.stdout
    assert "Clubs written: 5" in result.stdout
    assert "Players written: 8" in result.stdout
    assert "Lines discarded (invalid JSON): 0" in result.stdout
