from abc import ABC, abstractmethod

class Control(ABC):
    @abstractmethod
    def execute(self):
        pass