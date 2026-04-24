# 💸 Kharcha — Django Expense Tracker

A full-stack expense tracking web application built with **Django** and **SQLite**, following Vibe Coding principles. Evolved from a simple Python CLI script into a production-grade web app.

---

## ✨ Features

- **Add expenses** — title, amount, category, date, and optional note
- **Category filtering** — filter by Food, Transport, Shopping, Health, Education, Other
- **Live breakdown** — per-category progress bars showing spending distribution
- **Summary page** — stacked bar chart and full category table
- **Delete expenses** — with confirmation prompt
- **Django Admin** — full CRUD via `/admin/`
- **SQLite database** — zero setup, file-based persistence
- **Responsive dark UI** — works on mobile and desktop

---

## 🛠 Tech Stack

| Layer      | Technology              |
|------------|-------------------------|
| Backend    | Python 3.x, Django 4.2  |
| Database   | SQLite3 (built-in)      |
| Frontend   | Django Templates, CSS3  |
| Fonts      | Syne, DM Mono           |

---

## ▶ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/kharcha-expense-tracker.git
cd kharcha-expense-tracker
```

### 2. Create a virtual environment
```bash
python -m venv venv

# Activate it:
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run database migrations
```bash
python manage.py migrate
```

### 5. (Optional) Create an admin user
```bash
python manage.py createsuperuser
```

### 6. Start the development server
```bash
python manage.py runserver
```

### 7. Open in browser
```
http://127.0.0.1:8000/        ← Main app
http://127.0.0.1:8000/admin/  ← Django admin
```

---

## 📁 Project Structure

```
kharcha-expense-tracker/
├── manage.py
├── requirements.txt
├── README.md
├── kharcha/                    # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── expenses/                   # Main app
    ├── models.py               # Expense model
    ├── views.py                # Dashboard, add, delete, summary
    ├── forms.py                # ExpenseForm (ModelForm)
    ├── urls.py                 # App URL routing
    ├── admin.py                # Admin panel config
    ├── migrations/
    │   └── 0001_initial.py
    └── templates/expenses/
        ├── base.html           # Shared layout + nav
        ├── dashboard.html      # Main view
        └── summary.html        # Category summary
```

---

## 🧠 Vibe Coding Journey

This project started as a 30-line Python terminal script:

```python
expenses = []

def add_expense():
    title = input("Enter expense title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    expenses.append({"title": title, "amount": amount, "category": category})
    print("Expense added successfully!")
```

Using Vibe Coding principles, it was iteratively transformed into a full Django web application with:
- A real database (SQLite via Django ORM)
- Server-side rendering with Django templates
- Form validation using Django ModelForms
- A multi-page app (dashboard + summary)
- Admin interface for data management

Each step kept the core logic intact while layering real web-app concerns on top.

---

## 📝 License

MIT — free to use and modify.

---

*Built for Vibe Coding Assignment — Week 6*
