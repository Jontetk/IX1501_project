import matplotlib.pyplot as plt
from numpy import random

# The monte carlo simulation
# the custRand allows seeded random number generation
def monte(NoOfTrials,custRand=random):
        
    WinCount = 0

    for i in range(NoOfTrials):
        # sum of dice throws : s = d5+d6+d8+d12+d20
        s = custRand.randint(1,5) + custRand.randint(1,7) + custRand.randint(1,9) + custRand.randint(1,13) + custRand.randint(1,21)

        # Wins are all 10>=s or s>=45 so same as "not (45>s>10)"
        if not (45>s>10):
            WinCount+=1
    return WinCount/NoOfTrials,custRand
# Prints the result
print(monte(1000))

# Create the list for the different sizes of trials
TrialListCount = [(10**i) for i in range(1,6)]

# Creates a list of dictionaries to hold the points for each trial
pointlist = []
for i in range(len(TrialListCount)):
    pointlist.append({})
#Creates the list for the y values as well as a random state with seed 125
ylist = []
rand = random.RandomState(125)

# Runs the trials 50 times and saves the result in ylist
# Uses monte function from Task 3
for j in range(50):    
    Result = []
    for i in TrialListCount:
        res,rand = monte(i,rand)
        Result.append(res)
    ylist.append(Result)

    print(Result)


    




# Counts the points at the same x and y values and saves the sum in the dictionary
# Where the index in the pointlist is which trial amount it is and
# The keys in the dictionary represents y values and the values are the amount of points at that coordiante
for i in range(len(ylist)):
    for j in range(len(ylist[i])):
        if ylist[i][j] in pointlist[j].keys():
            pointlist[j][ylist[i][j]] +=1
        else:
            pointlist[j][ylist[i][j]] = 1


# Takes the x and y values as well as the amount of points at the specific coordinate and 
# Plots it in a scatter plot with the amount printed on the points.
for i in range(len(pointlist)):
    for key,val in pointlist[i].items():
        plt.scatter([TrialListCount[i]],[key])
        if val > 1:
            plt.text(TrialListCount[i],key, str(val),fontsize=12,ha="center")



# Plots the line at the y value of the result from task 2
plt.plot([0,TrialListCount[-1]],[0.01068,0.01068])

# Sets up the plot and shows it
plt.xlabel("Number of trials")
plt.ylabel("Probability of winning")
plt.xscale("log")
plt.show()


"""
time.sleep(20)

plt.cla()
plt.clf()
plt.close()


print(errpointlist)
for i in range(len(errorylist)):
    for j in range(len(errorylist[i])):
        if errorylist[i][j] in errpointlist[j].keys():
            errpointlist[j][ylist[i][j]] +=1
        else:
            errpointlist[j][ylist[i][j]] = 1


for i in range(len(errpointlist)):
    for key,val in errpointlist[i].items():
        plt.scatter([TrialListCount[i]],[key])
        if val > 1:
            plt.text(TrialListCount[i],key, str(val),fontsize=12,ha="center")
plt.plot([0,TrialListCount[-1]],[0.01068,0.01068])

plt.xlabel("Number of trials")
plt.ylabel("Error")
plt.xscale("log")
plt.show()
"""