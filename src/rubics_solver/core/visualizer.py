from abc import abstractmethod, ABC
from typing import Any
from .puzzle import Puzzle

class Visualizer(ABC):
    """Abstract Class for Visualing Puzzle in different ways"""
    def __init__(self, puzzle : Puzzle):
        self.puzzle = puzzle

    @abstractmethod
    def render(self) -> Any:
        pass

    @abstractmethod
    def show(self):
        pass

    def _repr_html_(self) -> str:
        return str(self.render())

    