# Le programme s'exécute une seule fois : il demande les informations au client, effectue le calcul, puis imprime le ticket.

store_name = 'GAME ZONE'

print('=' * 35)
print(f'\t{store_name}')
print('=' * 35)

def clean_text(text): 
    return text.strip().title()

def is_member_from_flag(value):
    if value == 'y' or value == 'yes':
        return True
    return False 

def get_total_with_tax(amount, tax=0.20):
    return amount + (amount * tax)

def get_discount_rate(subtotal, is_member):
    if not is_member :
        return 0
    elif subtotal >= 10000 :
        return 0.15
    elif subtotal >= 5000 :
        return 0.1
    else :
        return 0.05

def get_subtotal(price,quantity):
    return price * quantity

def make_ticket_code(name):
    encoding = str.maketrans('a e i o','4 3 1 0')
    return name.lower().translate(encoding).upper()

client_name = clean_text(input('Customer name : '))
product_name = clean_text(input('Product name : '))
product_code = input('Product code : ').upper()
category = product_code[:product_code.find('-')]
product_price = float(input('Unit price : '))
product_quantity = int(input('Quantity : '))
member = is_member_from_flag(input('Member? (y/n): ').lower().strip())
subtotal = get_subtotal(product_price,product_quantity)
discount = get_discount_rate(subtotal,member)
total = get_total_with_tax(subtotal - (subtotal * discount))

print('\n\n')
print('-' * 35)

print(f'Ticket: {make_ticket_code(client_name)}')
print(f'Customer: {client_name}')
print(f'Product: {product_name}')
print(f'Category: {category}')
print(f'Subtotal: {round(subtotal,2)} DH')
print(f'Discount: {round(discount * 100,2)}% (-{round(subtotal * discount,2)} DH)')
print('TAX: 20%')
print(f'Total: {round(total,2)} DH')

print('-' * 35)

if total > 8000 and member:
    print('🎁 Free controller!')
else:
    print('Thank you!')