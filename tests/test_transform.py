from src.transform import build_club, build_players


CLUB_DATA = {
  "club_id": "SCCP",
  "name": "Sport Club Corinthians Paulista",
  "championship": "SERIE A",
  "founding_date": "1910-09-01",
  "city": "São Paulo",
  "state": "SP",
  "country": "Brasil",
  "stadium": "Neo Química Arena",
  "president": "Augusto Melo",
  "nickname": "Timão",
  "colors": ["preto", "branco"],
  "titles": 30,
  "players": [
    {
      "player_id": "SCCP-10",
      "name": "Rodrigo Garro",
      "age": 26,
      "goals": 8,
      "debut_date": "2024-01-18",
      "position": "Meia",
      "shirt_number": 10,
      "nationality": "Argentina",
      "market_value": 12000000,
    }
  ],
}


class TestBuildClub:
  def test_maps_fields_and_extra_json_keys_are_ignored(self):
    club = build_club(CLUB_DATA)
    assert club.club_id == "SCCP"
    assert club.colors == "preto|branco"
    assert club.founding_date == "1910-09-01"
    assert not hasattr(club, "titles")

  def test_filters_out_non_target_championship(self):
    data = {**CLUB_DATA, "championship": "SEM CAMPEONATO"}
    assert build_club(data) is None

  def test_missing_club_id_is_discarded(self):
    data = {**CLUB_DATA}
    del data["club_id"]
    assert build_club(data) is None

  def test_null_nickname_becomes_empty_string(self):
    data = {**CLUB_DATA, "nickname": None}
    assert build_club(data).nickname == ""

  def test_invalid_founding_date_becomes_empty_but_club_survives(self):
    data = {**CLUB_DATA, "founding_date": "not-a-date"}
    club = build_club(data)
    assert club is not None
    assert club.founding_date == ""


class TestBuildPlayers:
  def test_builds_one_row_per_player(self):
    players = build_players("SCCP", CLUB_DATA["players"])
    assert len(players) == 1
    assert players[0].club_id == "SCCP"
    assert players[0].player_id == "SCCP-10"
    assert players[0].age == "26"

  def test_club_without_players_key_yields_empty_list(self):
    assert build_players("AVA", None) == []

  def test_empty_players_list_yields_empty_list(self):
    assert build_players("AVA", []) == []

  def test_players_not_a_list_is_ignored(self):
    assert build_players("SCCP", "not-a-list") == []

  def test_player_without_player_id_is_skipped(self):
    raw = [{"name": "Sem ID"}, {"player_id": "SCCP-9", "name": "Yuri Alberto"}]
    players = build_players("SCCP", raw)
    assert len(players) == 1
    assert players[0].player_id == "SCCP-9"

  def test_non_dict_player_entry_is_skipped(self):
    raw = ["not-a-dict", {"player_id": "SCCP-9", "name": "Yuri Alberto"}]
    players = build_players("SCCP", raw)
    assert len(players) == 1
