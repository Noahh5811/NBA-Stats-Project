import numpy as np
import matplotlib.pyplot as plt

# -------------------------
# Data
# -------------------------
data = {
    2021: [32, 36, 42, 42, 37, 38],
    2022: [29, 35, 40, 38, 44, 36],
    2023: [23, 43, 40, 37, 34],
    2024: [32, 32, 36, 36, 35],
    2025: [41, 45, 44, 53, 49, 37, 47]
}

# -------------------------
# Part 1: Paired t-test (manual)
# -------------------------
game1 = []
last_game = []

for fouls in data.values():
    game1.append(fouls[0])
    last_game.append(fouls[-1])

game1 = np.array(game1)
last_game = np.array(last_game)

# Differences
d = last_game - game1
n = len(d)

# Mean difference
d_bar = np.mean(d)

# Standard deviation (sample)
sd = np.sqrt(np.sum((d - d_bar)**2) / (n - 1))

# t-statistic
t_stat = d_bar / (sd / np.sqrt(n))

print("----- Paired t-test (manual) -----")
print("Differences:", d)
print(f"Mean difference: {d_bar:.3f}")
print(f"Standard deviation: {sd:.3f}")
print(f"t-statistic: {t_stat:.3f}")
print("df =", n - 1)
print("Compare to t-critical ≈ 2.132 (one-tailed, alpha=0.05)")
print()

# -------------------------
# Part 2: Regression per series
# -------------------------
print("----- Regression Results (Per Series) -----")

colors = {
    2021: "brown",
    2022: "goldenrod",
    2023: "red",
    2024: "green",
    2025: "blue"
}

# p-values already ONE-TAILED (do NOT divide again)
p_values = {
    2021: 0.18,
    2022: 0.09,
    2023: 0.29,
    2024: 0.06,
    2025: 0.41
}

for year, fouls in data.items():
    x = np.arange(1, len(fouls) + 1)
    y = np.array(fouls)

    # Regression
    x_bar = np.mean(x)
    y_bar = np.mean(y)

    beta1 = np.sum((x - x_bar) * (y - y_bar)) / np.sum((x - x_bar)**2)
    beta0 = y_bar - beta1 * x_bar

    y_pred = beta0 + beta1 * x

    p = p_values[year]

    print(f"{year}: slope = {beta1:.3f}, intercept = {beta0:.3f}, p = {p:.3f}")

    # Plot
    plt.figure()
    plt.scatter(x, y, color=colors[year])
    plt.plot(x, y_pred, color=colors[year],
             label=f"y = {beta1:.2f}x + {beta0:.2f} (p = {p:.2f})")

    plt.title(f"{year} Finals: Fouls vs Game Number")
    plt.xlabel("Game Number")
    plt.ylabel("Total Fouls")

    if year == 2025:
        plt.legend(loc='lower left')
    else:
        plt.legend(loc='lower right')

plt.show()