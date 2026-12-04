from enum import Enum
from typing import Self
from ..core import PuzzleMove, Algorithm
from dataclasses import dataclass, replace
from typing import Union, Self


class Cube3x3Letter(Enum):
    U = "U"
    D = "D"
    R = "R"
    L = 'L'
    F = 'F'
    B = 'B'

@dataclass(frozen=True)
class Cube3x3Move(PuzzleMove):
    """Dataclass to represent a move on a 3x3 Cube
    
    Attributes:
        letter : Cube3x3Letter to represent the rotation
        is_inverse : Boolean if the move has to be inverted with resepect to letter
        is_double : Boolean if letter has to be applied twice
    """

    letter : Cube3x3Letter
    is_inverse:bool = False
    is_double:bool = False

    @property
    def notation(self):
        """Notation of the Move
        
        Returns:
            String with first character as the letter of the move followed by 2 if the move is applied twice or ' if  move has to be inverted"""
        return f"{self.letter.value}{2 if self.is_double else "'" if self.is_inverse else ""}"

    @classmethod
    def from_notation(cls,s:str) -> Self:
        """Constructor of Cube3x3Move from given string notation
        
        Attributes:
            s : String Notation of the move
            
        Returns: 
            Cube3x3Move instance parsing the given string
            
        Raises:
            AssertionError: In any case where the given notation is invalid
        """

        s=s.upper()

        assert 1<=len(s)<=2, "Length of notation must be within 2 characters"
        assert s[0] in Cube3x3Letter.__members__, "Invalid Move Notation"
        
        if len(s) == 1:
            return cls(letter=Cube3x3Letter(s))
        else:
            assert s[1] in ['2', "'"]
            if s[1] == '2':
                return cls(letter=Cube3x3Letter(s[0]), is_double=True)
            else:
                return cls(letter=Cube3x3Letter(s[0]), is_inverse=True)

    def invert(self):
        if self.is_double:
            return self
        return replace(self, is_inverse = not self.is_inverse)

class Cube3x3PerspectiveTransfomer:
    """Transformer class that is used to transform/rotate given move or Algorithm"""

    @staticmethod
    def reflect(move:Union[Cube3x3Move, Algorithm]):
        """Reflect given move or Algorithm

        Attributes:
            move : The Cube3x3Move move or Algorithm with Cube3x3Move moves

        Returns:
            New Reflected instance of cube3x3Move or reflected Algorithm
        """

        if isinstance(move, Algorithm): # Apply the reflection for each move a algorithm and return it
            move.moves = [Cube3x3PerspectiveTransfomer.reflect(_move,) for _move in move.moves]
            return move

        # We need to reflect only R and L, others we only need inversion of rotation
        if move.letter in [Cube3x3Letter.L,Cube3x3Letter.R]: 
            return replace(move, letter=Cube3x3Letter.L if move.letter==Cube3x3Letter.R else Cube3x3Letter.R)
        return replace(move, is_inverse = not move.is_inverse)

    @staticmethod
    def rotateRight(move:Union[Cube3x3Move, Algorithm], times=1):
        """Rotate given move or Algorithm right given number of times
        
        Attributes:
            move : The Cube3x3Move move or Algorithm with Cube3x3Move moves

        Returns:
            New Rotated instance of cube3x3Move or Rotated Algorithm
        """

        if isinstance(move, Algorithm):
            move.moves = [Cube3x3PerspectiveTransfomer.rotateRight(_move, times) for _move in move.moves]
            return move
        
        tranformation_map = {
            Cube3x3Letter.U : Cube3x3Letter.U,
            Cube3x3Letter.D : Cube3x3Letter.D,
            Cube3x3Letter.R : Cube3x3Letter.B,
            Cube3x3Letter.L: Cube3x3Letter.F,
            Cube3x3Letter.F: Cube3x3Letter.R,
            Cube3x3Letter.B: Cube3x3Letter.L
        }
        if times%4 == 0:
            return move

        return Cube3x3PerspectiveTransfomer.rotateRight(replace(move, letter = tranformation_map[move.letter]), times-1)

    @staticmethod
    def rotateUp(move:Union[Cube3x3Move,Algorithm], times=1):
        """Rotate given move or Algorithm up given number of times
                
        Attributes:
            move : The Cube3x3Move move or Algorithm with Cube3x3Move moves

        Returns:
            New Rotated instance of cube3x3Move or Rotated Algorithm
        """

        if isinstance(move, Algorithm):
            move.moves = [Cube3x3PerspectiveTransfomer.rotateUp(_move, times) for _move in move.moves]
            return move

        tranformation_map = {
            Cube3x3Letter.U : Cube3x3Letter.B,
            Cube3x3Letter.D : Cube3x3Letter.F,
            Cube3x3Letter.R : Cube3x3Letter.R,
            Cube3x3Letter.L: Cube3x3Letter.L,
            Cube3x3Letter.F: Cube3x3Letter.U,
            Cube3x3Letter.B: Cube3x3Letter.D
        }
        if times%4 == 0:
            return move

        return Cube3x3PerspectiveTransfomer.rotateUp(replace(move, letter = tranformation_map[move.letter]), times-1)

    @staticmethod
    def rotateClockwise(move:Union[Cube3x3Move, Algorithm], times=1):
        """Rotate given move or Algorithm Clockiwse when viewed from Front given number of times
                
        Attributes:
            move : The Cube3x3Move move or Algorithm with Cube3x3Move moves

        Returns:
            New Rotated instance of cube3x3Move or Rotated Algorithm
        """
        if isinstance(move, Algorithm):
            move.moves = [Cube3x3PerspectiveTransfomer.rotateClockwise(_move, times) for _move in move.moves]
            return move

        tranformation_map = {
            Cube3x3Letter.U : Cube3x3Letter.R,
            Cube3x3Letter.D : Cube3x3Letter.L,
            Cube3x3Letter.R : Cube3x3Letter.D,
            Cube3x3Letter.L: Cube3x3Letter.U,
            Cube3x3Letter.F: Cube3x3Letter.F,
            Cube3x3Letter.B: Cube3x3Letter.B
        }
        if times%4 == 0:
            return move

        return Cube3x3PerspectiveTransfomer.rotateClockwise(replace(move, letter = tranformation_map[move.letter]), times-1)
    