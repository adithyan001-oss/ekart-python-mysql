# eKart - Python + MySQL

Command-line e-commerce project with registration/login, product browsing/search, cart, checkout, stock reduction and order history.

## Run
1. Install Python and MySQL.
2. Create venv: `python -m venv venv`
3. Activate: `.\venv\Scripts\Activate.ps1`
4. Install: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and enter your MySQL password.
6. Run: `python app.py`

The database and tables are created automatically.

Note: SHA-256 password hashing is used only for this beginner learning project. Production apps should use a dedicated password-hashing algorithm such as Argon2/bcrypt.
