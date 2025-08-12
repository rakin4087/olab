from collections import deque

def read_processes(filename):
    processes = []
    with open(filename, "r") as file:
        for line in file:
            pid, bt = line.strip().split()
            processes.append((pid, int(bt)))
    return processes

def round_robin(processes, time_quantum):
    queue = deque()
    remaining_bt = {}
    gantt_chart = []
    time = 0
    results = {}
    
    # Initialize
    for pid, bt in processes:
        queue.append(pid)
        remaining_bt[pid] = bt
        results[pid] = {"BT": bt, "CT": 0, "TAT": 0, "WT": 0}

    while queue:
        pid = queue.popleft()
        bt_left = remaining_bt[pid]

        # Execute process
        exec_time = min(bt_left, time_quantum)
        start = time
        time += exec_time
        end = time
        gantt_chart.append((pid, start, end))

        remaining_bt[pid] -= exec_time
        if remaining_bt[pid] == 0:
            results[pid]["CT"] = time
        else:
            queue.append(pid)

    for pid in results:
        bt = results[pid]["BT"]
        ct = results[pid]["CT"]
        tat = ct  # since arrival = 0
        wt = tat - bt
        results[pid]["TAT"] = tat
        results[pid]["WT"] = wt

    return results, gantt_chart

def display_table(results):
    print(f"{'PID':<10}{'BT':<10}{'CT':<10}{'TAT':<10}{'WT':<10}")
    for pid, data in results.items():
        print(f"{pid:<10}{data['BT']:<10}{data['CT']:<10}{data['TAT']:<10}{data['WT']:<10}")

def display_gantt_chart(gantt_chart):
    print("\nGantt Chart:")
    print(" " + " ".join(f"|  {pid}  " for pid, _, _ in gantt_chart) + "|")
    for _, start, _ in gantt_chart:
        print(" " * (7 - len(str(start))) + str(start), end="")
    print(" " * (7 - len(str(gantt_chart[-1][2]))) + str(gantt_chart[-1][2]))

# Example usage
if __name__ == "__main__":
    filename = "roundRobin.txt"  # File: PID BT
    time_quantum = 4
    processes = read_processes(filename)
    results, gantt_chart = round_robin(processes, time_quantum)
    display_table(results)
    display_gantt_chart(gantt_chart)
