from abc import ABC, abstractmethod 

class Puzzle(ABC):
    """
    Abstract Class for puzzles        
    """

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def apply_move(self, move):
        pass

    @abstractmethod
    def get_legal_moves(self) -> list:
        pass

    @abstractmethod
    def is_solved(self) -> bool:
        pass

    @classmethod
    @abstractmethod
    def from_facelets(cls, facelet_array):
        """New class object from facelet array given
        
        Attributes:
            facelet_array : list of Color
        """
        pass

    @abstractmethod
    def to_facelets(self) -> list:
        """Facelet List of Color"""
        pass


class UniformPuzzle(Puzzle):
    pass

class LockerPuzzle(Puzzle):
    pass