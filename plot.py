import matplotlib.pyplot as plt


x = [1, 2, 3, 4, 5]
y = [10, 15, 13, 18, 16]

y2=[5,5,7,2,10]

plt.scatter(x,y,color="blue")
plt.scatter(x,y2,color="blue")
plt.xlabel("Number of trials")
plt.ylabel("Probability of winning")
plt.show()