import numpy as np

# np.array([1,2,3]) #one dimensional array
# np.array([[1,2,3],[4,5,6]]) #two dimesional array
# np.array([[1,2,3],[4,5,6],[7,8,9]]) #three dimesional array

# np.zeros((3,4))

# print(np.zeros((3,4), dtype=int))

# print(np.ones((3,4)))
# print(np.full((3,4), fill_value=7))

# print(np.empty((2,3)))

# print(np.eye(5, dtype=int))

# print(np.arange(1,10,2))

# print(np.random.random((3,4)))

# def info(name,a):
#     print(f"{name} has dim {a.ndim}, shape {a.shape}, size{a.size}, type{a.dtype}")
#     print(a)
    
# b=np.array([[1,2,3], [4,5,6]])
# info('b',b)

import pandas as pd
import matplotlib.pyplot as plt
# a=pd.read_csv("https://raw.githubusercontent.com/csmastersUH/data_analysis_with_python_2020/master/kumpula-weather-2017.csv")['Air temperature (degC)'].values
# print("Number of days with the temperature below zero", np.sum(a < 0))
# np.sum((0 < a) & (a < 10))     # Temperature is greater than 0 and less that 10 </em>

# a=np.array([2, 5, 7, 4, 7, 0, 3, 1, 9, 2])

# # plt.plot(a)
# plt.title("My first figure")
# plt.xlabel(" X-axis")
# plt.ylabel('Y-axis')

# # plt.show()

# fig, ax=plt.subplots(2,2)

# print(ax.shape)

# ax[0,0].plot(np.arange(4))
# ax[0,1].plot(np.arange(4,0,-1))
# ax[1,0].plot((-1)**np.arange(6))
# ax[1,1].plot((-1)**np.arange(1,7))
# plt.show()
