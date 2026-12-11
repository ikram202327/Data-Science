import sklearn
import pandas as pd
import numpy as np
data = pd.read_excel("iris.xlsx")
def shuffle_and_split_data(data, test_ratio):
    np.random.seed(42)
    shuffled_indices = np.random.permutation(len(data))
    test_set_size = int(len(data)*test_ratio)
    test_indices = shuffled_indices[:test_set_size]
    train_indices = shuffled_indices[test_set_size:]
    return f"{data.iloc[train_indices]}\n {data.iloc[test_indices]}"

print(shuffle_and_split_data(data, 0.2))
import matplotlib.pyplot as plt

marks = [12, 15, 18, 22, 25, 27, 31, 35, 38, 42]

plt.hist(marks, bins=[1,2,3], edgecolor="black")
plt.show()