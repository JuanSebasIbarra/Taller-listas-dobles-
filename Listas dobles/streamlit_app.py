from __future__ import annotations

import pandas as pd
import streamlit as st

from services.bank_turn_service import BankTurnSystem


st.set_page_config(page_title="Bank Turn Simulator", page_icon="🏦", layout="wide")
st.title("🏦 Bank Turn & Transaction Simulator")
st.caption("Python-only frontend with Streamlit + OOP + Doubly Linked Lists")

if "turn_system" not in st.session_state:
    st.session_state.turn_system = BankTurnSystem()

turn_system: BankTurnSystem = st.session_state.turn_system


with st.sidebar:
    st.header("Actions")

    if st.button("Process Next Turn", use_container_width=True):
        try:
            processed = turn_system.process_next_turn()
            if processed.status.value == "processed":
                st.success(f"Ticket #{processed.ticket_id} processed successfully.")
            else:
                st.warning(f"Ticket #{processed.ticket_id} rejected: {processed.message}")
        except ValueError as error:
            st.error(str(error))

    if st.button("Reset Simulation", use_container_width=True):
        turn_system.reset()
        st.success("Simulation has been reset.")

st.subheader("Create Turn Ticket")

col1, col2, col3 = st.columns(3)

with col1:
    customer_name = st.text_input("Customer name", placeholder="John Doe")
    account_id = st.selectbox("Source account", options=list(turn_system.get_accounts().keys()))

with col2:
    transaction_type = st.selectbox("Transaction type", options=["deposit", "withdraw", "transfer"])
    amount = st.number_input("Amount", min_value=1.0, step=10.0)

with col3:
    priority = st.checkbox("Priority turn")
    target_account_id = None
    if transaction_type == "transfer":
        target_account_id = st.selectbox(
            "Target account",
            options=list(turn_system.get_accounts().keys()),
        )

if st.button("Create Ticket", type="primary"):
    try:
        ticket = turn_system.create_ticket(
            customer_name=customer_name,
            account_id=account_id,
            transaction_type=transaction_type,
            amount=float(amount),
            target_account_id=target_account_id,
            priority=priority,
        )
        st.success(f"Ticket #{ticket.ticket_id} created successfully.")
    except ValueError as error:
        st.error(str(error))

accounts = turn_system.get_accounts()
pending_turns = turn_system.get_pending_turns()
history = turn_system.get_history()

st.divider()
st.subheader("Accounts")
acc_df = pd.DataFrame(
    [{"Account": k, "Balance": v} for k, v in accounts.items()]
)
st.dataframe(acc_df, use_container_width=True, hide_index=True)

left, right = st.columns(2)

with left:
    st.subheader("Pending Turns")
    if pending_turns:
        st.dataframe(pd.DataFrame(pending_turns), use_container_width=True, hide_index=True)
    else:
        st.info("No pending turns.")

with right:
    st.subheader("Processed History")
    if history:
        st.dataframe(pd.DataFrame(history), use_container_width=True, hide_index=True)
    else:
        st.info("No processed turns yet.")
