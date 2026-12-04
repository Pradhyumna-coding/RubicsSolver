from abc import ABC, abstractmethod 


class PuzzleValidator(ABC):
    """Abstract Class for Validating a Puzzle
    
    Attributes:
        _is_valid : Boolean to store if given state is valid
        _error : Stores the error after running validation if state is invalid, stores None if it is valid
    """

    _is_valid = False
    _error = None

    def __init__(self):
        self.state = None

    @property
    @abstractmethod
    def is_valid(self):
        return self._is_valid
    
    @property
    @abstractmethod
    def error(self):
        return self._error

    def validate(self, state) -> bool:
        """Validates given state, stores it and if it is valid along with any error if any

        Validates the given state using _run_validation implemented in child.
        If given state is invalid it also stores the error else stores None
        
        Attributes:
            state : Given state of the puzzle

        Returns:
            Validity of given state
        """
        self.state = state

        try:
            # We use _run_validation as it might raise error as it is implemented in child and store the error(if any) and validity
            # This method is not abstract and not implemented seperately by child, only _run_validation is implemnted by child as depends on the case
            self._is_valid = self._run_validation(state)
            self._error = None
        except Exception as e:
            self._error = e
            self._is_valid = False
        
        return self.is_valid
        

    @abstractmethod
    def _run_validation(self,state) -> bool:
        """Internal Verifier implemented in child
        
        Attributes:
            state : Given state of the puzzle
            
        Returns:
            Validity of given state
            
        Raises:
            InvalidStateError : If the puzzle cannot be in the given state 
            ParityError : If the puzzle is not solvable.
        """
        pass
