import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
from datetime import datetime

FILENAME = "weather_data.json"

def load_data():
    if os.path.exists(FILENAME):
        with open(FILENAME, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_data(data):
    with open(FILENAME, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def add_record():
    date = entry_date.get()
    temp = entry_temp.get()
    desc = entry_desc.get()
    precip = var_precip.get()

    if not date or not temp or not desc:
        messagebox.showerror("Ошибка", "Все поля (кроме осадков) должны быть заполнены!")
        return
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Ошибка", "Дата должна быть в формате ГГГГ-ММ-ДД")
        return
    try:
        float(temp)
    except ValueError:
        messagebox.showerror("Ошибка", "Температура должна быть числом")
        return

    record = {
        "date": date,
        "temperature": temp,
        "description": desc,
        "precipitation": precip
    }
    data.append(record)
    save_data(data)
    update_table()
    clear_entries()

def update_table(filter_date=None, filter_temp=None):
    for i in treeview.get_children():
        treeview.delete(i)
    for rec in data:
        if filter_date and rec["date"] != filter_date:
            continue
        if filter_temp:
            try:
                if float(rec["temperature"]) <= float(filter_temp):
                    continue
            except:
                continue
        treeview.insert("", "end", values=(rec["date"], rec["temperature"], rec["description"], rec["precipitation"]))

def clear_entries():
    entry_date.delete(0, tk.END)
    entry_temp.delete(0, tk.END)
    entry_desc.delete(0, tk.END)
    var_precip.set("Нет")

def filter_records():
    date = entry_filter_date.get()
    temp = entry_filter_temp.get()
    update_table(filter_date=date, filter_temp=temp)

# --- Основное окно ---
root = tk.Tk()
root.title("Weather Diary")
root.geometry("700x400")

data = load_data()

# --- Ввод данных ---
frame_input = tk.LabelFrame(root, text="Добавить запись")
frame_input.pack(pady=10, fill="x")

tk.Label(frame_input, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=0, padx=5, pady=5)
entry_date = tk.Entry(frame_input)
entry_date.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Температура:").grid(row=1, column=0, padx=5, pady=5)
entry_temp = tk.Entry(frame_input)
entry_temp.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Описание:").grid(row=2, column=0, padx=5, pady=5)
entry_desc = tk.Entry(frame_input)
entry_desc.grid(row=2, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Осадки:").grid(row=3, column=0, padx=5, pady=5)
var_precip = tk.StringVar(value="Нет")
precip_options = ["Нет", "Да"]
tk.OptionMenu(frame_input, var_precip, *precip_options).grid(row=3, column=1, padx=5, pady=5)

btn_add = tk.Button(frame_input, text="Добавить запись", command=add_record)
btn_add.grid(row=4, columnspan=2, pady=10)

# --- Фильтрация ---
frame_filter = tk.LabelFrame(root, text="Фильтрация")
frame_filter.pack(pady=10, fill="x")

tk.Label(frame_filter, text="Дата:").grid(row=0, column=0, padx=5, pady=5)
entry_filter_date = tk.Entry(frame_filter)
entry_filter_date.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_filter, text="Температура >:").grid(row=1, column=0, padx=5, pady=5)
entry_filter_temp = tk.Entry(frame_filter)
entry_filter_temp.grid(row=1, column=1, padx=5, pady=5)

btn_filter = tk.Button(frame_filter, text="Фильтровать", command=filter_records)
btn_filter.grid(row=2, columnspan=2, pady=10)

# --- Таблица ---
columns = ("Дата", "Температура", "Описание", "Осадки")
treeview = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    treeview.heading(col, text=col)
treeview.pack(expand=True, fill="both", padx=10, pady=10)

update_table()

root.mainloop()
