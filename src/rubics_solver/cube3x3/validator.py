from ..core import PuzzleValidator,ParityError,InvalidStateError
from state import Cube3x3

class Cube3x3Validator(PuzzleValidator):
    @staticmethod
    def _find_diff(a,r):
        maxSwaps = 0
        for i in range(len(a)):
            if a[i] != r[i]:
                maxSwaps+=1

        return maxSwaps

    def _run_validation(self, state:Cube3x3) -> bool:
        if set(state.cp) != set(range(8)):
            raise InvalidStateError()
        if set(state.ep) != set(range(12)):
            raise InvalidStateError()

        if sum(state.co)%3 != 0:
            raise ParityError()
        if sum(state.eo)%2 !=0:
            raise ParityError()

        if (self._find_diff(state.cp ,range(8)) + self._find_diff(state.ep, range(12))) % 2 !=0:
            raise ParityError()

        return True 