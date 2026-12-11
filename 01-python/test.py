import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
import scipy

a = np.array([1, 2, 3, 4, 5])

print("Array:", a)
print("Mean:", np.mean(a))
print("Standard deviation:", np.std(a))

plt.plot(a, a**2)
plt.xlabel("X")
plt.ylabel("Y")
plt.title("My first Python graph")
plt.show()