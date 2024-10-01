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

    return WinCount/NoOfTrials


# print(monte(1000))



TrialListCount = [(10**i) for i in range(1,6)]



ylist = []
for j in range(50):
    Result = [monte(i) for i in TrialListCount]
    ylist.append(Result)
    print(Result)
    

pointlist = []
for i in range(len(TrialListCount)):
    pointlist.append({})


for i in range(len(ylist)):
    for j in range(len(ylist[i])):
        if ylist[i][j] in pointlist[j].keys():
            pointlist[j][ylist[i][j]] +=1
        else:
            pointlist[j][ylist[i][j]] = 1
print(pointlist)

for i in range(len(pointlist)):
    for key,val in pointlist[i].items():
        plt.scatter([TrialListCount[i]],[key])
        if val > 1:
            plt.text(TrialListCount[i],key, str(val),fontsize=12,ha="center")



plt.plot([0,TrialListCount[-1]],[0.01068,0.01068])

plt.xlabel("Number of trials")
plt.ylabel("Probability of winning")
plt.xscale("log")
plt.show()