from dataclasses import dataclass

@dataclass
class Club:
  club_id: str
  name: str
  championship: str
  founding_date: str
  city: str
  state: str
  country: str
  stadium: str
  president: str
  nickname: str
  colors: str

  CSV_HEADER = [
    "Id do Clube", "Nome", "Campeonato", "Data de Fundação",
    "Cidade", "Estado", "País", "Estádio", "Presidente",
    "Apelido", "Cores",
  ]

  def to_row(self) -> list[str]:
    return [
      self.club_id, self.name, self.championship, self.founding_date,
      self.city, self.state, self.country, self.stadium,
      self.president, self.nickname, self.colors,
    ]

@dataclass
class Player:
  club_id: str
  player_id: str
  name: str
  age: str
  goals: str
  debut_date: str
  position: str
  shirt_number: str

  CSV_HEADER = [
    "Id do Clube", "Id do Jogador", "Nome", "Idade", "Gols",
    "Data de Estreia", "Posição", "Número da Camisa",
  ]

  def to_row(self) -> list[str]:
    return [
      self.club_id, self.player_id, self.name, self.age,
      self.goals, self.debut_date, self.position, self.shirt_number,
    ]