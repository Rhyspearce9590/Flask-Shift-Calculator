# Shift & Overtime Pay Calculator (Flask + SQLite)

A full-stack web application built with **Python**, **Flask**, **SQLite**, and **HTML/CSS** to calculate shift pay—factoring in base hourly rates, unpaid breaks, shift allowances, and overtime—while persisting calculation history.

## Features

- **Pay & Overtime Calculation:** Computes net paid hours after deducting unpaid breaks, applies shift allowances, and separates regular and overtime pay.
- **Persistent Shift History:** Stores every calculated shift in a local SQLite database (`shifts.db`) and renders entries dynamically.
- **Post/Redirect/Get (PRG) Workflow:** Prevents duplicate form submissions on browser refresh.
- **Input Validation:** Guards against non-numeric values, negative rates/breaks, and break durations exceeding gross hours.
- **Entry Management:** Delete individual saved shift records directly from the history table.

## Project Structure

```text
flask-shift-calculator/
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── .gitignore
├── app.py
├── database.py
├── README.md
└── requirements.txt
```

## Getting Started

1. **Clone the repository**
   ```bash
   git clone [https://github.com/Rhyspearce9590/Flask-Shift-Calculator.git](https://github.com/Rhyspearce9590/Flask-Shift-Calculator.git)
   cd Flask-Shift-Calculator
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```
   Open the local URL shown in your terminal (for example, `http://127.0.0.1:5050`).
