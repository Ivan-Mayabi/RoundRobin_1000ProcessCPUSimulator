import pandas as pd
import csv

# Global variables
system_time=0
time_quantum=4
donothing=True
done=False

# CPU check if nothing left to do 
def complete():
    """Loop through the entire queue, check if there is a missing one anywhere
    - If there is stop"""
    for index, process in q.iterrows():
        if process['Complete Flag']=="None":
            return False
    return True


# CPU round robin cycle
def cpu_round():
    global q
    global time_quantum
    global system_time
    global done

    # Loop through all rows
    for index,process in q.iterrows():
        """If there is any place where the burst time != 0:
        - Decrease burst by
                * quantum if burst is less than burst
                * burst if burst is less than quantum
        - Increment the system time
        - If after decrease you remain with 0, 
                * Flag as complete
                * Log the complete time
        Else:
        - Do nothing
        Finally
        - Update the queue
        """
        if process['Burst Time']!=0:
            # To accomodate time quantum cycles that are greater that what is in a burst
            if process['Burst Time']<time_quantum:
                # Simply reduce its burst time
                system_time=system_time+process['Burst Time']
                process['Burst Time']=process['Burst Time']-process['Burst Time']

            else:
                # If you decrease by time quantum, add time quantum to system time
                system_time=system_time+time_quantum
                process['Burst Time']-=time_quantum
            
            if process['Burst Time']==0:
                process['Complete Flag']="Completed"
                process['Complete Time']=system_time

        else:
            #System time remains the same
            donothing

        q.loc[index]=process
        
        # Maintain indeces
        q=q.reset_index(drop=True)

    #Check if done and update the global variable
    done = complete()

    print(q)
    

            
"""------------------------ Run Time:---------------------"""
# Read the data from the file
q=pd.read_csv('data.csv')

# Confirm a read
# print(q)

# Get the extra columns to read data
q['Complete Time']=0
q['Complete Flag']="None"

# Continue executing so long as you are not done
while done!=True:
    # Do a round robin round
    cpu_round()

# Debugging utilities
# print(q)
# print(system_time)

"""--------------------- Analyse:-------------------"""
# Get the mean turn around time and place it in a csv while monitoring the value of the time quantum
average_TAT = (q['Complete Time']-0).mean()

analysis=[time_quantum,average_TAT]

with open('raw.csv','a',newline='') as file:
    writer = csv.writer(file)
    writer.writerow(analysis)

