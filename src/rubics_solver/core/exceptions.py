class InvalidStateError(Exception):
    """
    Invalid puzzle state where it is obvious that the puzzle cannot be in the given state
    """
    def __init__(self, *args):
        super().__init__(*args)
    def __str__(self):
        return f"Invalid Puzzle State"

class IllegalMoveError(Exception):
    """
    Illegeal Move Request which might be due to entering a move that does not exist 
    or trying to execute a move that cannot be executed due to geometric or other constraints
    """

    def __init__(self, puzzle, errorType, errorMessage ):
        super().__init__()
        self.errorType = errorType
        self.errorMessage = errorMessage

    def __str__(self):
        return f"{self.errorType} : {self.errorMessage}"

class ParityError(Exception):
    """
    Parity Error when the puzzle looks valid with resepct to number of pieces but cannot be solved
    """

    def __init__(self, *args):
        super().__init__(*args)

    def __str__(self):
        return f"Unsolvable Puzzle State for Puzzle"