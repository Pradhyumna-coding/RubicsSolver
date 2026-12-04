from ..core import PuzzleValidator,ParityError,InvalidStateError
from .state import Cube3x3

class Cube3x3Validator(PuzzleValidator):
    """Validator for 3x3 Rubics Cube"""

    @staticmethod
    def _find_diff(a,r):
        maxSwaps = 0
        for i in range(len(a)):
            if a[i] != r[i]:
                maxSwaps+=1

        return maxSwaps

    def _run_validation(self, state:Cube3x3) -> bool:
        """Validates the cube and gives error if invalid

        This is called by validate() defined in parent PuzzleValidator class
        
        Attributes:
            state : Cube state given
        
        Returns:
            Boolean if given cube is valid else raises required error

        Raises:
            InvalidStateError : If the puzzle cannot be in the given state 
            ParityError : If the puzzle is not solvable.
        """

        # Check if all edges and corners exist
        if set(state.cp) != set(range(8)):
            raise InvalidStateError()
        if set(state.ep) != set(range(12)):
            raise InvalidStateError()

        # Check for solvability by making sure the orientations for edges and corners are solvable seperately
        if sum(state.co)%3 != 0:
            raise ParityError()
        if sum(state.eo)%2 !=0:
            raise ParityError()

        # Check for solvability by making sure the orientations for edges and corners are solvable together
        if (self._find_diff(state.cp ,range(8)) + self._find_diff(state.ep, range(12))) % 2 !=0:
            raise ParityError()

        return True 