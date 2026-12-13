from dataclasses import dataclass

@dataclass
class Magazzino:
    id: int
    nome: str
    citta: str
    superficie: int
    capienza: int
    attivo: int

    def __str__(self):
        return f"{self.nome}, {self.citta}, ({self.id})"

    def __hash__(self) -> int:
        return hash(self.nome)