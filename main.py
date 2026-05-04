import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime

DATA_FILE = "trainings.json"

class TrainingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner")
        self.root.geometry("600x700")

        self.trainings = self.load_data()

        tk.Label(root, text="Дата (ДД.ММ.ГГГГ):").pack(pady=2)
        self.date_entry = tk.Entry(root)
        self.date_entry.pack(pady=5)

        tk.Label(root, text="Тип тренировки (например, Бег, Силовая):").pack(pady=2)
        self.type_entry = tk.Entry(root)
        self.type_entry.pack(pady=5)

        tk.Label(root, text="Длительность (мин):").pack(pady=2)
        self.duration_entry = tk.Entry(root)
        self.duration_entry.pack(pady=5)

        tk.Button(root, text="Добавить тренировку", command=self.add_training, bg="#e1f5fe").pack(pady=10)

        filter_frame = tk.LabelFrame(root, text="Фильтрация", padx=10, pady=10)
        filter_frame.pack(pady=10, fill="x", padx=20)

        tk.Label(filter_frame, text="Значение для фильтра:").grid(row=0, column=0)
        self.filter_entry = tk.Entry(filter_frame)
        self.filter_entry.grid(row=0, column=1, padx=5)

        tk.Button(filter_frame, text="По типу", command=lambda: self.apply_filter("type")).grid(row=1, column=0, pady=5)
        tk.Button(filter_frame, text="По дате", command=lambda: self.apply_filter("date")).grid(row=1, column=1, pady=5)
        tk.Button(filter_frame, text="Сбросить", command=self.update_listbox).grid(row=1, column=2, padx=5)

        self.lb = tk.Listbox(root, width=70, height=15)
        self.lb.pack(pady=10, padx=20)

        self.update_listbox()

    def validate_date(self, date_str):
        try:
            datetime.strptime(date_str, "%d.%m.%Y")
            return True
        except ValueError:
            return False

    def add_training(self):
        date = self.date_entry.get()
        t_type = self.type_entry.get()
        duration = self.duration_entry.get()

        if not (date and t_type and duration):
            messagebox.showerror("Ошибка", "Заполните все поля!")
            return

        if not self.validate_date(date):
            messagebox.showerror("Ошибка", "Неверный формат даты! Используйте ДД.ММ.ГГГГ")
            return

        try:
            duration_val = int(duration)
            if duration_val <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Ошибка", "Длительность должна быть положительным числом!")
            return

        new_item = {
            "date": date,
            "type": t_type,
            "duration": duration_val
        }
        self.trainings.append(new_item)
        self.save_data()
        self.update_listbox()
        
        self.date_entry.delete(0, tk.END)
        self.type_entry.delete(0, tk.END)
        self.duration_entry.delete(0, tk.END)

    def update_listbox(self, items_to_show=None):
        self.lb.delete(0, tk.END)
        display_list = items_to_show if items_to_show is not None else self.trainings
        for item in display_list:
            self.lb.insert(tk.END, f"{item['date']} | {item['type']} | {item['duration']} мин.")

    def apply_filter(self, filter_type):
        query = self.filter_entry.get().lower()
        if not query:
            self.update_listbox()
            return

        filtered = [
            t for t in self.trainings 
            if query in str(t[filter_type]).lower()
        ]
        self.update_listbox(filtered)

    def save_data(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.trainings, f, ensure_ascii=False, indent=4)

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except:
                return []
        return []

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingApp(root)
    root.mainloop()