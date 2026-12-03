# 8. Simulate a round-robin CPU scheduler using a circular queue

from collections import deque
def round_robin(processes, quantum):   
    if quantum <= 0:  
        print("Invalid time quantum")
        return 
    if not processes:
        print("No processes available")
        return 
        
    # Create a queue containing process ID and burst time
    queue = deque(processes)
    current_time = 0 
    print("Round Robin Scheduling")
    while queue: 
        pid, burst_time = queue.popleft()  
        execution_time = min(quantum, burst_time)  
        current_time += execution_time  
        burst_time -= execution_time  
        print(
            pid, "executed for", execution_time,  
            "seconds | Current time:", current_time
        )  

        # If process is unfinished, add it back to queue
        if burst_time > 0:   
            queue.append((pid, burst_time))  
            print("Remaining time:", burst_time)  
        else:
            print(pid, "Completed")
    print("\nAll processes completed")
    print("Total CPU Time:", current_time)

processes = [
    ("P1", 5),
    ("P2", 3),
    ("P3", 1)
]
quantum = 2
round_robin(processes, quantum)  # Call the round robin function with the list of processes and time quantum

# Time Complexity: O(n * m) where n is the number of processes and m is the average burst time of the processes.
# Space Complexity: O(n) where n is the number of processes. The space is used by the circular queue to store the processes.
