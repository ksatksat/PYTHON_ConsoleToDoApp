#!/usr/bin/env python3
"""
Simple Console To-Do List Manager

Commands:
  add    <task title>       Add a new task
  list                       List all tasks
  done   <task id>          Mark a task as completed

Tasks are stored in a local JSON file: tasks.json


EXAMPLE:::: 

PS D:\CODDY\Python\ConsoleToDoApp> python .\ConsoleToDoApp.py
usage: ConsoleToDoApp.py [-h] {add,list,done} ...
ConsoleToDoApp.py: error: the following arguments are required: commandPS D:\CODDY\Python\ConsoleToDoApp> python .\ConsoleToDoApp.py
usage: ConsoleToDoApp.py [-h] {add,list,done} ...
ConsoleToDoApp.py: error: the following arguments are required: command
PS D:\CODDY\Python\ConsoleToDoApp> python .\ConsoleToDoApp.py add "Buy personal computer"
Added task #1: Buy personal computer
PS D:\CODDY\Python\ConsoleToDoApp> python .\ConsoleToDoApp.py list
[ ]   1: Buy personal computer
PS D:\CODDY\Python\ConsoleToDoApp> python .\ConsoleToDoApp.py done 1
Marked task #1 as completed.
PS D:\CODDY\Python\ConsoleToDoApp> python .\ConsoleToDoApp.py add "Find new job"
Added task #2: Find new job
PS D:\CODDY\Python\ConsoleToDoApp> python .\ConsoleToDoApp.py list
[✓]   1: Buy personal computer
[ ]   2: Find new job
PS D:\CODDY\Python\ConsoleToDoApp>
"""
import argparse
import json
import os
import sys

TASKS_FILE = os.path.join(os.path.dirname(__file__), 'tasks.json')


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_tasks(tasks):
    with open(TASKS_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def add_task(title):
    tasks = load_tasks()
    next_id = max((t['id'] for t in tasks), default=0) + 1
    tasks.append({'id': next_id, 'title': title, 'completed': False})
    save_tasks(tasks)
    print(f"Added task #{next_id}: {title}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for t in tasks:
        status = '✓' if t['completed'] else ' '
        print(f"[{status}] {t['id']:>3}: {t['title']}")


def complete_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t['id'] == task_id:
            if t['completed']:
                print(f"Task #{task_id} is already completed.")
            else:
                t['completed'] = True
                save_tasks(tasks)
                print(f"Marked task #{task_id} as completed.")
            return
    print(f"Task #{task_id} not found.")


def main():
    parser = argparse.ArgumentParser(description='Console To-Do List Manager')
    subparsers = parser.add_subparsers(dest='command', required=True)

    # add command
    parser_add = subparsers.add_parser('add', help='Add a new task')
    parser_add.add_argument('title', nargs='+', help='Title of the task')

    # list command
    subparsers.add_parser('list', help='List all tasks')

    # done command
    parser_done = subparsers.add_parser('done', help='Mark a task as completed')
    parser_done.add_argument('id', type=int, help='ID of the task to mark done')

    args = parser.parse_args()

    if args.command == 'add':
        add_task(' '.join(args.title))
    elif args.command == 'list':
        list_tasks()
    elif args.command == 'done':
        complete_task(args.id)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
