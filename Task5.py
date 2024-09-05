
import matplotlib.pyplot as plt
from numpy import random

import numpy as np

def monte(NoOfTrials,custRand=random):
    
    # Wins are all 10>=s or s>=45
    WinCount = 0


    for i in range(NoOfTrials):
        s = custRand.randint(1,5) + custRand.randint(1,7) + custRand.randint(1,9) + custRand.randint(1,13) + custRand.randint(1,21)

        if not (45>s>10):
            WinCount+=1

    return WinCount/NoOfTrials,custRand


# print(monte(1000))



TrialListCount = [(10**i) for i in range(1,6)]

pointlist = []

for i in range(len(TrialListCount)):
    pointlist.append({})


ylist = []

rand = random.RandomState(125)

# Returns the relative error, can either be used with the default actual from Task 2 or a specified actual
def errorPerc(meass,real=0.01068):
    return abs(1-(meass/real))

# Does the same as in Task 4 but uses the errorPerc function as well to 
# get relative errors instead of the probability
# TrialListCount and ylist same as Task 4 monte same as Task 3
for j in range(50):
    Result = []
    for i in TrialListCount:
        res,rand = monte(i,rand)
        errres = errorPerc(res)
        Result.append(errres)
    
    ylist.append(Result)

   
    print(Result)
    

# Remaining code is same as for Task 4 as the ylist now contains errors instead of normal probability the same code can be used
# only y axis label and the line has been changed


# Counts the points at the same x and y values and saves the sum in the dictionary
# Where the index in the pointlist is which trial amount it is and
# The keys in the dictionary represents y values and the values are the amount of points at that coordiante
for i in range(len(ylist)):
    for j in range(len(ylist[i])):
        if ylist[i][j] in pointlist[j].keys():
            pointlist[j][ylist[i][j]] +=1
        else:
            pointlist[j][ylist[i][j]] = 1
print(pointlist)


# Takes the x and y values as well as the amount of points at the specific coordinate and 
# Plots it in a scatter plot with the amount printed on the points.
for i in range(len(pointlist)):
    for key,val in pointlist[i].items():
        plt.scatter([TrialListCount[i]],[key])
        if val > 1:
            plt.text(TrialListCount[i],key, str(val),fontsize=12,ha="center")

# Plots the line at the y value of 0.1 which is the error limit
plt.plot([0,TrialListCount[-1]],[0.1,0.1])
# Sets up the plot and shows it
plt.xlabel("Number of trials")
plt.ylabel("Relative error")
plt.xscale("log")
plt.show()