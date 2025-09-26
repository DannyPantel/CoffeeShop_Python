class Coffee:

    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:

    def __init__(self):
        self.order_items = []

    def add_item(self, coffee):
        self.order_items.append(coffee)
        print(f'Added {coffee.name} to your order. Choose another option or proceed to checkout.')

    def total_price(self):
        return sum(order_item.price for order_item in self.order_items)

    def order(self):
        if not self.order_items:
            print('Your order is empty.')
            return
        print('\nYour order:')
        for i, order_item in enumerate(self.order_items, 1):
            print(f'{i}.{order_item.name} - ${order_item.price}')
        print (f'Total price: ${self.total_price()}\n')

    def checkout(self):
        if not self.order_items:
            print('Your order is empty.')
            return
        self.order()
        confirm = input('Proceed to checkout?\n(Yes/No): ').strip().lower()
        if confirm == 'yes':
            print('Thank you! Your order has been placed.')
            self.order_items.clear()
        elif confirm == 'no':
            print('Checkout was cancelled.')
        else:
            print('I\'m sorry, input is invalid. Please enter Yes or No.')

def main():
    menu = [
        Coffee('Latte', 4),
        Coffee('Americano', 3),
        Coffee('Cappuccino', 4),
        Coffee('Mocha', 5),
        Coffee('Tea', 2)
    ]
    order = Order()

    print('\nMenu')

    for i, coffee in enumerate(menu, 1):
        print(f'{i}. {coffee.name} - ${coffee.price}')
    print('6. View Order')
    print('7. Checkout')
    print('8. Exit')

    while True:
        choice = input('Please choose an option: ').strip().lower()

        if choice in ['1', '2', '3', '4', '5']:
            order.add_item(menu[int(choice) - 1])
        elif choice == '6':
            order.order()
        elif choice == '7':
            order.checkout()
        elif choice == '8':
            print('Thank you for visiting! Goodbye!')
            break
        else:
            print('I\'m sorry, input is invalid. Please try again.')

if __name__ == '__main__':
    main()

# Danny Pantel github.com/dannypantel