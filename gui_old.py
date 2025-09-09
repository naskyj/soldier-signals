import tkinter as tk

class GUI:
    def __init__(self, base_station):
        self.base_station = base_station
        self.root = tk.Tk()
        self.root.title("Soldier Monitoring System")
        self.listbox = tk.Listbox(self.root, width=50, height=20)
        self.listbox.pack()

    def update_display(self):
        self.listbox.delete(0, tk.END)
        states = self.base_station.get_soldier_states()
        for name, data in states.items():
            self.listbox.insert(tk.END, f"{name} - Location: {data['location']} - State: {data['state']}")
        self.root.after(1000, self.update_display)

    def run(self):
        self.update_display()
        self.root.mainloop()
