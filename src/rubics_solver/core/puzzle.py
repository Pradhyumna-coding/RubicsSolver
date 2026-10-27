from abc import ABC, abstractmethod 

class Puzzle(ABC):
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

    @abstractmethod
    def from_facelets(self, facelet_array):
        pass


class UniformPuzzle(Puzzle):
    pass

class LockerPuzzle(Puzzle):
    pass