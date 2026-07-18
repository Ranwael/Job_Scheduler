# Job Shop Scheduler

A Python desktop application that solves the **Job Shop Scheduling Problem (JSSP)** using two artificial intelligence techniques: **Backtracking Search** and a **Genetic Algorithm**. The application features an interactive Tkinter-based graphical user interface that allows users to create scheduling problems, compare optimization methods, and visualize the resulting schedules through a Gantt-style chart.

---

## Features

- Interactive graphical user interface built with Tkinter
- Create custom scheduling problems by defining jobs and machines
- Add and remove operations for each job
- Assign operations to machines with customizable processing times
- Solve scheduling problems using **Backtracking Search**
- Solve scheduling problems using a **Genetic Algorithm**
- Compare scheduling strategies based on makespan
- Visualize generated schedules using a Gantt-style chart

---

## Algorithms

### Backtracking Search

The backtracking algorithm recursively explores possible scheduling configurations while respecting machine assignments. It evaluates every possible solution to find the schedule with the minimum makespan, making it suitable for smaller scheduling problems where an optimal solution is desired.

### Genetic Algorithm

The genetic algorithm uses evolutionary techniques to efficiently search for high-quality scheduling solutions. It evolves a population of candidate schedules using:

- Selection
- Crossover
- Mutation
- Fitness evaluation based on makespan

Although it does not always guarantee the optimal solution, it is significantly more efficient for larger scheduling problems.

---

## Technologies Used

- Python
- Tkinter
- Object-Oriented Programming (OOP)
- Backtracking Search
- Genetic Algorithms
- Scheduling Optimization
- Gantt Chart Visualization

---

## Project Structure

```text
Job_Scheduler/
├── main.py
├── Project_Report.docx
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Requirements

- Python 3.8 or later
- Tkinter (included with most Python installations)

This project uses only Python's standard library, so no external Python packages are required.

---

## Installation

Clone the repository:

```bash
git clone git@github.com:YOUR_USERNAME/Job_Scheduler.git
cd Job_Scheduler
```

Run the application:

```bash
python3 main.py
```

---

## Usage

1. Enter the number of machines and jobs.
2. Click **Setup**.
3. Enter the processing information for each job.
4. Add operations by selecting their machine and duration.
5. Open **Show Summary**.
6. Choose either:
   - **Backtracking**
   - **Genetic Algorithm**
7. View the generated schedule in the **Combined Schedule** tab.

---

## Future Improvements

- Improve the efficiency of the backtracking algorithm using heuristics
- Enhance the genetic algorithm with smarter selection and mutation strategies
- Support larger scheduling problems
- Allow users to edit schedules directly from the visualization
- Export schedules to PDF or CSV
- Display execution time and algorithm performance statistics
- Support additional scheduling constraints

---

## Project Report

A detailed report describing the project methodology, implementation, algorithms, testing, challenges, and future work is included in:

```text
Project_Report.docx
```

---

## Authors

- Raneem Wael
- Mariam ElSowify
- Abdelwahab M.
- Mohamed Hadedy

---

## License

This project was developed as part of the **Logic and Artificial Intelligence** course at **The British University in Egypt (BUE)** and is intended for educational purposes.