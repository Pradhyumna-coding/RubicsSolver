from ..core import UniformPuzzle, Algorithm
from .moves import *
from typing import Union
from ..util import Color, getRoi, replaceRoi

class Cube3x3(UniformPuzzle):
    """State representation of a 3x3 Rubics Cube
    
    Attributes:
        colorSeq : list of colors of the cube following the face order U->R->F->D->L->B which corresponds to colors W->B->R->Y->G->O
        cornerSlotMap : dictionary of face mapping to its corner slots in clockwise rotation
        edgeSlotMap : dictionary of face mapping to its edge slots in clockwise rotation
        corners : List of color combinations of i th corner with the colors written in clockise orientation starting with Color.WHITE or Color.YELLOW
        edges : List of color combinations of i th edges
    """

    # U->R->F->D->L->B => W->B->R->Y->G->O
    colorSeq = [Color.WHITE, Color.BLUE, Color.RED, Color.YELLOW, Color.GREEN, Color.ORANGE]

    # the specific seq is chosen so both permutation and orientation can happen properly and rendering works
    # as permutations requires them to be clockwise for the respective face 
    # and rendering requires the given starting points
    cornerSlotMap = {
        Cube3x3Letter.U : [3,2,1,0],
        Cube3x3Letter.R : [1,2,6,5],
        Cube3x3Letter.F : [0,1,5,4],
        Cube3x3Letter.D : [4,5,6,7],
        Cube3x3Letter.L : [3,0,4,7],
        Cube3x3Letter.B : [2,3,7,6],
    }
    edgeSlotMap = {
        Cube3x3Letter.U : [2,1,0,3],
        Cube3x3Letter.R : [1,9,5,8],
        Cube3x3Letter.F : [0,8,4,11],
        Cube3x3Letter.D : [4,5,6,7],
        Cube3x3Letter.L : [3,11,7,10],
        Cube3x3Letter.B : [2,10,6,9],
    }

    # TODO: Make the corners order clockwise instead of anticlockwise

    # List of ith corner's color combiantion with the colors written in clockise orientation starting with Color.WHITE or Color.YELLOW
    corners = [
        (Color.WHITE, Color.RED, Color.GREEN), #0
        (Color.WHITE, Color.BLUE, Color.RED),
        (Color.WHITE, Color.ORANGE, Color.BLUE),
        (Color.WHITE, Color.GREEN, Color.ORANGE), #3
        (Color.YELLOW, Color.GREEN, Color.RED), #4
        (Color.YELLOW, Color.RED, Color.BLUE),
        (Color.YELLOW, Color.BLUE, Color.ORANGE),
        (Color.YELLOW, Color.ORANGE, Color.GREEN), #7
    ]
    # List of ith edges's color combiantion with colors starting from Color.WHITE or Color.YELLOW or clockwise convention of R->B->O->G
    edges = [
        (Color.WHITE,Color.RED), #0
        (Color.WHITE,Color.BLUE),
        (Color.WHITE,Color.ORANGE),
        (Color.WHITE,Color.GREEN), #3
        (Color.YELLOW,Color.RED), #4
        (Color.YELLOW,Color.BLUE),
        (Color.YELLOW,Color.ORANGE),
        (Color.YELLOW,Color.GREEN), #7
        (Color.RED,Color.BLUE), #8
        (Color.ORANGE,Color.BLUE),
        (Color.ORANGE,Color.GREEN),
        (Color.RED,Color.GREEN), #11
    ]

    def __init__(self, cp=tuple(range(8)), ep=tuple(range(12)), co=(0,)*8, eo=(0,)*12):
        self.cp = cp
        self.ep = ep
        self.co = co
        self.eo = eo

    def copy(self):
        return Cube3x3(self.cp, self.ep, self.co, self.eo)

    @property
    def name(self):
        return "3x3 Rubics Cube"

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

        

        cornerMask = self.cornerSlotMap[move.letter]
        edgeMask = self.edgeSlotMap[move.letter]

        rotation = 1
        if move.is_double:
            rotation = 2
        elif move.is_inverse:
            rotation = -1

        # Rotating the corner positions
        cornerRoi = getRoi(self.cp, cornerMask)
        self.cp = tuple(replaceRoi(self.cp, cornerMask, Cube3x3._rotate(cornerRoi, rotation)))
        # Rotating the edge positions
        edgeRoi = getRoi(self.ep, edgeMask)
        self.ep = tuple(replaceRoi(self.ep, edgeMask, Cube3x3._rotate(edgeRoi, rotation)))

        # Orientation of corner
        if move.letter not in [Cube3x3Letter.U, Cube3x3Letter.D]:
            cornerOrientationRoi = getRoi(self.co, cornerRoi)
            self.co = tuple(
                replaceRoi(
                    self.co, 
                    cornerRoi,
                    Cube3x3._changeCornerOrientation(cornerOrientationRoi, rotation)
                )
            )
        # Orientation of Edges
        if move.letter in [Cube3x3Letter.F, Cube3x3Letter.B]:
            edgeOrientationRoi = getRoi(self.eo, edgeRoi)
            self.eo = tuple(
                replaceRoi(
                    self.eo,
                    edgeRoi,
                    Cube3x3._changeEdgeOrientation(edgeOrientationRoi, rotation)
                )
            )
        
    def get_legal_moves(self):
        return [Cube3x3Move(letter) for letter in Cube3x3Letter] + [Cube3x3Move(letter,is_inverse=True) for letter in Cube3x3Letter]

    def is_solved(self):
        return self.cp==tuple(range(8)) and self.ep==tuple(range(8))  and self.co==(0,)*8 and self.eo==(0,)*12

    @classmethod
    def from_facelets(cls, facelet_array):
        # TODO : Finish this function
        pass

    def get_face(self,index:int) -> list:
        """
        Returns a list of 9 colors indicating the color at the given face index with same convection of U->R->F->D->L->B for index.

        Attributes:
            index : Index of the face starting with 0

        Returns:
            Returns a list of 9 colors for the face
        
        Raises:
            AssertionError : If the index passed is not between 0 and 5
        """
        assert 0 <= index <= 5, "Face index should be between 0 and 5 for 3x3 Rubics Cube"

        face = [self.colorSeq[index]] * 9

        # Get the slots for this face and the corners or edges at corresponding slots
        cornerSlots = list(self.cornerSlotMap.values())[index]
        edgeSlots = list(self.edgeSlotMap.values())[index]
        corners = getRoi(self.cp, cornerSlots)
        edges = getRoi(self.ep, edgeSlots)

        # Get the orientation of the corners and edges
        cornerOrientations = getRoi(self.co ,corners)
        edgesOrientations = getRoi(self.eo, edges)

        for i in range(9):
            if i==4: # The face center is created on initialization so leave it
                continue
            if i%2==0: # The side is on a corner
                # Corner Index within corners which is a number representing the corner
                cornerIndex = i//2 if i<=2 else (i//2 - 1)
                corner = self.corners[corners[cornerIndex]]
                face[i] = corner[(-cornerOrientations[cornerIndex] + index%3)%3]
            else:
                # Edge Index within corners
                edgeIndex = (i-1)//2
                edge = self.edges[edges[edgeIndex]]
                face[i] = edge[(edgesOrientations[edgeIndex] + index%3)%2]

        return face


    def to_facelets(self) -> list:
        """
        Returns a list of 54 colors indicating the color at each face
        Each 9 letter sequence is one face of the cube.
        The order of faces is U->R->F->D->L->B 
        which according to the convection of this library is W->B->R->Y->G->O

        Returns:
            List of 54 colors
        """

        cube = []
        for i in range(6):
            cube += self.get_face(i)

        return cube