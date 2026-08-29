from database import get_connection
from security import hash_password, verify_password


def register_user(name, email, password):
    conn = get_connection(); cur = conn.cursor()
    try:
        cur.execute('INSERT INTO users (name,email,password_hash) VALUES (%s,%s,%s)', (name,email,hash_password(password)))
        conn.commit(); return True, 'Registration successful.'
    except Exception as e:
        conn.rollback(); return False, f'Registration failed: {e}'
    finally:
        cur.close(); conn.close()


def login_user(email, password):
    conn = get_connection(); cur = conn.cursor(dictionary=True)
    cur.execute('SELECT id,name,email,password_hash FROM users WHERE email=%s', (email,))
    user = cur.fetchone(); cur.close(); conn.close()
    if user and verify_password(password, user['password_hash']):
        user.pop('password_hash', None); return user
    return None


def list_products():
    conn=get_connection(); cur=conn.cursor(dictionary=True)
    cur.execute('SELECT id,name,category,price,stock,description FROM products ORDER BY id')
    rows=cur.fetchall(); cur.close(); conn.close(); return rows


def search_products(keyword):
    conn=get_connection(); cur=conn.cursor(dictionary=True); p=f'%{keyword}%'
    cur.execute('''SELECT id,name,category,price,stock,description FROM products
                   WHERE name LIKE %s OR category LIKE %s OR description LIKE %s ORDER BY id''',(p,p,p))
    rows=cur.fetchall(); cur.close(); conn.close(); return rows


def add_to_cart(user_id, product_id, quantity):
    if quantity <= 0: return False, 'Quantity must be greater than 0.'
    conn=get_connection(); cur=conn.cursor(dictionary=True)
    try:
        cur.execute('SELECT id,name,stock FROM products WHERE id=%s',(product_id,)); product=cur.fetchone()
        if not product: return False, 'Product not found.'
        cur.execute('SELECT quantity FROM cart WHERE user_id=%s AND product_id=%s',(user_id,product_id)); old=cur.fetchone()
        current=old['quantity'] if old else 0
        if current + quantity > product['stock']: return False, f"Only {product['stock']} item(s) available."
        if old:
            cur.execute('UPDATE cart SET quantity=quantity+%s WHERE user_id=%s AND product_id=%s',(quantity,user_id,product_id))
        else:
            cur.execute('INSERT INTO cart (user_id,product_id,quantity) VALUES (%s,%s,%s)',(user_id,product_id,quantity))
        conn.commit(); return True, 'Product added to cart.'
    except Exception as e:
        conn.rollback(); return False, f'Could not add to cart: {e}'
    finally:
        cur.close(); conn.close()


def get_cart(user_id):
    conn=get_connection(); cur=conn.cursor(dictionary=True)
    cur.execute('''SELECT c.product_id,p.name,p.price,c.quantity,(p.price*c.quantity) subtotal
                   FROM cart c JOIN products p ON p.id=c.product_id WHERE c.user_id=%s ORDER BY p.name''',(user_id,))
    rows=cur.fetchall(); cur.close(); conn.close(); return rows


def remove_from_cart(user_id, product_id):
    conn=get_connection(); cur=conn.cursor(); cur.execute('DELETE FROM cart WHERE user_id=%s AND product_id=%s',(user_id,product_id))
    ok=cur.rowcount>0; conn.commit(); cur.close(); conn.close(); return ok


def checkout(user_id):
    conn=get_connection(); cur=conn.cursor(dictionary=True)
    try:
        cur.execute('''SELECT c.product_id,c.quantity,p.name,p.price,p.stock FROM cart c
                       JOIN products p ON p.id=c.product_id WHERE c.user_id=%s FOR UPDATE''',(user_id,))
        items=cur.fetchall()
        if not items: return False, 'Your cart is empty.'
        total=0
        for item in items:
            if item['quantity'] > item['stock']: return False, f"Not enough stock for {item['name']}."
            total += item['price'] * item['quantity']
        cur.execute('INSERT INTO orders (user_id,total_amount) VALUES (%s,%s)',(user_id,total)); order_id=cur.lastrowid
        for item in items:
            cur.execute('INSERT INTO order_items (order_id,product_id,quantity,price) VALUES (%s,%s,%s,%s)',(order_id,item['product_id'],item['quantity'],item['price']))
            cur.execute('UPDATE products SET stock=stock-%s WHERE id=%s',(item['quantity'],item['product_id']))
        cur.execute('DELETE FROM cart WHERE user_id=%s',(user_id,)); conn.commit()
        return True, f'Order #{order_id} placed successfully. Total: Rs.{total:.2f}'
    except Exception as e:
        conn.rollback(); return False, f'Checkout failed: {e}'
    finally:
        cur.close(); conn.close()


def order_history(user_id):
    conn=get_connection(); cur=conn.cursor(dictionary=True)
    cur.execute('''SELECT o.id,o.total_amount,o.status,o.created_at,p.name,oi.quantity,oi.price
                   FROM orders o JOIN order_items oi ON oi.order_id=o.id JOIN products p ON p.id=oi.product_id
                   WHERE o.user_id=%s ORDER BY o.id DESC,oi.id''',(user_id,))
    rows=cur.fetchall(); cur.close(); conn.close(); return rows
