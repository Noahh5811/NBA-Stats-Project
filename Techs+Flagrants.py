#Techs/Flagrants

import matplotlib.pyplot as plt
import numpy as np

teams = ["Bucks", "Warriors", "Nuggets", "Celtics", "Thunder"]

rs = [42/82, 76/82, 78/82, 55/82, 33/82]
po = [9/23, 13/22, 9/20, 12/19, 6/23]

# Custom colors per team
team_colors = {
    "Bucks": "brown",
    "Warriors": "gold",
    "Nuggets": "red",
    "Celtics": "green",
    "Thunder": "blue"
}

x = [0, 1]

plt.figure(figsize=(8,5))

# Plot each team
for i in range(len(teams)):
    plt.plot(x, [rs[i], po[i]],
             marker='o',
             label=teams[i],
             color=team_colors[teams[i]],
             alpha=0.75,
             linewidth=2)

# Mean line
mean_rs = np.mean(rs)
mean_po = np.mean(po)

plt.plot(x, [mean_rs, mean_po],
         linestyle='--',
         linewidth=3,
         color='black',
         marker='o',
         label='Mean')

# Labels and formatting
plt.xticks([0, 1], ["Regular Season", "Playoffs"])
plt.ylabel("Tech + Flagrant Fouls per Game")
plt.title("Change in Tech/Flagrant Fouls per Game (RS vs PO)")

plt.legend()
plt.grid(True)

plt.show()

import matplotlib.pyplot as plt

# Mean difference and CI
mean_diff = 0.228
lower = -0.005
upper = 0.461

# Compute error bar distances (must be positive)
lower_err = mean_diff - lower   # distance down
upper_err = upper - mean_diff   # distance up

plt.figure(figsize=(6,5))

# Plot mean difference with CI
plt.errorbar(0, mean_diff,
             yerr=[[lower_err], [upper_err]],
             fmt='o',
             capsize=8)

# Add horizontal line at 0 (important)
plt.axhline(0)

# Formatting
plt.xticks([0], ["Mean Difference (RS - PO)"])
plt.ylabel("Difference in Fouls per Game")
plt.title("95% Confidence Interval for Mean Difference")

plt.grid(True)

plt.show()