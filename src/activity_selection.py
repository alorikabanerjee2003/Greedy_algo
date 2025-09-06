import matplotlib.pyplot as plt

def activity_selection(start, finish):
    n = len(finish)
    selected = [0]  # first job selected
    last_finish = finish[0]

    for i in range(1, n):
        if start[i] >= last_finish:
            selected.append(i)
            last_finish = finish[i]
    return selected

def visualize_activities(start, finish, selected):
    plt.figure(figsize=(10, 5))
    for i in range(len(start)):
        color = "green" if i in selected else "red"
        plt.plot([start[i], finish[i]], [i, i], color=color, linewidth=6)
        plt.text(start[i], i+0.1, f"Job {i+1}", fontsize=9)
    plt.title("Activity Selection (Green = Selected, Red = Rejected)")
    plt.xlabel("Time")
    plt.ylabel("Jobs")
    plt.show()

if __name__ == "__main__":
    n = int(input("Enter number of jobs: "))
    start = []
    finish = []
    for i in range(n):
        s = int(input(f"Enter start time of job {i+1}: "))
        f = int(input(f"Enter finish time of job {i+1}: "))
        start.append(s)
        finish.append(f)

    # Sort by finishing time (greedy requirement)
    jobs = sorted(zip(start, finish), key=lambda x: x[1])
    start, finish = zip(*jobs)

    selected = activity_selection(list(start), list(finish))
    print("Optimal set of activities:", [i+1 for i in selected])

    visualize_activities(start, finish, selected)
