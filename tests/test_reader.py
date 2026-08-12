import inspect

from src.reader import read_jsonl


class TestReadJsonl:
  def test_returns_a_generator_not_a_list(self):
    # Garante que a leitura é preguiçosa (streaming): o arquivo não pode
    # ser materializado inteiro em memória antes de começar a processar.
    assert inspect.isgenerator(read_jsonl("data/sample_clubes.jsonl"))

  def test_yields_line_number_and_stripped_content(self, tmp_path):
    path = tmp_path / "input.jsonl"
    path.write_text('  {"a": 1}  \n\n{"b": 2}\n', encoding="utf-8")

    lines = list(read_jsonl(str(path)))

    assert lines == [(1, '{"a": 1}'), (3, '{"b": 2}')]

  def test_blank_lines_do_not_consume_a_record_slot(self, tmp_path):
    path = tmp_path / "input.jsonl"
    path.write_text("\n\n\n", encoding="utf-8")

    assert list(read_jsonl(str(path))) == []
