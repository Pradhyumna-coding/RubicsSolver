from typing import Any
from abc import abstractmethod
from ..core import Visualizer

class TextVisualizer(Visualizer):
    """
    Abstract Class for displaying state of a cube in ASCII characters
    """

    @abstractmethod
    def render(self) -> str:
        pass

    def show(self):
        print(self.render(), end="")
