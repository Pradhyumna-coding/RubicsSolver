from dataclasses import dataclass
from abc import ABC, abstractmethod
from typing import Self, Union

@dataclass(frozen=True)
class PuzzleMove(ABC):

    @property
    @abstractmethod
    def notation(self) -> str:
        pass

    @classmethod
    @abstractmethod
    def from_notation(cls, s:str) -> Self: # Read about this
        pass

class Algorithm:

    def __init__(self, moves : list) -> None:
        self.moves = moves

    def notation(self):
        return "".join([m.notation for m in self.moves])