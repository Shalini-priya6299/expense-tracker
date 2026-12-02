# Expense Tracker

A Flask and MySQL-based web application for managing personal expenses, tracking monthly spending, and understanding spending habits through interactive visualizations.

## Features

- Add, edit, and delete expenses.
- Categorize expenses such as Food, Travel, Rent, Education, Entertainment, Groceries, Personal, and Others.
- Monthly dashboard with month and year filters.
- View total expenses for the selected month.
- Identify the highest-spending category.
- Category-wise spending visualization using Chart.js.
- Compare current and previous monthly spending with a line chart.
- Set a monthly budget and monitor budget status.
- Light and dark mode support.

## Tech Stack

- **Backend:** Python, Flask
- **Database:** MySQL
- **Database Connector:** mysql-connector-python
- **Frontend:** HTML, CSS, JavaScript, Jinja2
- **Charts:** Chart.js
- **Configuration:** python-dotenv

## Project Structure

```text
expense-tracker/
├── app.py
├── test_db.py
├── requirements.txt
├── .gitignore
├── README.md
├── templates/
│   ├── dashboard.html
│   ├── add_expense.html
│   ├── edit_expense.html
│   └── expenses.html
└── static/
    ├── css/
    └── js/
```

## How It Works

The application follows a simple client-server architecture:

Browser → Flask Routes → MySQL Database → Flask Templates → Browser

Flask handles application requests, executes parameterized SQL queries, retrieves expense information, and passes the results to Jinja2 templates. Chart.js visualizes the spending data.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Shalini-priya6299/expense-tracker.git
cd expense-tracker
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure MySQL

Install and start MySQL Server.

Create the database:

```sql
CREATE DATABASE expense_tracker;
USE expense_tracker;
```

Create the expenses table:

```sql
CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    category VARCHAR(50) NOT NULL,
    expense_date DATE NOT NULL
);
```

Create the monthly budget table:

```sql
CREATE TABLE monthly_budget (
    amount DECIMAL(10,2) NOT NULL
);
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=expense_tracker
DB_PORT=3306
```

Replace the example password with your own MySQL password.

**Important:** Never commit your `.env` file or expose database credentials publicly.

### 5. Run the application

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

## Application Routes

| Route | Description |
|---|---|
| `/` | Monthly dashboard and spending analytics |
| `/add` | Add a new expense |
| `/expenses` | View all expenses |
| `/edit/<id>` | Edit an existing expense |
| `/delete/<id>` | Delete an expense |
| `/set_budget` | Set the monthly budget |
| `/health` | Check application status |

## Security

- Database credentials are loaded through environment variables.
- `.env` is excluded from Git using `.gitignore`.
- SQL queries use parameterized statements to help prevent SQL injection.
- Flask debug mode is disabled by default.

## Future Improvements

- User authentication and personalized expense tracking.
- Server-side input validation.
- CSRF protection.
- Monthly budget management.
- CSV export functionality.
- Cloud database integration.

## Author

**Shalini Priya**

GitHub: [Shalini-priya6299](https://github.com/Shalini-priya6299)