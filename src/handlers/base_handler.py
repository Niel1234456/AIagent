from abc import ABC, abstractmethod

class BaseHandler(ABC):
    @abstractmethod
    def handle(self, user_input: str) -> str:
        pass
