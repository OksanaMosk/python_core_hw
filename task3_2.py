class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return str(self.__dict__)

    def __repr__(self):
        return str(self.__dict__)

class Cinderella(Human):
    count = 0
    def __init__(self, name, age, size):
        super().__init__(name, age)
        self.size = size
        Cinderella.count+=1

    @classmethod
    def cinderella_count(cls):
        return cls.count

class Prince(Human):
    def __init__(self, name, age, find_size):
        super().__init__(name, age)
        self.find_size = find_size

    def find_cinderella(self, cinderellas):
        find_arr = [cinderella for cinderella in cinderellas if cinderella.size == self.find_size]
        if find_arr:
            prince_wafe = min(find_arr, key=lambda cinderella: cinderella.age)
            return prince_wafe
        else: return None



cinderella1 = Cinderella('Boba', 20, 10)
cinderella2 = Cinderella('Ola', 35, 5)
cinderella3 = Cinderella('Bob', 22, 6)
cinderella4 = Cinderella('Mika', 23, 5)
cinderella5 = Cinderella('Biba', 19, 8)
cinderella_arr=[cinderella1, cinderella2, cinderella3, cinderella4]
print(cinderella_arr)

print(Cinderella.cinderella_count())

prince= Prince('Mixik', 25, 5)
print(f"My name is {prince.name}. I'm {prince.age} years old. I found a shoe of size {prince.find_size}.")

wafe = prince.find_cinderella(cinderella_arr)
if wafe:
    print(f"My love is {wafe.name}. She is {wafe.age} years old and has foot size {wafe.size}.")
else:
    print("No Cinderella was found")

# python task3_2.py