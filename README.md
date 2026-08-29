# 🛒 eKart - Python + MySQL

A command-line e-commerce application built using **Python and MySQL**.

The project simulates a basic online shopping system where customers can register, log in, browse and search products, manage their shopping cart, place orders, view order history, and automatically update product stock after checkout.

---

## 📌 Project Overview

eKart is a beginner-friendly e-commerce application developed to demonstrate how **Python can be integrated with a MySQL database** to build a real-world e-commerce application.

The application follows a simple customer shopping workflow:

**Registration → Login → Browse Products → Search → Add to Cart → Checkout → Order History**

Product, customer, cart, and order information are stored and retrieved using MySQL.

---

## 🚀 Features

### 👤 User Authentication

- Customer registration
- Customer login
- Password hashing using SHA-256
- Environment variables used for database credentials

### 📦 Product Management

- View available products
- Display product name, category, price, and stock
- Search products by name or category

### 🛒 Shopping Cart

- Add products to cart
- Specify product quantity
- View cart contents
- Calculate cart total
- Remove products from cart

### 💳 Checkout

- Place an order from the shopping cart
- Calculate the total order amount
- Store order information in MySQL
- Store individual order items
- Automatically reduce product stock after successful checkout

### 📋 Order History

- View previously placed orders
- Display order number
- Display order total
- Display order status
- Display order date and time
- Display ordered products and quantities

---

## 🛠️ Tech Stack

### Programming Language

- Python

### Database

- MySQL

### Python Libraries

- `mysql-connector-python`
- `python-dotenv`

### Concepts Used

- Functions
- Conditional statements
- Loops
- Lists and dictionaries
- Exception handling
- Database connectivity
- SQL queries
- CRUD operations
- Transactions
- Password hashing
- Environment variables

---

## 🏗️ Project Structure

```text
eKart_Python_MySQL_Project/
│
├── app.py
├── config.py
├── database.py
├── security.py
├── services.py
│
├── schema.sql
├── sample_data.sql
├── requirements.txt
├── README.md
├── .gitignore
└── .env

---

## 🔄 Application Workflow

```text
Registration
     ↓
   Login
     ↓
Customer Menu
     ↓
 ┌───┼───────────────┐
 ↓   ↓               ↓
View Search         Cart
Products             ↓
                 Add/Remove
                     ↓
                  Checkout
                     ↓
                Create Order
                     ↓
                Reduce Stock
                     ↓
                Order History
