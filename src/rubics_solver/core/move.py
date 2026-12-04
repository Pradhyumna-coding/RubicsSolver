from dataclasses import dataclass
from abc import ABC, abstractmethod
from typing import Self, Union

@dataclass(frozen=True)
class PuzzleMove(ABC):
    """
    Abstract Class for moves of a puzzle
    """

    @property
    @abstractmethod
    def notation(self) -> str:
        pass

    @classmethod
    @abstractmethod
    def from_notation(cls, s:str) -> Self: # Read about this
        pass

class Algorithm:
    """
    Class to store a sequence of moves

    Attributes:
        moves : Stores the sequence of moves of the algorithm
    """

    def __init__(self, moves : list) -> None:
        self.moves = moves

    def notation(self):
        """
        Returns:
            Sequence of string notation of all moves in a sequence continuously
        """
        return "".join([m.notation for m in self.moves])