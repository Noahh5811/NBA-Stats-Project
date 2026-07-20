#Defensive Rating Math
import matplotlib.pyplot as plt
import numpy as np

years = [2021, 2022, 2023, 2024, 2025]

rs = np.array([111.53, 112.79, 112.71, 110.05, 110.65])
po = np.array([114.39, 113.23, 113.46, 112.58, 115.66])

d = po - rs

plt.figure()
plt.bar(years, d, color = ['brown','yellow','red','green','blue'])

plt.axhline(0)  # very important reference line

plt.xlabel("Year")
plt.ylabel("PO - RS Defensive Rating")
plt.title("Yearly Difference in Defensive Rating (PO - RS)")

plt.show()