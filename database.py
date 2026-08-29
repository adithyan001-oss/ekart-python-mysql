import mysql.connector
from config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME


def get_connection(database=True):
    cfg = {'host': DB_HOST, 'port': DB_PORT, 'user': DB_USER, 'password': DB_PASSWORD}
    if database:
        cfg['database'] = DB_NAME
    return mysql.connector.connect(**cfg)


def initialize_database():
    conn = get_connection(False)
    cur = conn.cursor()
    cur.execute(f'CREATE DATABASE IF NOT EXISTS `{DB_NAME}`')
    cur.close(); conn.close()

    conn = get_connection(); cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(150) NOT NULL UNIQUE,
        password_hash VARCHAR(64) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS products (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(150) NOT NULL,
        category VARCHAR(100),
        price DECIMAL(10,2) NOT NULL,
        stock INT NOT NULL DEFAULT 0,
        description TEXT
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS cart (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        product_id INT NOT NULL,
        quantity INT NOT NULL,
        UNIQUE KEY uq_cart (user_id, product_id),
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS orders (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        total_amount DECIMAL(10,2) NOT NULL,
        status VARCHAR(30) NOT NULL DEFAULT 'Placed',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS order_items (
        id INT AUTO_INCREMENT PRIMARY KEY,
        order_id INT NOT NULL,
        product_id INT NOT NULL,
        quantity INT NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
        FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE RESTRICT
    )''')
    conn.commit(); cur.close(); conn.close()


def seed_products():
    conn = get_connection(); cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM products')
    if cur.fetchone()[0] == 0:
        data = [
            ('Laptop','Electronics',55000,10,'15-inch laptop'),
            ('Wireless Mouse','Electronics',799,30,'Wireless mouse'),
            ('Keyboard','Electronics',1499,20,'USB keyboard'),
            ('Backpack','Fashion',1299,15,'College backpack'),
            ('Running Shoes','Fashion',2499,12,'Lightweight running shoes')
        ]
        cur.executemany('INSERT INTO products (name,category,price,stock,description) VALUES (%s,%s,%s,%s,%s)', data)
        conn.commit()
    cur.close(); conn.close()
