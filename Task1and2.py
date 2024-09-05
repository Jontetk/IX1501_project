import numpy as np

#Creates probability distribution for a n sided dice
def diceProbDist(n):
   return [1/n] * n

#Calculates convolove for all the dices together
sol = np.convolve(diceProbDist(20),
                    np.convolve(diceProbDist(12),
                    np.convolve(diceProbDist(8),
                    np.convolve(diceProbDist(6),
                                diceProbDist(4)))))

# Print the distribution (each value rounded to 5 figs.)
for i in range(0,len(sol)):
    print(str(round(sol[i],5)))

#Uses sol from Task1 to calculate sum
task2sum = 0
# sum between 0 to 5
for i in range(0,6):
    task2sum += sol[i]

# sum between 40 to 45
for i in range(40,46):
    task2sum += sol[i]
#Prints result for Task 2
print(round(task2sum,5))



