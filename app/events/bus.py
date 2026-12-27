from collections import defaultdict
from typing import Callable, Dict, List, Any

class EventBus:
    def __init__(self) -> None:
        self._subscribers: Dict[str, List[Callable[[Dict[str, Any]], None]]] = defaultdict(list)

    def subscribe(self, event_name: str, handler: Callable[[Dict[str, Any]], None]) -> None:
        self._subscribers[event_name].append(handler)

    def publish(self, event_name: str, payload: Dict[str, Any]) -> None:
        for handler in self._subscribers.get(event_name, []):
            handler(payload)