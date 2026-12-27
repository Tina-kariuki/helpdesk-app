from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        raise NotImplementedError

class ConsoleNotifier(Notifier):
    def send(self, recipient: str, message: str) -> None:
        print(f"[NOTIFY -> {recipient}]: {message}")