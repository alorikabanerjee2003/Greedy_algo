# Greedy Algorithms Project 

This mini-project implements two classic **Greedy Algorithms** with **visualizations** using Python and Matplotlib.  
It’s a hands-on way to understand how greedy methods work in solving scheduling problems.

---

## Algorithms Implemented

### 1. Activity Selection Problem
- **Goal:** Select the maximum number of mutually compatible activities.  
- **Input:** Start and finish times of activities.  
- **Output:** Optimal set of activities that don’t overlap.  
- **Visualization:** Selected activities are shown in **green**, rejected ones in **red** on a timeline.

### 2. Job Sequencing with Deadlines
- **Goal:** Schedule jobs to maximize profit given deadlines.  
- **Input:** Each job has a deadline and profit.  
- **Output:** Sequence of jobs and total profit.  
- **Visualization:** Scheduled jobs shown on a timeline.

---

## Technologies Used
- **Python 3.10+**
- **Matplotlib** for visualization
- **Tkinter** (used internally by Matplotlib for rendering)

---

##  Project Structure
Greedy_algo/
│── src/
│ ├── activity_selection.py
│ ├── job_sequencing.py
│── README.md


---

## How to Run

1. Clone the repo:
   ```bash
   git clone https://github.com/alorikabanerjee2003/Greedy_algorithm_project
   cd Greedy_algo/src

2. Run Activity Selection:
   python activity_selection.py
   
3. Run Job Sequencing Selection:
   python job_sequencing.py

4. Follow the prompts to enter job details.

Example Outputs

Activity Selection
Enter number of jobs: 5
Enter start time of job 1: 1
Enter finish time of job 1: 2
...
Optimal set of activities: [1, 2, 4, 5]
Visualization:
Green = Selected activities
Red = Rejected activities

Job Sequencing
Enter number of jobs: 5
Job Order: ['D', 'C', 'E']
Total Profit: 162
Visualization:
Jobs scheduled on their respective time slots.

Future Improvements
Add automatic test cases.
Improve visualization with interactive plots.
Build a simple GUI for user inputs.

Made by Alorika Banerjee.