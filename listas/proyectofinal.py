import tkinter as tk
from tkinter import ttk
import random
import threading
import time

class Process:
    def __init__(self, pid, priority, exec_time, cycle_time):
        self.pid = pid
        self.priority = priority
        self.exec_time = exec_time
        self.cycle_time = cycle_time
        self.state = "New"
        self.core = None
        self.thread = None

    def assign_resources(self):
        self.core = random.choice(["Core 1", "Core 2"])
        self.thread = random.choice(["Thread 1", "Thread 2"])

    def run(self, update_state_callback):
        self.state = "Ready"
        update_state_callback(self.pid, self.state)
        time.sleep(1)

        self.state = "Running"
        update_state_callback(self.pid, self.state)
        time.sleep(self.exec_time)

        self.state = "Waiting"
        update_state_callback(self.pid, self.state)
        time.sleep(self.cycle_time)

        self.state = "Terminated"
        update_state_callback(self.pid, self.state)

class ProcessSimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Process Simulator")
        self.processes = []
        self.create_widgets()

    def create_widgets(self):
        self.process_table = ttk.Treeview(self.root, columns=("PID", "Priority", "Exec Time", "Cycle Time", "State", "Core", "Thread"), show="headings")
        self.process_table.heading("PID", text="PID")
        self.process_table.heading("Priority", text="Priority")
        self.process_table.heading("Exec Time", text="Exec Time")
        self.process_table.heading("Cycle Time", text="Cycle Time")
        self.process_table.heading("State", text="State")
        self.process_table.heading("Core", text="Core")
        self.process_table.heading("Thread", text="Thread")
        self.process_table.pack(fill=tk.BOTH, expand=True)

        self.start_button = tk.Button(self.root, text="Start Simulation", command=self.start_simulation)
        self.start_button.pack(pady=10)

    def add_process(self, process):
        self.processes.append(process)
        self.process_table.insert("", "end", iid=process.pid, values=(process.pid, process.priority, process.exec_time, process.cycle_time, process.state, process.core, process.thread))

    def update_process_state(self, pid, state):
        for process in self.processes:
            if process.pid == pid:
                process.state = state
                self.process_table.item(pid, values=(process.pid, process.priority, process.exec_time, process.cycle_time, process.state, process.core, process.thread))
                break

    def start_simulation(self):
        for process in self.processes:
            process.assign_resources()
            self.update_process_state(process.pid, process.state)
            threading.Thread(target=process.run, args=(self.update_process_state,)).start()

def main():
    root = tk.Tk()
    app = ProcessSimulatorApp(root)

    # Create 3 processes with random attributes
    for i in range(3):
        pid = f"P{i+1}"
        priority = random.randint(1, 10)
        exec_time = random.randint(1, 5)
        cycle_time = random.randint(1, 3)
        process = Process(pid, priority, exec_time, cycle_time)
        app.add_process(process)

    root.mainloop()

if __name__ == "__main__":
    main()