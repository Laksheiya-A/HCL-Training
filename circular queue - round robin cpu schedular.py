# 8. Simulate a round-robin CPU scheduler using a circular queue

# Approach: 
# 1. Create a CircularQueue class that implements a circular queue with methods to enqueue, dequeue, check if empty, and display the queue.
# 2. Create a round_robin function that takes a list of processes and a time quantum as input. Each process is represented as a tuple containing the process ID and its burst time.
# 3. Insert all processes into the circular queue.
# 4. While the queue is not empty, dequeue the first process and execute it for a time equal to the minimum of its remaining burst time and the time quantum.
# 5. If the process is not completed, enqueue it back into the queue with its updated remaining burst time. If it is completed, print that it has finished. 
# 6. Continue this process until all processes are completed, and print the total CPU time taken.


from collections import deque
def round_robin(processes, quantum):   # function to simulate round robin scheduling
    if quantum <= 0:  
        print("Invalid time quantum")
        return  # return if quantum is not positive
    if not processes:
        print("No processes available")
        return  # return if there are no processes to schedule

    # Create a queue containing process ID and burst time
    queue = deque(processes) # Initialize the circular queue
    current_time = 0 
    print("Round Robin Scheduling")
    while queue: 
        pid, burst_time = queue.popleft()  # Remove the first process from queue
        execution_time = min(quantum, burst_time)  # Execute and Update current time and remaining burst time
        current_time += execution_time  # Update current time
        burst_time -= execution_time   # Update remaining burst time
        print(
            pid, "executed for", execution_time,  
            "seconds | Current time:", current_time
        )  

        # If process is unfinished, add it to the rear
        if burst_time > 0:   
            queue.append((pid, burst_time))  # Add process back to the queue
            print("Remaining time:", burst_time)  
        else:
            print(pid, "Completed")
    print("\nAll processes completed")
    print("Total CPU Time:", current_time)


# Main program
processes = [
    ("P1", 5),
    ("P2", 3),
    ("P3", 1)
]
quantum = 2
round_robin(processes, quantum)  # Call the round robin function with the list of processes and time quantum

# Time Complexity: O(n * m) where n is the number of processes and m is the average burst time of the processes.
# Space Complexity: O(n) where n is the number of processes. The space is used by the circular queue to store the processes.