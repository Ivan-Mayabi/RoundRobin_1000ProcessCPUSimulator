import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import csv

"""-------------Initialise Raw.csv--------"""
with open('raw.csv','w',newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Time Quantum","ATAT"])

# Include the code in raw.csv
import Simulate_2
import Simulate_4
import Simulate_6

"""--------------Run Time--------------"""
# Get the data frame
df = pd.read_csv("raw.csv")

"""Draw the graph:
Logically => Pandas => df[["Particular","Columns"]].plot()
        * Arguements =  kind    -> What type bar or line
                        x       -> What column on x
                        y       -> What column on y
                        title   -> What is the title
                        legend  -> Show legend(Bool)                    
"""
# Get the logical plot
df[['Time Quantum','ATAT']].plot(kind='bar',x='Time Quantum',y='ATAT',title='Graph of ATAT against Time Quantum',legend=True,color='#90021f')

# Draw the actual plot
plt.xlabel('Time Quantum')
plt.ylabel('ATAT')
plt.xticks(rotation=0)

# Make the values actually make sense on the y
plt.ylim(df['ATAT'].min()*0.9,df['ATAT'].max()*1.25)

plt.show()

print(df)


