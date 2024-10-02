from numpy import random
import numpy as np

# The sample from the task 
sample = [56, 101, 78, 67, 93, 87, 64, 72, 80, 69] 


# bootstrap resample count
resample_count = 10000

# initialize variable counting the amount of results within boundry
truth = 0


samplemean = (sum(sample)/len(sample)) # the mean of all 10 numbers in the sample

for j in range (resample_count):
    Temp = samplemean-np.mean(np.random.choice(sample,10))  # mean - the bootstrap mean
    if Temp >-4 and Temp < 6: # check if result within boundry (-4,6) 
       truth+=1


prob = truth/resample_count # p = the ratio of results within boundry to total result count

print(prob) # print the result p






