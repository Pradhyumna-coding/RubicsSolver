from abc import ABC, abstractmethod 


class PuzzleValidator(ABC):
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
        self.state = state

        try:
            self._is_valid = self._run_validation(state)
            self._error = None
        except Exception as e:
            self._error = e
            self._is_valid = False
        
        return self.is_valid
        

    @abstractmethod
    def _run_validation(self,state) -> bool:
        pass
