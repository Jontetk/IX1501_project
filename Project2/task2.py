from numpy import random
import numpy as np




sample = [56, 101, 78, 67, 93, 87, 64, 72, 80, 69] 

#test_mu, test_sigma = 5,10
# test_sample =np.random.normal(test_mu,test_sigma,10)    # Generate from a known distribution using random

#------- BOOTSTRAP CODE
#test_sample = [14.6, -6.3, 9.1, 13.2, 14.5, 11.9, -4.2, 18.7, -11.6, 3.5]#




resample_count = 10000

truth = 0
samplemean = (sum(sample)/len(sample))

for j in range (resample_count):
    Temp = samplemean-np.mean(np.random.choice(sample,10))
    print(Temp)
    if Temp >-4 and Temp < 6:
       truth+=1



prob = truth/resample_count





print(prob)






