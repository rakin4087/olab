def read_processes(filename):
    processes = []
    with open(filename, "r") as file:
        for line in file:
            pid, bt, priority = line.strip().split()
            processes.append((pid, int(bt), int(priority)))
    return processes

def priority_scheduling(processes):
    # Sort by priority (lower number = higher priority)
    processes.sort(key=lambda x: x[2])

    time = 0
    gantt_chart = []
    results = []

    for pid, bt, priority in processes:
        start = time
        end = time + bt
        ct = end
        tat = ct
        wt = tat - bt
        results.append((pid, bt, ct, tat, wt, priority))
        gantt_chart.append((pid, start, end))
        time = end

    return results, gantt_chart

def display_table(results):
    print(f"{'PID':<10}{'BT':<10}{'PRIORITY':<10}{'CT':<10}{'TAT':<10}{'WT':<10}")
    for pid, bt, ct, tat, wt, priority in results:
        print(f"{pid:<10}{bt:<10}{priority:<10}{ct:<10}{tat:<10}{wt:<10}")

def display_gantt_chart(gantt_chart):
    print("\nGantt Chart:")
    print(" " + " ".join(f"|  {pid}  " for pid, _, _ in gantt_chart) + "|")
    
    # Time line
    for _, start, end in gantt_chart:
        print(" " * (7 - len(str(start))) + str(start), end="")
    print(" " * (7 - len(str(gantt_chart[-1][2]))) + str(gantt_chart[-1][2]))

# Example usage
if __name__ == "__main__":
    filename = "priority.txt"  # File should contain PID BT PRIORITY
    processes = read_processes(filename)
    results, gantt_chart = priority_scheduling(processes)
    display_table(results)
    display_gantt_chart(gantt_chart)
