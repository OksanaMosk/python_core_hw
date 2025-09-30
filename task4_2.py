import json


class Baskets:
    def __init__(self,file):
        self.__file = file
        self.__baskets = []
        self.__read_baskets()

    def __show_baskets(self):
        for basket in self.__baskets:
            print(f'{basket["id"]} - {basket["title"]} - {basket["price"]}')

    def __add_basket(self):
        try:
            new_item_title = input('Enter new basket title: ')
            new_item_price = float(input('Enter new basket price: '))
        except ValueError:
            print('Invalid input')
            return

        new_item_id=len(self.__baskets)+1
        new_item={
            'id': new_item_id,
            'title':new_item_title,
            'price':new_item_price
        }

        self.__baskets.append(new_item)
        print(f'Your item "{new_item["title"]}" with price {new_item["price"]} added successfully!')
        self.__write_baskets()

    def __write_baskets(self):
        with open(self.__file, 'w') as file:
            try:
                file.write(json.dumps(self.__baskets,indent=4))
            except Exception as e:
                print(e)

    def __read_baskets(self):
        with open(self.__file,'r') as file:
            try:
                self.__baskets = json.loads(file.read())
            except (Exception,):
                self.__write_baskets()

    def __find_basket_by_id(self):
        try:
            by_id = int(input('Enter basket id: '))
        except ValueError:
            print('Invalid input')
            return
        for basket in self.__baskets:
            if basket['id'] == by_id:
                print(f'{basket["id"]} - {basket["title"]} - {basket["price"]}')
                return
        print(f'No basket found with number {by_id}.')

    def __find_basket_by_title(self):
        find_by_title_arr=[]
        try:
            by_title=input('Enter basket title: ').lower()

        except ValueError:
            print('Invalid input')
            return

        for basket in self.__baskets:
            if by_title in basket['title'].lower():
                find_by_title_arr.append(basket)

        if find_by_title_arr:
            print(f'List with "{by_title}" found:')
            for item in find_by_title_arr:
                print(f'{item["id"]} - {item["title"]} - {item["price"]}')
        else:
            print(f'Basket with "{by_title}" not found.')

    def __find_basket_from_min_price(self):
        from_min_arr=[]
        try:
            min_price = float(input('Enter basket min_price: '))
        except ValueError:
            print('Invalid input')
            return
        for basket in self.__baskets:
            if basket['price'] >= min_price:
                from_min_arr.append(basket)
        if not from_min_arr:
                print ('Invalid basket price')
                return
        print(f'Items with price greater than or equal {min_price}:')
        for basket in from_min_arr:
            print(f'{basket["id"]} - {basket["title"]} - {basket["price"]}')

    def __find_basket_from_max_price(self):
        from_max_arr=[]
        try:
            max_price = float(input('Enter basket max_price: '))
        except ValueError:
            print('Invalid input')
            return
        for basket in self.__baskets:
            if basket['price'] <= max_price:
                from_max_arr.append(basket)
        if not from_max_arr:
                print ('Invalid basket price')
                return
        print(f'Items with price less than or equal {max_price}:')
        for basket in from_max_arr:
            print(f'{basket["id"]} - {basket["title"]} - {basket["price"]}')

    def __find_basket_by_value(self):
        find_by_value_arr=[]
        try:
            by_value = input('Enter basket value: ').lower()
        except ValueError:
            print('Invalid input')
            return
        for basket in self.__baskets:
            if by_value in str(basket).lower():
                find_by_value_arr.append(basket)

        if find_by_value_arr:
            print(f'List with "{by_value}" found:')
            for basket in find_by_value_arr:
                print(f'{basket["id"]} - {basket["title"]} - {basket["price"]}')
        else:
            print(f'No basket found with value "{by_value}".')



    def __most_expensive_basket(self):
        bask=self.__baskets
        if bask:
            expensive_basket=max(bask, key=lambda b:b['price'])
            print(f'The most expensive item in your baskets is {expensive_basket["id"]} - {expensive_basket["title"]} - {expensive_basket["price"]}')

    def __delete_basket(self):
        del_baskets=self.__baskets
        try:
            del_basket_by_id=int(input('Enter basket number: '))
            for i, basket in enumerate(del_baskets):
                if basket['id']==del_basket_by_id:
                    del del_baskets[i]
                    print(f'The basket {del_basket_by_id} has been deleted successfully!.')
                    self.__write_baskets()
                    return
            print("No basket found with that number.")
        except ValueError:
            print('Invalid input')



    def choice_menu(self):
        while True:
            want_new_choice = input("Do you want a new choice? (y/n): ").lower()
            if want_new_choice == 'y':
                print('1. Show baskets')
                print('2. Add basket')
                print('3. Find basket by id')
                print('4. Find basket by title')
                print('5. Find basket by min price')
                print('6. Find basket by max price')
                print('7. Find basket by any value')
                print('8. The most expensive basket')
                print('9. Delete basket')
                print('10. Exit')
                print('*' * 30)
                choice = input('Enter your choice: ')
                print('*' * 30)

                if not  (choice.isdigit() and 1<=int(choice)<=10):
                    print('Invalid input. Enter a number from 1 to 10.')

                if choice == '1':
                    self.__show_baskets()
                    print('*' * 30)
                elif choice == '2':
                    self.__add_basket()
                    print('*' * 30)
                elif choice == '3':
                    self.__find_basket_by_id()
                    print('*' * 30)
                elif choice == '4':
                    self.__find_basket_by_title()
                    print('*' * 30)
                elif choice == '5':
                    self.__find_basket_from_min_price()
                    print('*' * 30)
                elif choice == '6':
                    self.__find_basket_from_max_price()
                    print('*' * 30)
                elif choice == '7':
                    self.__find_basket_by_value()
                    print('*' * 30)
                elif choice == '8':
                    print('*' * 30)
                    self.__most_expensive_basket()
                    print('*' * 30)
                elif choice == '9':
                    self.__delete_basket()
                    print('*' * 30)
                elif choice == '10':
                    print('Exiting...')
                    break
            elif want_new_choice== 'n':
                print("Bye-bye!")
                break
            else:
                print("Please enter 'y' or 'n'.")


baskets = Baskets("baskets.json")

baskets.choice_menu()


# python task4_2.py