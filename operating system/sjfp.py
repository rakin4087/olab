def read_processes(filename):
    processes = []
    with open(filename, "r") as file:
        for line in file:
            pid, at, bt = line.strip().split()
            processes.append((pid, int(at), int(bt)))
    return processes

def srtf_preemptive(processes):
    processes.sort(key=lambda x: x[1])  # sort by AT
    n = len(processes)
    remaining_bt = [bt for _, _, bt in processes]
    completed = [False] * n
    ct_list = [0] * n
    gantt_chart = []
    
    time = 0
    completed_count = 0
    last_pid = None

    while completed_count < n:
        # find available processes
        available = [(i, p) for i, p in enumerate(processes) if p[1] <= time and not completed[i]]
        if available:
            # pick one with shortest remaining time
            idx, (pid, at, bt) = min(available, key=lambda x: remaining_bt[x[0]])
            if last_pid != pid:
                gantt_chart.append((pid, time))  # record start of new process
                last_pid = pid
            remaining_bt[idx] -= 1
            time += 1
            if remaining_bt[idx] == 0:
                completed[idx] = True
                completed_count += 1
                ct_list[idx] = time
        else:
            time += 1  # idle

    # finalize gantt chart with end times
    gantt_chart_full = []
    for i in range(len(gantt_chart)):
        pid, start = gantt_chart[i]
        if i < len(gantt_chart) - 1:
            end = gantt_chart[i+1][1]
        else:
            end = time
        gantt_chart_full.append((pid, start, end))

    # calculate TAT and WT
    results = []
    for i, (pid, at, bt) in enumerate(processes):
        tat = ct_list[i] - at
        wt = tat - bt
        results.append((pid, bt, ct_list[i], tat, wt))

    return results, gantt_chart_full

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
    filename = "sjfprocesses.txt"
    processes = read_processes(filename)
    results, gantt_chart = srtf_preemptive(processes)
    display_table(results)
    display_gantt_chart(gantt_chart)
