def read_input_file(filename):
    """Reads process data from a file and returns lists of process IDs and burst times."""
    processes = []
    burst_times = []
    
    try:
        with open(filename, 'r') as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 2:
                    pid, bt = int(parts[0]), int(parts[1])
                    processes.append(pid)
                    burst_times.append(bt)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return None, None

    return processes, burst_times

def sjf_scheduling(processes, burst_time):
    # Store original order as given in input
    original_order = list(zip(processes, burst_time))

    # Sort processes by burst time for execution order
    sorted_processes = sorted(original_order, key=lambda x: x[1])

    # Compute waiting and turnaround times based on execution order
    waiting_time = {}
    turnaround_time = {}
    elapsed_time = 0  

    for pid, bt in sorted_processes:
        waiting_time[pid] = elapsed_time
        turnaround_time[pid] = elapsed_time + bt
        elapsed_time += bt

    # Print the original input order as it appears in the file
    print("Original Input Order:")
    print("Process\tBurst Time")
    for pid, bt in original_order:
        print(f"{pid}\t{bt}")

    print("\nScheduling Table:")
    print("Process\tBurst Time\tWaiting Time\tTurnaround Time")
    
    total_waiting_time = 0
    total_turnaround_time = 0
    
    for pid, bt in original_order:  # Preserve original input order
        wt = waiting_time[pid]
        tat = turnaround_time[pid]
        total_waiting_time += wt
        total_turnaround_time += tat
        print(f"{pid}\t{bt}\t\t{wt}\t\t{tat}")

    print(f"\nAverage Waiting Time: {total_waiting_time / len(processes):.2f}")
    print(f"Average Turnaround Time: {total_turnaround_time / len(processes):.2f}")

    # Print sorted execution order
    execution_order = " -> ".join(str(pid) for pid, _ in sorted_processes)
    print(f"\nExecution Order: {execution_order}")

# Read input from file
filename = "processes.txt"  # Change this to your actual file name
processes, burst_time = read_input_file(filename)

if processes and burst_time:
    sjf_scheduling(processes, burst_time)
