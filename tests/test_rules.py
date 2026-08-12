from src import rules


class TestFormatDate:
  def test_valid_date_passes_through(self):
    assert rules.format_date("2024-01-18") == "2024-01-18"

  def test_invalid_format_returns_empty(self):
    assert rules.format_date("18/01/2024") == ""

  def test_impossible_calendar_date_returns_empty(self):
    assert rules.format_date("2024-02-30") == ""

  def test_non_string_returns_empty(self):
    assert rules.format_date(None) == ""
    assert rules.format_date(20240118) == ""

  def test_empty_string_returns_empty(self):
    assert rules.format_date("") == ""


class TestJoinColors:
  def test_joins_with_pipe(self):
    assert rules.join_colors(["preto", "branco"]) == "preto|branco"

  def test_empty_list_returns_empty(self):
    assert rules.join_colors([]) == ""

  def test_absent_or_none_returns_empty(self):
    assert rules.join_colors(None) == ""

  def test_non_list_returns_empty(self):
    assert rules.join_colors("preto") == ""

  def test_non_string_items_are_stringified(self):
    assert rules.join_colors(["preto", 1]) == "preto|1"


class TestIsTargetChampionship:
  def test_accepts_serie_a_and_b(self):
    assert rules.is_target_championship("SERIE A") is True
    assert rules.is_target_championship("SERIE B") is True

  def test_rejects_other_championships(self):
    assert rules.is_target_championship("SEM CAMPEONATO") is False

  def test_case_insensitive(self):
    assert rules.is_target_championship("serie a") is True

  def test_accepts_accented_variant(self):
    assert rules.is_target_championship("Série A") is True
    assert rules.is_target_championship("Série B") is True

  def test_trims_surrounding_whitespace(self):
    assert rules.is_target_championship("  Serie A  ") is True

  def test_non_string_returns_false(self):
    assert rules.is_target_championship(None) is False
    assert rules.is_target_championship(123) is False


class TestSafeStr:
  def test_none_returns_empty(self):
    assert rules.safe_str(None) == ""

  def test_stringifies_non_string_values(self):
    assert rules.safe_str(26) == "26"

  def test_string_passes_through(self):
    assert rules.safe_str("Timão") == "Timão"
