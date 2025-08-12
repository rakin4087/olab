def read_processes(filename):
    processes = []
    with open(filename, "r") as file:
        for line in file:
            pid, bt = line.strip().split()
            processes.append((pid, int(bt)))
    return processes

def sjf_non_preemptive(processes):
    # Sort by burst time (Shortest Job First)
    processes.sort(key=lambda x: x[1])

    time = 0
    results = []
    gantt_chart = []

    for pid, bt in processes:
        start = time
        time += bt
        ct = time
        tat = ct  # Arrival time is 0
        wt = tat - bt
        results.append((pid, bt, ct, tat, wt))
        gantt_chart.append((pid, start, ct))

    return results, gantt_chart

def display_table(results):
    print(f"{'PID':<10}{'BT':<10}{'CT':<10}{'TAT':<10}{'WT':<10}")
    for pid, bt, ct, tat, wt in results:
        print(f"{pid:<10}{bt:<10}{ct:<10}{tat:<10}{wt:<10}")

def display_gantt_chart(gantt_chart):
    print("\nGantt Chart:")
    print(" " + " ".join(f"|  {pid}  " for pid, _, _ in gantt_chart) + "|")
    for _, start, _ in gantt_chart:
        print(" " * (7 - len(str(start))) + str(start), end="")
    print(" " * (7 - len(str(gantt_chart[-1][2]))) + str(gantt_chart[-1][2]))

# Example usage
if __name__ == "__main__":
    filename = "processes.txt"
    processes = read_processes(filename)
    results, gantt_chart = sjf_non_preemptive(processes)
    display_table(results)
    display_gantt_chart(gantt_chart)
