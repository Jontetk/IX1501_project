from numpy import random
import numpy as np

# The sample from the task 
sample = [56, 101, 78, 67, 93, 87, 64, 72, 80, 69] 

# bootstrap resample count
resample_count = 10000

# initialize variable counting the amount of results within boundry
truth = 0

samplemean = (sum(sample)/len(sample)) # the mean of all 10 numbers 
                                       # in the sample
bootmeans = [] # list contatining all the bootstrap means
for j in range (resample_count):
    #calculate the bootstrap mean
    btstrap_mean = np.mean(np.random.choice(sample,10))  
    Temp = samplemean-btstrap_mean  # mean - the bootstrap mean
    bootmeans.append(btstrap_mean) # add bootstrap mean to 
                                   # list of all bootstrap means
    if Temp >-4 and Temp < 6: # check if result within boundry (-4,6) 
       truth+=1

prob = truth/resample_count # p = the ratio of results within 
                            # boundry to total result count

print(prob) # print the result p


print(samplemean) # print the mean of the sample
print(np.mean(bootmeans),np.std(bootmeans)) # prints the 
                                            # means of bootstrap 
                                            # and the standard 
                                            # deviation