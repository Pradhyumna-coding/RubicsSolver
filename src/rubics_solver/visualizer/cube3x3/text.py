from typing import Any

from ..TextVisualizer import TextVisualizer

class Cube3x3TextVisualizer(TextVisualizer):
    """
    Text Displayer class of 3x3 Rubics cube

    Displays the cube as 
        +---+
        | U |
    +---+---+---+---+
    | L | F | R | B |
    +---+---+---+---+
        | D |
        +---+
    """

    def render(self) -> str:
        """
        Returns String representing the 3x3 Cube state as
            +---+
            | U |
        +---+---+---+---+
        | L | F | R | B |
        +---+---+---+---+
            | D |
            +---+

        Returns:
            String representation
        """

        facelets = self.puzzle.to_facelets()

        representation = []

        # Represent U
        for i in range(3):
            representation += " "*3
            for j in range(3):
                representation.append(facelets[i+3*j].value)
            representation.append("\n")

        # Represent L F R B
        for row in range(3):
            for faceIndex in [4, 2, 1, 5]:
                for column in range(3):
                    representation.append(facelets[faceIndex*9 + row*3 + column].value)

            representation.append("\n")

        # Represent D
        for i in range(3):
            representation += " "*3
            for j in range(3):
                representation.append(facelets[36 + i+3*j].value)
            representation.append("\n")

        return "".join(representation)

    def render_face(self,index):
        """
        Return the string representation of the index th face of the 3x3 Cube

        Attributes:
            index : The face index to be rendered

        Returns:
            String representation
        """

        face = self.puzzle.get_face(index)

        representation = []

        for i in range(3):
            for j in range(3):
                representation.append(face[i*3+j].value)
            representation.append("\n")

        return "".join(representation)

    def show_face(self, index):
        """
        Displays the index th face of the cube

        Attributes:
            index : The face index to be displayed
        """

        print(self.render_face(index),end="")

