# Bank Turn & Transaction Simulator (Doubly Linked Lists)

This project simulates a **bank turn system** where customers create tickets for transactions.  
The queue logic is implemented with **doubly linked lists** and the app follows **Object-Oriented Programming (OOP)** in Python.

## Features

- Turn/ticket creation for:
  - Deposit
  - Withdraw
  - Transfer
- Priority turns and normal turns
- FIFO processing by queue (priority queue processed first)
- Transaction status:
  - `waiting`
  - `processed`
  - `rejected`
- Account balance updates in real time
- Simple web frontend (HTML/CSS/JS)

## Project structure

- [app.py](app.py): Flask API + web entry point
- [models/doubly_linked_turns.py](models/doubly_linked_turns.py): data model and doubly linked list classes
- [services/bank_turn_service.py](services/bank_turn_service.py): business logic and queue handling
- [templates/index.html](templates/index.html): frontend view
- [static/app.js](static/app.js): frontend behavior
- [static/styles.css](static/styles.css): UI styles

## Requirements

- Python 3.10+

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

### Option 1: Python-only frontend (recommended)

```bash
streamlit run streamlit_app.py
```

Open in browser:

- http://localhost:8501

### Option 2: Flask web app

```bash
python app.py
```

Open in browser:

- http://127.0.0.1:5000

## Notes

- The system starts with demo accounts:
  - `A-100`: 2500.00
  - `A-200`: 1800.00
  - `A-300`: 900.00
- Use **Reset Simulation** to return to the initial state.
