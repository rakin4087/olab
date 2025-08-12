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
    # Store original order
    original_processes = list(zip(processes, burst_time))

    # Sort processes by burst time for execution order
    processes_sorted = sorted(zip(processes, burst_time), key=lambda x: x[1])

    # Create dictionaries to store waiting and turnaround times
    waiting_time_dict = {}
    turnaround_time_dict = {}

    waiting_time = 0  # Tracks waiting time
    for pid, bt in processes_sorted:
        waiting_time_dict[pid] = waiting_time
        turnaround_time_dict[pid] = waiting_time + bt
        waiting_time += bt

    # Print the original input order
    print("Original Input Order:")
    print("Process\tBurst Time")
    for pid, bt in original_processes:
        print(f"{pid}\t{bt}")

    print("\nScheduling Table:")
    print("Process\tBurst Time\tWaiting Time\tTurnaround Time")
    total_waiting_time = 0
    total_turnaround_time = 0
    for pid, bt in original_processes:  # Maintain original input order
        wt = waiting_time_dict[pid]
        tat = turnaround_time_dict[pid]
        total_waiting_time += wt
        total_turnaround_time += tat
        print(f"{pid}\t{bt}\t\t{wt}\t\t{tat}")
    
    print(f"\nAverage Waiting Time: {total_waiting_time / len(processes):.2f}")
    print(f"Average Turnaround Time: {total_turnaround_time / len(processes):.2f}")

    # Print sorted execution order
    sorted_execution_order = " -> ".join(str(pid) for pid, _ in processes_sorted)
    print(f"\nExecution Order: {sorted_execution_order}")

# Read input from file
filename = "processes.txt"  # Change this to your actual file name
processes, burst_time = read_input_file(filename)

if processes and burst_time:
    sjf_scheduling(processes, burst_time)
