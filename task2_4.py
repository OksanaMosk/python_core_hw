

def decor(func):
    func.calls = 0
    def inner(*args, **kwargs):
        func.calls+= 1
        print('                      ')
        print(f'count: {func.calls}')
        print('                      ')
        func(*args, **kwargs)
        print('                      ')
        print('----------------------')
    return inner

@decor
def func1():
    print('funk1')

@decor
def func2():
    print('funk2')

func1()
func1()
func2()
func1()
func2()

# python task2_4.py