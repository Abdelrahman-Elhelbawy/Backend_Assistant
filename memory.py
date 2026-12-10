from threading import RLock

from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage


class SessionChatMessageHistory(BaseChatMessageHistory):
    def __init__(self):
        self._messages: list[BaseMessage] = []
        self._lock = RLock()

    @property
    def messages(self) -> list[BaseMessage]:
        with self._lock:
            return list(self._messages)

    def add_messages(self, messages: list[BaseMessage]) -> None:
        with self._lock:
            self._messages.extend(messages)

    def clear(self) -> None:
        with self._lock:
            self._messages.clear()


_history_store: dict[str, SessionChatMessageHistory] = {}
_store_lock = RLock()


def get_session_history(session_id: str) -> SessionChatMessageHistory:
    with _store_lock:
        if session_id not in _history_store:
            _history_store[session_id] = SessionChatMessageHistory()
        return _history_store[session_id]
