from collections import deque
def readFile(filename):
    processes=[]
    with open(filename,"r") as file:
        for line in file:
            parts=line.strip().split()
            if len(parts!=2):
                continue
            pid,bt=parts
            processes.append((pid,int(bt)))
        return processes
def roundRobin(processes,quantum):
    q=deque()
    results={}
    rem_bt={}
    gantt_chart=[]
    time=0
    for pid,bt in processes:
        q.append(pid)
        rem_bt[pid]=bt
        results[pid]={"BT":bt,"CT":0, "TAT":0, "WT":0 }
    while q:
        pid=q.popleft()
        exec_time=min(rem_bt,quantum)
        start=time
        time+=exec_time
        end=time
        gantt_chart.append((pid,start,end))
        rem_bt[pid]-=exec_time
    for pid in results:











    