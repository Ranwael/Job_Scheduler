import random
import tkinter as tk
from tkinter import ttk, simpledialog, messagebox

# =======
# Logic Classes
# =======

class Operation:
    def __init__(self, job_id, op_index, machine_id, duration):
        self.job_id = job_id
        self.op_index = op_index
        self.machine_id = machine_id
        self.duration = duration

    def __str__(self):
        return (f"Op{self.op_index+1} of Job{self.job_id+1}: "
                f"M{self.machine_id+1}, Dur{self.duration}")

class Job:
    def __init__(self, job_id, processing_time=0):
        self.job_id = job_id
        self.operations = []
        self.processing_time = processing_time

    def add_operation(self, op: Operation):
        self.operations.append(op)

    def __str__(self):
        return f"Job {self.job_id+1}: [{', '.join(str(o) for o in self.operations)}]"

# =======
# Backtracking Logic
# =======

def backtrack(ops, num_machines, idx, mach_time, cur_sched, best):
    if idx == len(ops):
        makespan = max(mach_time)
        if makespan < best['makespan']:
            best['makespan'] = makespan
            best['schedule'] = list(cur_sched)
        return

    op = ops[idx]
    for m in range(num_machines):
        start = mach_time[m]
        cur_sched.append((op, m, start))
        mach_time[m] += op.duration

        backtrack(ops, num_machines, idx+1, mach_time, cur_sched, best)

        cur_sched.pop()
        mach_time[m] -= op.duration

# =======
# Genetic Algorithm Logic
# =======

