import numpy as np

left_column = []

for i in range(5,51):
    left_column.append(i)




def diceProbDist(n):
   return [1/n] * n

#print(diceProbDist(4))
# print(np.convolve(diceProbDist(4),diceProbDist(6)))

# S= (D4 +D6) +D8 ...  

# print(np.convolve(left_column,dice_prob))


conv = np.convolve([0.168,0.360,0.309,0.132,0.028,0.002],[0.001,0.008,0.041,0.124,0.232,0.279,0.209,0.090,0.017])



sol = np.convolve(diceProbDist(20),
                    np.convolve(diceProbDist(12),
                    np.convolve(diceProbDist(8),
                    np.convolve(diceProbDist(6),
                                diceProbDist(4)))))
print("s, P(S=s)\n")
for i in range(0,len(sol)):
    print(str(left_column[i])+" , "+str(sol[i]))
