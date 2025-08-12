from collections import deque

def read_processes(filename):
    processes = []
    with open(filename, "r") as file:
        for line in file:
            pid, at, bt = line.strip().split()
            processes.append((pid, int(at), int(bt)))
    return processes

def round_robin_with_arrival(processes, time_quantum):
    processes.sort(key=lambda x: x[1])  # Sort by Arrival Time
    queue = deque()
    remaining_bt = {}
    gantt_chart = []
    time = 0
    results = {}

    # Initialize process info
    for pid, at, bt in processes:
        remaining_bt[pid] = bt
        results[pid] = {"AT": at, "BT": bt, "CT": 0, "TAT": 0, "WT": 0}

    i = 0  # index for processes list

    while queue or i < len(processes):
        # Add processes that have arrived
        while i < len(processes) and processes[i][1] <= time:
            queue.append(processes[i][0])
            i += 1

        if not queue:  # If CPU is idle
            time = processes[i][1]
            continue

        pid = queue.popleft()
        bt_left = remaining_bt[pid]
        exec_time = min(bt_left, time_quantum)
        start = time
        time += exec_time
        end = time
        gantt_chart.append((pid, start, end))
        remaining_bt[pid] -= exec_time

        # Add newly arrived processes during execution
        while i < len(processes) and processes[i][1] <= time:
            queue.append(processes[i][0])
            i += 1

        if remaining_bt[pid] > 0:
            queue.append(pid)
        else:
            results[pid]["CT"] = time

    # Calculate TAT and WT
    for pid, data in results.items():
        tat = data["CT"] - data["AT"]
        wt = tat - data["BT"]
        results[pid]["TAT"] = tat
        results[pid]["WT"] = wt

    return results, gantt_chart

def display_table(results):
    print(f"{'PID':<10}{'AT':<10}{'BT':<10}{'CT':<10}{'TAT':<10}{'WT':<10}")
    for pid, data in results.items():
        print(f"{pid:<10}{data['AT']:<10}{data['BT']:<10}{data['CT']:<10}{data['TAT']:<10}{data['WT']:<10}")

def display_gantt_chart(gantt_chart):
    print("\nGantt Chart:")
    print(" " + " ".join(f"|  {pid}  " for pid, _, _ in gantt_chart) + "|")
    for _, start, _ in gantt_chart:
        print(" " * (7 - len(str(start))) + str(start), end="")
    print(" " * (7 - len(str(gantt_chart[-1][2]))) + str(gantt_chart[-1][2]))

# Example usage
if __name__ == "__main__":
    filename = "sjfprocesses.txt"  # File format: PID AT BT
    time_quantum = 4
    processes = read_processes(filename)
    results, gantt_chart = round_robin_with_arrival(processes, time_quantum)
    display_table(results)
    display_gantt_chart(gantt_chart)
