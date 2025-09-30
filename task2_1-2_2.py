from typing import Callable, Tuple

def notebook()->Tuple[Callable[[],None],Callable[[],list[str]]]:
    todo_list:list[str] = []

    def add_todo()->None:
        nonlocal todo_list
        while True:
            has_new_task = input("Do you have a new task? (y/n): ").lower()
            if has_new_task == 'y':
                new_task:str= input("Write your task: ")
                todo_list.append(new_task)
                print("Task added!")
            elif has_new_task == 'n':
                print("No new tasks.")
                break
            else:
                print("Please enter 'y' or 'n'.")

    def get_all()->list[str]:
        nonlocal todo_list
        if todo_list:
            print("It is your todolist:")
            for index, task in enumerate(todo_list, 1):
                print(f"{index}. {task}")
        else:
            print("Your todolist is empty")
        return todo_list

    return add_todo, get_all

add, get_all = notebook()
add()
get_all()

# python task2_1-2_2.py