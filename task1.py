# st = 'as 23 fdfdg544'
# print(', '.join([num for num in st if num.isdigit()]))
#
# st1 = 'as 23 fdfdg544 34'
# print(', '.join(''.join([ch if ch.isdigit() else ' ' for ch in st1]).split()))
#
# greeting = 'Hello, world'
#
# print([ch.upper() for ch in greeting])
#
# print([num**2 for num in range(1, 50, 2)])
#
# def func1(list_):
#  for i in list_:
#   print(i)
# l = [1,2,3,4,5]
# func1(l)
#
# def func2(a,b,c):
#     res=max(a,b,c)
#     print(res)
#     return res
# maxl=[3, 12, 8]
# func2(*maxl)
#
# def func_max_min(*args):
#  res_max=max(args)
#  res_min=min(args)
#  print(res_max)
#  return res_min
# my_list=[1,292,33,4,5]
# func_max_min(*my_list)
#
# def func_max(list_):
#  res =max(list_)
#  return res
# max_list=[1,22,3,14,5]
# func_max(max_list)
#
# def func_min(list_):
#  res =min(list_)
#  return res
# min_list=[1,22,3,14,5]
# func_min(min_list)
#
# def func_sum(list_):
#     res=sum(list_)
#     return res
# my_list=[1,2,3,4,5]
# func_sum(my_list)

# def func_avg(list_):
#     res=(sum(list_)/len(list_))
#     return res
# my_list=[2,2,4,4,8]
# func_avg(my_list)

list_ = [22, 3, 5, 2, 8, 2, -23, 8, 23, 5]

def func_min_from_list(l):
    res =min(l)
    print(res)
func_min_from_list(list_)

def list_of_set():
    l_set=list(set(list_))
    print(l_set)
list_of_set()


def list_to_x():
   print(['X' if (index+1) % 4 == 0 else item for index, item in enumerate(list_)])
list_to_x()

def my_sg(n):
    for i in range(n):
        if  i==0 or i==n-1:
             print('*  '*n)
        else:
            print('*'+'   '*(n-2)+'  *')
my_sg(5)

def multy_table(n):
    i=0
    while i<n:
        i+=1
        j=0
        while j<n:
            j+=1
            print(f'{i}*{j}={i * j}')

multy_table(10)

while True:
   print('1) знайти  мін. число')
   print('2) видалити усі дублікати')
   print('3) замінити кожне 4-те значення на ‘X’')
   print('4) вивести на екран пустий квадрат з “*”, сторона якого вказана як аргумент функції')
   print('5) вивести табличку множення за допомогою циклу while')
   print('0) вихід')

   choice = input('Make your choice:')
   if choice == '1':
        print(func_min_from_list(list_))
   elif choice == '2':
        list_of_set()
   elif choice == '3':
        list_to_x()
   elif choice == '4':
        my_sg(5)
   elif choice == '5':
        multy_table(10)
   elif choice == '0':
        break

# python task1.py