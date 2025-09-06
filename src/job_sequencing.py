import matplotlib.pyplot as plt

def job_sequencing(jobs, deadlines, profits):
    jobs_sorted = sorted(zip(jobs, deadlines, profits), key=lambda x: x[2], reverse=True)
    max_deadline = max(deadlines)
    schedule = [-1] * (max_deadline + 1)
    total_profit = 0

    for job, deadline, profit in jobs_sorted:
        for d in range(deadline, 0, -1):
            if schedule[d] == -1:
                schedule[d] = job
                total_profit += profit
                break
    return [j for j in schedule if j != -1], total_profit

def visualize_schedule(order):
    plt.figure(figsize=(8, 2))
    for i, job in enumerate(order):
        plt.barh(0, 1, left=i, label=job)
        plt.text(i + 0.4, 0, job, color="white", ha="center", va="center", fontsize=10)
    plt.title("Job Scheduling Timeline")
    plt.yticks([])
    plt.xlabel("Days")
    plt.legend()
    plt.show()

if __name__ == "__main__":
    n = int(input("Enter number of jobs: "))
    jobs = []
    deadlines = []
    profits = []

    for i in range(n):
        job = input(f"Enter job name {i+1}: ")
        deadline = int(input(f"Enter deadline for {job}: "))
        profit = int(input(f"Enter profit for {job}: "))
        jobs.append(job)
        deadlines.append(deadline)
        profits.append(profit)

    order, profit = job_sequencing(jobs, deadlines, profits)
    print("Job Order:", order)
    print("Total Profit:", profit)

    visualize_schedule(order)
