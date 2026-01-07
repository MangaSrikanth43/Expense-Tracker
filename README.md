Expense Tracker Web Application

About the Project
This is a simple Expense Tracker Web Application built using Python and Flask.
The application helps users add, view, edit, delete, and analyze their daily expenses in an organized way.

The project is developed as a multi-page web application with a navigation bar for easy page switching.

Technologies Used
Python
Flask
SQLite
HTML
CSS
VS Code

Features
Add new expenses
View all expenses on a separate page
Edit existing expenses
Delete expenses
Filter expenses by category
View total expense on a summary page
Common navigation bar on all pages
Highlight active page in the navbar

Pages in the Application
Home Page ( / ) – Used to add new expenses
Expenses Page ( /expenses ) – Used to view, edit, delete, and filter expenses
Summary Page ( /summary ) – Used to view total expense

Project Structure
expense_tracker
app.py
create_db.py
expense.db
requirements.txt
templates
home.html
expenses.html
summary.html
edit.html
navbar.html
static
style.css
README.md

How the Application Works
The user adds expense details from the Home page.
The data is sent to the Flask backend.
Flask stores the data in an SQLite database.
Expenses are fetched from the database and displayed on the Expenses page.
The Summary page calculates and displays the total expense.

How to Run the Project

Step 1: Create virtual environment
python -m venv venv

Activate the virtual environment
venv\Scripts\activate

Step 2: Install Flask
pip install flask

Step 3: Create database
python create_db.py

Step 4: Run the application
python app.py

Open the browser and visit
http://127.0.0.1:5000/

CRUD Operations
Create – Add a new expense
Read – View expenses
Update – Edit an existing expense
Delete – Remove an expense

Category Filter
Categories are fetched dynamically from the database.
Users can filter expenses using a dropdown.
Filtering is case-insensitive and does not modify stored data.

What I Learned
Flask routing and template rendering
SQLite database handling
CRUD operations
Category-based filtering
Multi-page application structure
Reusable navbar using Jinja
Clean and simple CSS styling
