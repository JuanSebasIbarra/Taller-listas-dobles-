from __future__ import annotations

from datetime import datetime
from itertools import count
from typing import Any

from models.doubly_linked_turns import (
    DoublyLinkedList,
    TicketStatus,
    TransactionTicket,
    TransactionType,
)


class BankTurnSystem:
    """
    Banking turn manager that uses doubly linked lists.

    - Priority turns are served first.
    - Normal turns are served in FIFO order.
    - Every processed turn is stored in history.
    """

    def __init__(self) -> None:
        self.priority_turns = DoublyLinkedList()
        self.normal_turns = DoublyLinkedList()
        self.history: list[TransactionTicket] = []
        self._ticket_sequence = count(1)
        self.accounts: dict[str, float] = {
            "A-100": 2500.0,
            "A-200": 1800.0,
            "A-300": 900.0,
        }

    def create_ticket(
        self,
        customer_name: str,
        account_id: str,
        transaction_type: str,
        amount: float,
        target_account_id: str | None = None,
        priority: bool = False,
    ) -> TransactionTicket:
        if not customer_name or not customer_name.strip():
            raise ValueError("Customer name is required.")

        if account_id not in self.accounts:
            raise ValueError("Source account does not exist.")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        try:
            tx_type = TransactionType(transaction_type)
        except ValueError as error:
            raise ValueError("Invalid transaction type.") from error
        if tx_type is TransactionType.TRANSFER and not target_account_id:
            raise ValueError("Transfer requires a target account.")

        if tx_type is TransactionType.TRANSFER and target_account_id not in self.accounts:
            raise ValueError("Target account does not exist.")

        if tx_type is TransactionType.TRANSFER and target_account_id == account_id:
            raise ValueError("Source and target accounts must be different.")

        ticket = TransactionTicket(
            ticket_id=next(self._ticket_sequence),
            customer_name=customer_name.strip(),
            account_id=account_id,
            transaction_type=tx_type,
            amount=float(amount),
            target_account_id=target_account_id,
            priority=priority,
        )

        if priority:
            self.priority_turns.append(ticket)
        else:
            self.normal_turns.append(ticket)

        return ticket

    def process_next_turn(self) -> TransactionTicket:
        ticket = self.priority_turns.pop_left() or self.normal_turns.pop_left()
        if ticket is None:
            raise ValueError("There are no pending turns to process.")

        try:
            self._apply_transaction(ticket)
            ticket.status = TicketStatus.PROCESSED
            ticket.message = "Transaction completed successfully."
        except ValueError as error:
            ticket.status = TicketStatus.REJECTED
            ticket.message = str(error)

        ticket.processed_at = datetime.now()
        self.history.append(ticket)

        return ticket

    def _apply_transaction(self, ticket: TransactionTicket) -> None:
        source_balance = self.accounts[ticket.account_id]

        if ticket.transaction_type is TransactionType.DEPOSIT:
            self.accounts[ticket.account_id] += ticket.amount
            return

        if ticket.transaction_type is TransactionType.WITHDRAW:
            if source_balance < ticket.amount:
                raise ValueError("Insufficient funds.")
            self.accounts[ticket.account_id] -= ticket.amount
            return

        if ticket.transaction_type is TransactionType.TRANSFER:
            target = ticket.target_account_id
            if target is None:
                raise ValueError("Transfer requires a target account.")
            if source_balance < ticket.amount:
                raise ValueError("Insufficient funds for transfer.")

            self.accounts[ticket.account_id] -= ticket.amount
            self.accounts[target] += ticket.amount
            return

        raise ValueError("Unsupported transaction type.")

    def get_pending_turns(self) -> list[dict[str, Any]]:
        return self.priority_turns.to_list() + self.normal_turns.to_list()

    def get_history(self) -> list[dict[str, Any]]:
        return [ticket.to_dict() for ticket in reversed(self.history)]

    def get_accounts(self) -> dict[str, float]:
        return self.accounts

    def reset(self) -> None:
        self.priority_turns.clear()
        self.normal_turns.clear()
        self.history.clear()
        self._ticket_sequence = count(1)
        self.accounts = {
            "A-100": 2500.0,
            "A-200": 1800.0,
            "A-300": 900.0,
        }
