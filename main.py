import json
import tkinter as tk
from tkcalendar import Calendar
import re
from pprint import pprint

window = tk.Tk()
window.title("Task manager")
window.geometry("400x500")

def returnDictionary(myDate: str, taskName: str) -> dict:
    return {"date": myDate, "task" : taskName}

def load_tasks():
    try:
        with open("data.json","r",encoding="utf-8") as file:
            text = file.read().strip()
            if not text:
                return []
            return json.loads(text)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def save_tasks(tasks):
    with open("data.json","w",encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)

def readMyJsonFile():
    with open ('data.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
    print(data)

def clearAll():
    save_tasks([])
    label.config(text="All task clear")

def showInp():
    taskName = entry2.get()
    selected_date = cal.get_date()

    if not taskName:
        label.config(text="Enter the task")
        return

    new_task = returnDictionary(selected_date, taskName)

    tasks = load_tasks()
    tasks.append(new_task)
    save_tasks(tasks)

    res = f"Task: {taskName}\nDate: {selected_date}"
    label.config(text=res)
    entry2.delete(0, tk.END)

def showAllData():
    tasks = load_tasks()

    if not tasks:
        print("No tasks")
        return

    print(json.dumps(tasks, indent=4, ensure_ascii=False))

someLabel = tk.Label(window, text='Введите задачу')
someLabel.pack(pady=5)

entry2 = tk.Entry(window, width=200)
entry2.pack(pady=10)

cal = Calendar(window, selectmode='day', year=2026, month=6, day=1)
cal.pack(pady=5)

btn = tk.Button(window, text="Save", command=showInp)
btn.pack(pady=5)

btnShowData = tk.Button(window, text="Show all data", command=showAllData)
btnShowData.pack(pady=5)

btnClearData = tk.Button(window, text="Clear all data", command=clearAll)
btnClearData.pack(pady=5)

label = tk.Label(window, text="")
label.pack(pady=5)

window.mainloop()
