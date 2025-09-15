from abc import ABC, abstractmethod

class Body(ABC):
    @abstractmethod
    def execute(self, screen):
        pass