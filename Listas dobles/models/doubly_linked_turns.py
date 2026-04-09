from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any, Generator, Optional


class TransactionType(str, Enum):
    DEPOSIT = "deposit"
    WITHDRAW = "withdraw"
    TRANSFER = "transfer"


class TicketStatus(str, Enum):
    WAITING = "waiting"
    PROCESSED = "processed"
    REJECTED = "rejected"


@dataclass
class TransactionTicket:
    ticket_id: int
    customer_name: str
    account_id: str
    transaction_type: TransactionType
    amount: float
    target_account_id: Optional[str] = None
    priority: bool = False
    status: TicketStatus = TicketStatus.WAITING
    message: str = ""
    created_at: datetime = field(default_factory=datetime.now)
    processed_at: Optional[datetime] = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "ticket_id": self.ticket_id,
            "customer_name": self.customer_name,
            "account_id": self.account_id,
            "transaction_type": self.transaction_type.value,
            "amount": self.amount,
            "target_account_id": self.target_account_id,
            "priority": self.priority,
            "status": self.status.value,
            "message": self.message,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "processed_at": self.processed_at.strftime("%Y-%m-%d %H:%M:%S") if self.processed_at else None,
        }


class TurnTicketNode:
    """Node specialized for bank turn tickets."""

    def __init__(self, ticket: TransactionTicket) -> None:
        self.ticket = ticket
        self.previous_turn: Optional[TurnTicketNode] = None
        self.next_turn: Optional[TurnTicketNode] = None


class DoublyLinkedList:
    """Doubly linked list used as a turn queue."""

    def __init__(self) -> None:
        self.head: Optional[TurnTicketNode] = None
        self.tail: Optional[TurnTicketNode] = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self.head is None

    def append(self, ticket: TransactionTicket) -> None:
        node = TurnTicketNode(ticket)

        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next_turn = node
            node.previous_turn = self.tail
            self.tail = node

        self._size += 1

    def pop_left(self) -> Optional[TransactionTicket]:
        if self.head is None:
            return None

        node = self.head
        self.head = node.next_turn

        if self.head is not None:
            self.head.previous_turn = None
        else:
            self.tail = None

        node.next_turn = None
        self._size -= 1

        return node.ticket

    def iterate(self) -> Generator[TransactionTicket, None, None]:
        current = self.head
        while current is not None:
            yield current.ticket
            current = current.next_turn

    def to_list(self) -> list[dict[str, Any]]:
        return [ticket.to_dict() for ticket in self.iterate()]

    def clear(self) -> None:
        self.head = None
        self.tail = None
        self._size = 0
