from ..core import UniformPuzzle, Algorithm
from moves import *
from typing import Union

class Cube3x3(UniformPuzzle):

    def __init__(self, cp=tuple(range(8)), ep=tuple(range(12)), co=(0,)*8, eo=(0,)*12):
        self.cp = cp
        self.ep = ep
        self.co = co
        self.eo = eo

    @property
    def name(self):
        return "3x3 Rubics Cube"

    # General Methods for managing rotation and permutation
    @staticmethod
    def _getRoi(l, mask):
        return [l[i] for i in mask]   
    @staticmethod
    def _replaceRoi(l, mask, newRoi):
        l=list(l)
        for i,listIndex in enumerate(mask):
            l[listIndex] = newRoi[i]

        return l

    # Functions for edge and corner permutation rotation
    @staticmethod
    def _rotate(l, times=1):
        times = times%4
        return [l[(i+times)%len(l)] for i in range(len(l))]

    #Functions for edge and corner orientation changing
    @staticmethod
    def _changeCornerOrientation(l, times=1):
        l=list(l)
        if times%2==0:
            return l
        for i in range(4):
            change = 1
            if i%2==1:
                change=2

            l[i] = (l[i] + change)%3

        return l
    @staticmethod
    def _changeEdgeOrientation(l, times=1):
        l = list(l)
        if times%2==0:
            return l
        for i in range(4):
            l[i] = (l[i] + 1)%2

        return l
    

    def apply_move(self, move:Union[Cube3x3Move, Algorithm]):
        if isinstance(move, Algorithm):
            for _move in move.moves:
                self.apply_move(_move)

            return

        cornerMaskMap = {
            Cube3x3Letter.U : [3,2,1,0], # the specific seq is chosen so both permutation and orientation can happen properly
            Cube3x3Letter.D : [4,5,6,7],
            Cube3x3Letter.F : [0,1,5,4],
            Cube3x3Letter.B : [2,3,7,6],
            Cube3x3Letter.R : [1,2,6,5],
            Cube3x3Letter.L : [3,0,4,7]
        }
        edgeMaskMap = {
            Cube3x3Letter.U : [0,3,2,1],
            Cube3x3Letter.D : [4,5,6,7],
            Cube3x3Letter.F : [0,8,4,11],
            Cube3x3Letter.B : [10,6,9,2],
            Cube3x3Letter.R : [1,9,5,8],
            Cube3x3Letter.L : [3,11,7,10]
        }

        cornerMask = cornerMaskMap[move.letter]
        edgeMask = edgeMaskMap[move.letter]

        rotation = 1
        if move.is_double:
            rotation = 2
        elif move.is_inverse:
            rotation = -1

        # Rotating the corner positions
        cornerRoi = Cube3x3._getRoi(self.cp, cornerMask)
        self.cp = tuple(Cube3x3._replaceRoi(self.cp, cornerMask, Cube3x3._rotate(cornerRoi, rotation)))
        # Rotating the edge positions
        edgeRoi = Cube3x3._getRoi(self.ep, edgeMask)
        self.ep = tuple(Cube3x3._replaceRoi(self.ep, edgeMask, Cube3x3._rotate(edgeRoi, rotation)))

        # Orientation of corner
        if move.letter not in [Cube3x3Letter.U, Cube3x3Letter.D]:
            cornerOrientationRoi = Cube3x3._getRoi(self.co, cornerRoi)
            self.co = tuple(
                Cube3x3._replaceRoi(
                    self.co, 
                    cornerRoi,
                    Cube3x3._changeCornerOrientation(cornerOrientationRoi, rotation)
                )
            )
        # Orientation of Edges
        if move.letter in [Cube3x3Letter.F, Cube3x3Letter.B]:
            edgeOrientationRoi = Cube3x3._getRoi(self.eo, edgeRoi)
            self.eo = tuple(
                Cube3x3._replaceRoi(
                    self.eo,
                    edgeRoi,
                    Cube3x3._changeEdgeOrientation(edgeOrientationRoi, rotation)
                )
            )
        
    def get_legal_moves(self):
        return [Cube3x3Move(letter) for letter in Cube3x3Letter] + [Cube3x3Move(letter,is_inverse=True) for letter in Cube3x3Letter]

    def is_solved(self):
        return self.cp==tuple(range(8)) and self.ep==tuple(range(8))  and self.co==(0,)*8 and self.eo==(0,)*12
    
    def from_facelets(self, facelet_array):
        # TODO : Finish this function
        pass
    