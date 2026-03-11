import json
import os
from todo import Task

FILE = 'todos.json'


def save_tasks(tasks):
    data = [{'title': t.title, 'done': t.done} for t in tasks]
    with open(FILE, 'w') as f:
        json.dump(data, f)

def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, 'r') as f:
        data = json.load(f)
    tasks = []
    for item in data:
        t = Task(item['title'])
        t.done = item['done']
        tasks.append(t)
    return tasks