def genetic_algorithm(jobs, num_machines, population_size=20, generations=100, mutation_rate=0.1):
    def create_random_schedule():
        schedule = []
        machine_available = [0] * num_machines
        random_jobs = jobs.copy()
        random.shuffle(random_jobs)
        for job in random_jobs:
            machine = random.randint(0, num_machines - 1)
            start_time = machine_available[machine]
            schedule.append((job, machine, start_time))
            machine_available[machine] += job.processing_time
        return schedule

    def calculate_makespan(schedule):
        machine_finish = [0] * num_machines
        for job, machine, start_time in schedule:
            machine_finish[machine] = max(machine_finish[machine], start_time + job.processing_time)
        return max(machine_finish)

    def mutate(schedule):
        if len(schedule) >= 2:
            idx1 = random.randint(0, len(schedule) - 1)
            idx2 = random.randint(0, len(schedule) - 1)
            schedule[idx1], schedule[idx2] = schedule[idx2], schedule[idx1]

    population = [create_random_schedule() for _ in range(population_size)]

    for _ in range(generations):
        population.sort(key=lambda sch: calculate_makespan(sch))
        survivors = population[:population_size // 2]
        children = []
        while len(children) + len(survivors) < population_size:
            parent1 = random.choice(survivors)
            parent2 = random.choice(survivors)
            cut = random.randint(1, len(jobs) - 1)
            child_jobs = [job for job, _, _ in parent1[:cut]] + \
                         [job for job, _, _ in parent2 if job not in [j for j, _, _ in parent1[:cut]]]
            machine_available = [0] * num_machines
            child = []
            for job in child_jobs:
                machine = random.randint(0, num_machines - 1)
                start_time = machine_available[machine]
                child.append((job, machine, start_time))
                machine_available[machine] += job.processing_time
            children.append(child)
        population = survivors + children
        for schedule in population:
            if random.random() < mutation_rate:
                mutate(schedule)

    best_schedule = min(population, key=lambda sch: calculate_makespan(sch))
    best_makespan = calculate_makespan(best_schedule)
    return best_schedule, best_makespan

# =======
# GUI Class with Gantt-like Canvas
# =======

class SchedulerGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Job Shop Scheduler")
        try:
            self.state('zoomed')
        except:
            self.attributes('-fullscreen', True)

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Color palette for jobs
        self.colors = ['lightcoral', 'lightgreen', 'lightblue', 'khaki', 'plum', 'lightsalmon']

        # Top controls
        ctrl = ttk.Frame(self)
        ctrl.grid(row=0, column=0, sticky='ew', padx=10, pady=10)
        ttk.Label(ctrl, text="Machines:").grid(row=0, column=0)
        self.machines_var = tk.IntVar(value=1)
        ttk.Entry(ctrl, textvariable=self.machines_var, width=5).grid(row=0, column=1, padx=5)
        ttk.Label(ctrl, text="Jobs:").grid(row=0, column=2)
        self.jobs_var = tk.IntVar(value=1)
        ttk.Entry(ctrl, textvariable=self.jobs_var, width=5).grid(row=0, column=3, padx=5)
        ttk.Button(ctrl, text="Setup", command=self.setup_tabs).grid(row=0, column=4, padx=5)

        # Notebook
        self.notebook = ttk.Notebook(self)
        self.notebook.grid(row=1, column=0, sticky='nsew', padx=10, pady=5)

        # Bottom
        bottom = ttk.Frame(self)
        bottom.grid(row=2, column=0, sticky='ew', padx=10, pady=10)
        ttk.Button(bottom, text="Show Summary", command=self.show_summary).grid(row=0, column=0)

        # Data
        self.jobs = []
        self.current_schedule = []
        self.canvas = None
        self.setup_tabs()

    def setup_tabs(self):
        # Remove old tabs
        for tid in self.notebook.tabs():
            self.notebook.forget(tid)
        self.jobs.clear()
        self.current_schedule.clear()

        n_jobs = self.jobs_var.get()
        n_machs = self.machines_var.get()

        # Job-entry tabs
        for j in range(n_jobs):
            pt = simpledialog.askinteger(
                f"Job {j+1} Total Time",
                "Enter total processing time (info only):",
                minvalue=1, parent=self
            ) or 0

            job = Job(j, pt)
            self.jobs.append(job)

            tab = ttk.Frame(self.notebook)
            self.notebook.add(tab, text=f"Job {j+1}")
            tab.grid_rowconfigure(0, weight=1)
            tab.grid_columnconfigure(0, weight=1)

            left = ttk.Frame(tab, relief='ridge', borderwidth=1)
            left.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)

            cols = ('Machine','Duration')
            ops_tree = ttk.Treeview(left, columns=cols, show='headings', height=8)
            for c in cols:
                ops_tree.heading(c, text=c)
                ops_tree.column(c, anchor='center', width=80)
            ops_tree.grid(row=0, column=0, sticky='nsew')
            sb = ttk.Scrollbar(left, command=ops_tree.yview, orient='vertical')
            ops_tree.configure(yscrollcommand=sb.set)
            sb.grid(row=0, column=1, sticky='ns')

            btnf = ttk.Frame(left)
            btnf.grid(row=1, column=0, columnspan=2, pady=5)
            ttk.Button(btnf, text="+ Add", width=6,
                       command=lambda tr=ops_tree, job=job, nm=n_machs, self=self: self.add_op(tr, job, nm)
            ).grid(row=0, column=0, padx=2)
            ttk.Button(btnf, text="- Rem", width=6,
                       command=lambda tr=ops_tree, job=job, self=self: self.remove_op(tr, job)
            ).grid(row=0, column=1, padx=2)

        # Combined Schedule tab with Canvas
        sched_tab = ttk.Frame(self.notebook)
        self.notebook.add(sched_tab, text="Combined Schedule")
        sched_tab.grid_rowconfigure(0, weight=1)
        sched_tab.grid_columnconfigure(0, weight=1)

        self.canvas = tk.Canvas(sched_tab, bg='white')
        self.canvas.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)

    def add_op(self, tree, job, n_machs):
        m = simpledialog.askinteger("Machine ID",
                                    f"Machine (1–{n_machs}) for Job {job.job_id+1}:",
                                    minvalue=1, maxvalue=n_machs, parent=self)
        if m is None: return
        d = simpledialog.askinteger("Duration","Processing time:",minvalue=1, parent=self)
        if d is None: return
        op = Operation(job.job_id, len(job.operations), m-1, d)
        job.add_operation(op)
        tree.insert('', 'end', values=(m, d))

    def remove_op(self, tree, job):
        sel = tree.selection()
        if not sel: return
        idx = tree.index(sel[0])
        tree.delete(sel[0])
        job.operations.pop(idx)
        for i, op in enumerate(job.operations):
            op.op_index = i

    def show_summary(self):
        lines = [f"Machines: {self.machines_var.get()}",
                 f"Jobs: {len(self.jobs)}", ""] + [str(j) for j in self.jobs]

        sw = tk.Toplevel(self)
        sw.title("Summary")
        ttk.Label(sw, text="\n".join(lines), justify='left')\
           .grid(row=0, column=0, padx=10, pady=10)
        bf = ttk.Frame(sw); bf.grid(row=1, column=0, pady=5)
        ttk.Button(bf, text="Backtracking", command=self.run_backtracking).grid(row=0, column=0, padx=5)
        ttk.Button(bf, text="Genetic Algorithm", command=self.run_genetic).grid(row=0, column=1, padx=5)

    def run_backtracking(self):
        ops = [op for job in self.jobs for op in job.operations]
        best = {'makespan': float('inf'), 'schedule': []}
        times = [0] * self.machines_var.get()
        backtrack(ops, self.machines_var.get(), 0, times, [], best)
        self.update_schedule_view(best['schedule'])

    def run_genetic(self):
        schedule, makespan = genetic_algorithm(self.jobs, self.machines_var.get())
        self.update_schedule_view(schedule)
        messagebox.showinfo("Genetic Algorithm", f"Best makespan: {makespan}", parent=self)

    def update_schedule_view(self, schedule):
        # Store and redraw on canvas
        self.current_schedule = sorted(schedule, key=lambda x: (x[1], x[2]))
        self.redraw_schedule()

    def redraw_schedule(self):
        self.canvas.delete('all')
        if not hasattr(self, 'current_schedule'): return
        # Layout parameters
        scale = 50            # pixels per time unit
        row_h = 30            # height per machine row
        left_margin = 80      # space for machine labels
        top_margin = 20

        n_m = self.machines_var.get()
        # Draw machine lines and labels
        for m in range(n_m):
            y = top_margin + m * row_h
            # Label
            self.canvas.create_text(left_margin - 10, y + row_h/2,
                                     text=f"M{m+1}", anchor='e')
            # Baseline
            self.canvas.create_line(left_margin, y + row_h,
                                     left_margin + scale * 12, y + row_h,
                                     dash=(2,4))

        # Draw each operation block
        for op, m, start in self.current_schedule:
            duration = getattr(op, 'duration', getattr(op, 'processing_time', 0))
            x1 = left_margin + start * scale
            x2 = left_margin + (start + duration) * scale
            y1 = top_margin + m * row_h + 2
            y2 = y1 + row_h - 4
            color = self.colors[op.job_id % len(self.colors)]
            self.canvas.create_rectangle(x1, y1, x2, y2,
                                         fill=color, outline='black')
            label = f"J{op.job_id+1}"  # Simplified label
            self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text=label)

if __name__ == '__main__':
    SchedulerGUI().mainloop()
