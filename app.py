from database import initialize_database, seed_products
from services import register_user, login_user, list_products, search_products, add_to_cart, get_cart, remove_from_cart, checkout, order_history


def print_products(rows):
    if not rows:
        print('\nNo products found.'); return
    print('\nID | Name | Category | Price | Stock')
    print('-'*70)
    for p in rows:
        print(f"{p['id']} | {p['name']} | {p['category'] or '-'} | Rs.{p['price']:.2f} | {p['stock']}")


def user_menu(user):
    while True:
        print('''\n--- eKart Customer Menu ---
1. View products
2. Search products
3. Add to cart
4. View cart
5. Remove from cart
6. Checkout
7. Order history
0. Logout''')
        choice=input('Choose: ').strip()
        if choice=='1': print_products(list_products())
        elif choice=='2': print_products(search_products(input('Search: ').strip()))
        elif choice=='3':
            try:
                pid=int(input('Product ID: ')); qty=int(input('Quantity: ')); print(add_to_cart(user['id'],pid,qty)[1])
            except ValueError: print('Enter valid numbers.')
        elif choice=='4':
            rows=get_cart(user['id'])
            if not rows: print('\nCart is empty.')
            else:
                total=0; print('\n--- Cart ---')
                for r in rows:
                    print(f"{r['product_id']} | {r['name']} | {r['quantity']} x Rs.{r['price']:.2f} = Rs.{r['subtotal']:.2f}"); total += r['subtotal']
                print(f'Total: Rs.{total:.2f}')
        elif choice=='5':
            try:
                pid=int(input('Product ID to remove: ')); print('Removed.' if remove_from_cart(user['id'],pid) else 'Cart item not found.')
            except ValueError: print('Enter a valid product ID.')
        elif choice=='6': print(checkout(user['id'])[1])
        elif choice=='7':
            rows=order_history(user['id']); current=None
            if not rows: print('\nNo orders found.')
            for r in rows:
                if r['id'] != current:
                    current=r['id']; print(f"\nOrder #{r['id']} | Rs.{r['total_amount']:.2f} | {r['status']} | {r['created_at']}")
                print(f"  - {r['name']} x {r['quantity']} @ Rs.{r['price']:.2f}")
        elif choice=='0': break
        else: print('Invalid option.')


def main():
    try:
        initialize_database(); seed_products()
    except Exception as e:
        print('Could not initialize eKart. Check MySQL and .env settings.'); print('Details:',e); return
    while True:
        print('''\n================ eKART ================
1. Register
2. Login
3. View products
0. Exit
========================================''')
        choice=input('Choose: ').strip()
        if choice=='1':
            name=input('Name: ').strip(); email=input('Email: ').strip(); password=input('Password: ').strip()
            if not name or not email or not password: print('All fields are required.')
            else: print(register_user(name,email,password)[1])
        elif choice=='2':
            user=login_user(input('Email: ').strip(),input('Password: ').strip())
            if user: print(f"Welcome, {user['name']}!"); user_menu(user)
            else: print('Invalid email or password.')
        elif choice=='3': print_products(list_products())
        elif choice=='0': print('Thank you for using eKart!'); break
        else: print('Invalid option.')

if __name__=='__main__':
    main()
