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
    letter : Cube3x3Letter
    is_inverse:bool = False
    is_double:bool = False

    @property
    def notation(self):
        return f"{self.letter.value}{2 if self.is_double else "'" if self.is_inverse else ""}"

    @classmethod
    def from_notation(cls,s:str) -> Self:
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
    @staticmethod
    def reflect(move:Cube3x3Move):
        if move.letter in [Cube3x3Letter.L,Cube3x3Letter.R]:
            return replace(move, letter=Cube3x3Letter.L if move.letter==Cube3x3Letter.R else Cube3x3Letter.R)
        return replace(move, is_inverse = not move.is_inverse)

    @staticmethod
    def rotateRight(move:Union[Cube3x3Move, Algorithm], times=1):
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
    