from todo import Task
from storage import save_tasks, load_tasks

def show_tasks(tasks):
    if not tasks:
        print('The List is empty')
        return
    for i, task in enumerate(tasks, 1):
        print(f'{i}. {task}')

def add_task(tasks):
    title = input('Enter the title of the task: ')
    tasks.append(Task(title))
    save_tasks(tasks)
    print('✅The Task is add!')


def complete_task(tasks):
    show_tasks(tasks)
    num = int(input('Which task would you like to complete?(number): '))
    tasks[num -1].mark_done()
    save_tasks(tasks)
    print('The Task is complete!')

def delete_task(tasks):
    show_tasks(tasks)
    num = int(input('Which task would you like to delete?(number): '))
    removed = tasks.pop(num -1)
    save_tasks(tasks)
    print(f'The Task {removed} has been deleted!')

def main():
    tasks = load_tasks()

    while True:
        print('\nTO-DO APP')
        print('1. Show')
        print('2. Add')
        print('3. Complete')
        print('4. Delete')
        print('0. Exit')

        choice = input('Enter your choice: ')
        if choice == '1':
            show_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '0':
            break
        else:
            print('Invalid choice!')

if __name__ == '__main__':
    main()



